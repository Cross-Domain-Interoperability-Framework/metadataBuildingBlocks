#!/usr/bin/env python3
"""
Resolve OGC Building Block schemas into a single complete JSON Schema.

Recursively resolves ALL $ref references from the modular YAML/JSON source
schemas into one fully-inlined schema — purely for validation and inspection,
with no form simplifications.

$ref patterns handled:
  1. Relative path:       $ref: ../cdifCatalogRecord/schema.yaml
  2. Fragment-only:       $ref: '#/$defs/Identifier'
  3. Cross-file fragment: $ref: ../cdifCatalogRecord/schema.yaml#/$defs/conformsTo_item
  4. URL ref:             $ref: https://usgin.github.io/metadataBuildingBlocks/_sources/.../schema.yaml
  5. Protocol-relative:   $ref: //usgin.github.io/metadataBuildingBlocks/_sources/.../schema.yaml
  6. Both YAML and JSON file extensions

Usage:
    python tools/resolve_schema.py adaEPMA           # writes resolvedSchema.json in place
    python tools/resolve_schema.py CDIFDiscoveryProfile
    python tools/resolve_schema.py --file path/to/any/schema.yaml
    python tools/resolve_schema.py adaEPMA -o elsewhere.json
    python tools/resolve_schema.py adaEPMA --stdout   # print instead of writing
    python tools/resolve_schema.py --all

Writing is the default. It used to be printing, which meant the obvious
invocation resolved the schema, reported its size, and left the
resolvedSchema.json beside the source untouched -- so a change to
schema.yaml could land in the source and in nothing that validates
against it. `--all` wrote in place, so the tool had two opposite
behaviours and the silent one was the default. Use `--stdout` for the
old behaviour.

`--all` covers every block with external $refs *or* an existing
resolvedSchema.json, and reports how many it actually changed.
"""

import argparse
import copy
import hashlib
import json
import os
import sys
import yaml
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from urllib.request import urlopen
from urllib.error import URLError

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = REPO_ROOT / "_sources"

# Keys to strip from schemas (metadata, not useful for validation/inspection)
STRIP_KEYS = {"$id", "x-jsonld-prefixes", "x-jsonld-context", "x-jsonld-extra-terms"}

# Cache for fetched URL schemas (URL string -> local Path)
_URL_CACHE: dict[str, Path] = {}

# The remote schemas this build depends on are PINNED: vendored into the repo and committed,
# not fetched on every run. They used to land in tempfile.mkdtemp(), discarded afterwards, so
# every resolve hit the network and the build was not reproducible -- the same inputs could
# produce different outputs on different days with nothing to show for it.
#
# That is not hypothetical. On 2026-09-12 a full regeneration silently absorbed a CDIF change
# to cdifDataStructureComponent (it now takes cdif:isDefinedBy_Variable where it took
# cdif:isDefinedBy_RepresentedVariable), mid-way through an unrelated TAPP migration. The
# change was upstream's to make and is correctly documented there; the problem was that it
# arrived unannounced, inside a 1,264-file diff, and cost hours to tell apart from our own work.
#
# So: a cache hit is served from disk and never re-fetched. A MISS is an error unless
# --refresh-remote is passed, which is the deliberate act of taking an upstream change; the
# resulting diff to vendor/remote/ is then reviewable like any other.
_URL_CACHE_DIR = REPO_ROOT / "vendor" / "remote"
_URL_LOCK_PATH = REPO_ROOT / "vendor" / "remote-lock.json"
_ALLOW_FETCH = False          # set by main() from --refresh-remote
_URL_LOCK: dict[str, dict] = {}
_LOCK_DIRTY = False


# $comment values that mean "the content that belongs here is missing". Cycle
# markers (circular-ref, cycle:, self-referential:) are deliberately absent --
# those are legitimate outcomes for a recursive schema, not failures.
#
# find_unresolved / _report_unresolved below are merged from the canonical
# metadataBuildingBlocks copy (2026-09-25). This is NOT a wholesale sync: that
# copy has neither resolve_and_write_structured (build_pathdriven.py calls it)
# nor the vendor lock above, so copying it over this file would break the
# pipeline and silently drop the pinning.
UNRESOLVED_PREFIXES = (
    "failed to fetch URL:",
    "file not found:",
    "could not resolve fragment",
    "unresolved fragment ref:",
)


class UnresolvedRefs(Exception):
    """Raised instead of writing a schema whose refs did not resolve."""

    def __init__(self, schema_path, items):
        self.schema_path = schema_path
        self.items = items
        super().__init__("%s: %d unresolved ref(s)" % (schema_path, len(items)))


def find_unresolved(node, path=""):
    """Collect surviving failure placeholders from a *resolved* schema.

    Checking the finished output rather than instrumenting each failure site is
    deliberate: "unresolved fragment ref:" is also used as an internal sentinel
    that _inline_unresolved_defs replaces later, so recording at the call site
    would report failures that get fixed moments later. Whatever is still
    present at the end is genuinely missing, whichever code path produced it --
    including sites added after this was written.
    """
    found = []
    if isinstance(node, dict):
        c = node.get("$comment")
        if isinstance(c, str) and c.startswith(UNRESOLVED_PREFIXES):
            found.append((path or "(root)", c))
        for k, v in node.items():
            if k != "$comment":
                found.extend(find_unresolved(v, path + "/" + str(k)))
    elif isinstance(node, list):
        for i, item in enumerate(node):
            found.extend(find_unresolved(item, path + "/" + str(i)))
    return found


def _report_unresolved(broken):
    """Print what could not be resolved, and where it belonged.

    This used to be a WARNING on stderr followed by a written file, so a ref
    that had gone dead produced a schema missing whole branches and a run that
    still looked successful. ecrrBuildingBlocks is what that policy produces
    given time: all 25 of its cross-repo refs 404, and its committed
    resolvedSchema.json were generated with every one of them failing.

    The stakes here are higher than "warning" suggests: validate_examples.py
    reads resolvedSchema.json, so a schema quietly missing a branch makes the
    examples that should have failed pass instead.
    """
    print(chr(10) + "ERROR: refs could not be resolved. Nothing was written for the "
          "schemas listed below --", file=sys.stderr)
    print("a schema missing the content behind a ref is not a valid stand-in "
          "for one that has it." + chr(10), file=sys.stderr)
    for name, items in broken:
        print("  %s" % name, file=sys.stderr)
        for loc, comment in items[:8]:
            print("      %s%s        %s" % (loc, chr(10), comment), file=sys.stderr)
        if len(items) > 8:
            print("      ... and %d more" % (len(items) - 8), file=sys.stderr)
    print(chr(10) + "Usual causes: the target moved (check for a rename), the host "
          "is wrong, the fragment no longer exists in the target file, or a "
          "vendored copy is missing and --refresh-remote was not passed. To "
          "write anyway, leaving placeholders where the content should be, "
          "re-run with --allow-unresolved.", file=sys.stderr)


def _load_lock() -> dict:
    global _URL_LOCK
    if _URL_LOCK_PATH.exists():
        _URL_LOCK = json.loads(_URL_LOCK_PATH.read_text(encoding="utf-8"))
    return _URL_LOCK


def _save_lock() -> None:
    if not _LOCK_DIRTY:
        return
    _URL_LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    _URL_LOCK_PATH.write_text(
        json.dumps(_URL_LOCK, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"  updated {_URL_LOCK_PATH.relative_to(REPO_ROOT)} "
          f"({len(_URL_LOCK)} pinned remote schema(s))", file=sys.stderr)
# Reverse mapping: maps each URL-fetched base URL (scheme + host) to the
# corresponding cache dir prefix, so relative refs within fetched files can
# be converted back to URLs and fetched on demand.
_URL_BASE_REGISTRY: dict[str, str] = {}  # cache_prefix -> url_prefix


def _is_url(ref: str) -> bool:
    """Return True if ref is an absolute HTTP(S) URL or protocol-relative URL."""
    return ref.startswith("https://") or ref.startswith("http://") or ref.startswith("//")


# $comment values that mean "the content that belongs here is missing". Cycle
# markers (circular-ref, cycle:, self-referential:) are deliberately absent --
# those are legitimate outcomes for a recursive schema, not failures.
UNRESOLVED_PREFIXES = (
    "failed to fetch URL:",
    "file not found:",
    "could not resolve fragment",
    "unresolved fragment ref:",
)


def _display_source(path: Path) -> str:
    """Render a source location deterministically and without local paths.

    A URL-fetched schema lives under a per-run tempfile.mkdtemp() directory, so
    embedding str(path) in output made the artifact different on every run and
    baked the local username into it. geochemBuildingBlocks has 47 committed
    resolvedSchema.json carrying 92 such paths, which is why regenerating it
    always "drifts". Map the cache path back to the URL it came from; fall back
    to a repo-relative path; never emit an absolute local path.
    """
    s = str(path)
    for cache_prefix, url_prefix in _URL_BASE_REGISTRY.items():
        if s.startswith(cache_prefix):
            rest = s[len(cache_prefix):].replace(os.sep, "/").lstrip("/")
            return f"{url_prefix}/{rest}"
    if s.startswith(str(_URL_CACHE_DIR)):
        # Inside the cache but no registered base -- strip the temp root so at
        # least the run-to-run random segment does not survive.
        rest = s[len(str(_URL_CACHE_DIR)):].replace(os.sep, "/").lstrip("/")
        return f"(fetched)/{rest}"
    try:
        return str(path.resolve().relative_to(REPO_ROOT)).replace(os.sep, "/")
    except ValueError:
        # Outside the repo and not fetched. Keep the tail rather than the bare
        # filename -- "schema.yaml" alone names nothing, and every building
        # block has one.
        parts = path.resolve().parts[-3:]
        return ".../" + "/".join(parts)


def find_unresolved(node: Any, path: str = "") -> list[tuple[str, str]]:
    """Collect surviving failure placeholders from a *resolved* schema.

    Checking the finished output rather than instrumenting each failure site
    is deliberate: "unresolved fragment ref:" is also used as an internal
    sentinel that _inline_unresolved_defs replaces later in the inline path, so
    recording at the call site would report failures that get fixed moments
    later. Whatever is still present at the end is genuinely missing, whichever
    code path produced it -- including sites added after this was written.
    """
    found: list[tuple[str, str]] = []
    if isinstance(node, dict):
        c = node.get("$comment")
        if isinstance(c, str) and c.startswith(UNRESOLVED_PREFIXES):
            found.append((path or "(root)", c))
        for k, v in node.items():
            if k != "$comment":
                found.extend(find_unresolved(v, f"{path}/{k}"))
    elif isinstance(node, list):
        for i, item in enumerate(node):
            found.extend(find_unresolved(item, f"{path}/{i}"))
    return found


def find_self_referential_defs(doc: Any) -> list[tuple[str, str]]:
    """Catch a $defs entry whose body is a $ref to itself.

    A local alias -- `$defs: {cdifConceptOrTermOrString: {$ref: ../../cdifDataType/
    cdifConceptOrTermOrString/schema.yaml}}` -- collides with the name this
    resolver registers the external block under, and the alias body can end up
    rewritten to `#/$defs/<its own name>`. Any validator then recurses forever on
    every value, so the def is strictly worse than an unresolved ref: it reports
    as a RecursionError at the consumer rather than as a failure here.

    It went unnoticed because `inline_low_use_defs` inlines a def used <= 2 times
    and pops the entry, which removes the collided alias as a side effect. 30
    alias sites repo-wide share the pattern and 29 were masked that way; the one
    that surfaced, bioschemasProperties/cdifBioschemasProperties, is a type
    library, and a type library skips low-use inlining. So the masking is
    incidental, and a block becoming a type library is enough to expose it.

    Reported through the unresolved-ref channel because the consequence is the
    same -- nothing is written, rather than a degraded artifact replacing a good
    one.
    """
    found: list[tuple[str, str]] = []
    defs = doc.get("$defs") if isinstance(doc, dict) else None
    if isinstance(defs, dict):
        for name, body in defs.items():
            if isinstance(body, dict) and body.get("$ref") == f"#/$defs/{name}":
                found.append((
                    f"/$defs/{name}",
                    f"self-referential $def: $defs/{name} is {{\"$ref\": \"#/$defs/{name}\"}}, "
                    f"which resolves to itself. Usually a local $defs alias whose name equals "
                    f"the external block it points at -- drop the alias and $ref the block "
                    f"directly at the use site.",
                ))
    return found


def _fetch_url_schema(url: str) -> Path:
    """Fetch a schema from a URL and cache it locally. Returns the local file path."""
    if url in _URL_CACHE:
        return _URL_CACHE[url]

    # Normalise protocol-relative URLs
    fetch_url = url
    if fetch_url.startswith("//"):
        fetch_url = "https:" + fetch_url

    # Where this URL lives in the vendored tree. The layout (host/path) is unchanged from the
    # old temp-dir scheme, so the relative-ref logic below keeps working exactly as before.
    parsed = urlparse(fetch_url)
    url_path = parsed.path
    host = parsed.netloc
    safe_name = os.path.join(host, url_path.strip("/").replace("/", os.sep))
    cache_path = _URL_CACHE_DIR / safe_name

    if cache_path.exists() and not _ALLOW_FETCH:
        # Pinned: serve from the repo, no network. Report drift rather than hiding it.
        rec = _URL_LOCK.get(url)
        if rec:
            # Compare the raw AND the LF-normalised bytes. The lock holds the digest of what
            # upstream served, but git checks these YAML files out with CRLF on Windows, so
            # the raw digest cannot match there and every pin reported drift it did not have.
            raw = cache_path.read_bytes()
            have = {hashlib.sha256(raw).hexdigest(),
                    hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()}
            if rec.get("sha256") not in have:
                print(f"  WARNING: {cache_path.relative_to(REPO_ROOT)} does not match "
                      f"remote-lock.json - the vendored copy was edited by hand?", file=sys.stderr)
        _URL_CACHE[url] = cache_path
        _register_url_base(cache_path, parsed, url_path, host)
        return cache_path

    if not _ALLOW_FETCH:
        print(f"  ERROR: {fetch_url}\n"
              f"         is not vendored under {_URL_CACHE_DIR.relative_to(REPO_ROOT)} and remote "
              f"fetching is off.\n"
              f"         Re-run with --refresh-remote to fetch and pin it. That is a deliberate "
              f"act:\n"
              f"         it takes whatever upstream serves today, and the diff to vendor/ is the "
              f"record of it.", file=sys.stderr)
        return None

    try:
        with urlopen(fetch_url, timeout=30) as resp:
            data = resp.read()
    except URLError as e:
        print(f"  WARNING: Failed to fetch {fetch_url}: {e}", file=sys.stderr)
        return None

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    previous = cache_path.read_bytes() if cache_path.exists() else None
    cache_path.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    if previous is not None and previous != data:
        print(f"  CHANGED upstream: {url}", file=sys.stderr)
    global _LOCK_DIRTY
    _URL_LOCK[url] = {"sha256": digest, "bytes": len(data)}
    _LOCK_DIRTY = True

    _URL_CACHE[url] = cache_path

    _register_url_base(cache_path, parsed, url_path, host)
    return cache_path


def _register_url_base(cache_path, parsed, url_path, host) -> None:
    """Register the URL base so relative refs within fetched files can be converted back to URLs.

    E.g. for https://example.github.io/repo/_sources/foo/schema.yaml we record
    cache_prefix "example.github.io/repo" -> url_prefix "https://example.github.io/repo", so a
    relative "../bar/schema.yaml" resolving inside the cache tree maps back to
    "https://example.github.io/repo/_sources/bar/schema.yaml".

    Factored out of _fetch_url_schema so the PINNED path (cache hit, no network) registers the
    base too -- without it a vendored file's relative refs would not resolve, which is the whole
    point of keeping the host/path layout.
    """
    if len(url_path.strip("/").split("/")) >= 2:
        cache_prefix = str(_URL_CACHE_DIR / host)
        url_prefix = f"{parsed.scheme}://{host}"
        if cache_prefix not in _URL_BASE_REGISTRY:
            _URL_BASE_REGISTRY[cache_prefix] = url_prefix


def _should_refetch(file_path: Path) -> bool:
    """True when an EXISTING $ref target must still go through the fetch path.

    --refresh-remote is honoured in one place only, `_fetch_url_schema`. A $ref reached as a
    RELATIVE path from a file already in vendor/remote never arrives there: the resolver turns
    it into a cache path, the file is on disk, and the vendored copy is read as-is however old
    it is. So a refresh silently skipped every block reached ONLY through another vendored
    block -- a composite's modules, say -- while remote-lock.json still printed the full pinned
    count and a second pass still reported "0 updated, N already current". A refresh that skips
    a file was indistinguishable from one that finds it current.

    Measured 2026-11-17 in the domain repos, where the mechanism is live (nothing in mBB
    declares a URL $ref, so this is inert here and could not have surfaced locally).
    ecrrBuildingBlocks reaches cdifCore and cdifDiscovery only through the CoreDiscovery
    composite's relative refs, so --refresh-remote left its vendored cdifCore demanding
    cdif/core/1.1 after mBB moved to 2.0 and an example failed a `contains` naming the very
    URI it declared. ddeBuildingBlocks, which refs cdifCore directly by URL, still had 14 of
    32 copies stale for the same reason one level down.

    The workaround was to delete vendor/remote and re-vendor from empty.
    """
    return _ALLOW_FETCH and str(file_path).startswith(str(_URL_CACHE_DIR))


def _fetch_relative_in_cache(file_path: Path) -> Path | None:
    """If file_path is inside the URL cache dir but doesn't exist, reconstruct
    the URL it would correspond to and fetch it.

    This handles the case where a URL-fetched schema contains a relative $ref
    (e.g. ``../organization/schema.yaml``).  The resolver resolves it relative
    to the fetched file's cache location, producing a valid cache path — but
    the target hasn't been fetched yet.  We convert the cache path back to a
    URL and fetch on demand.

    Returns the local cache path if successful, or None if the path isn't in
    the cache tree or the fetch fails.
    """
    path_str = str(file_path)
    for cache_prefix, url_prefix in _URL_BASE_REGISTRY.items():
        if path_str.startswith(cache_prefix):
            # Convert cache path back to URL path
            relative = path_str[len(cache_prefix):]
            url_path = relative.replace(os.sep, "/")
            url = url_prefix + url_path
            return _fetch_url_schema(url)
    return None


# ---------------------------------------------------------------------------
# File loading
# ---------------------------------------------------------------------------

# path -> (mtime_ns, size, parsed document). Keyed on the stat as well as the path so a source
# rewritten between stages of a regeneration cannot be served stale.
_FILE_CACHE: dict[str, tuple[int, int, Any]] = {}


def load_schema_file(path: Path) -> dict:
    """Load a schema file (YAML or JSON) based on extension, parsing each file once.

    This file is synced to the domain repos, so the numbers below say WHICH corpus they came
    from -- they differ by an order of magnitude and a reader who assumes the wrong one will
    conclude the cache is not earning its keep. Both measured 2026-10-06.

    geochem (242 blocks, the large corpus): one heavy block called this 768 times for 65 distinct
    files -- 11.8x redundant, objectReference/schema.yaml parsed 135 times, identifier 89 -- and
    after the $defs cycle test was fixed that parsing was 73% of what remained, 18.8s of 25.7s,
    all in yaml.safe_load. Full --all ~62 min -> 5 min 49 s.

    metadataBuildingBlocks (68 blocks): --all makes 2358 calls for 69 distinct files, 34.2x
    redundant, skosProperties/skosConcept parsed 333 times (identifier 146, definedTerm 124);
    22s -> 5s. The redundancy is higher but the clock saving smaller because this corpus was
    already cheap. Note where the win comes from: a single profile is only ~3.2x redundant on its
    own (xasDocument: 169 calls, 52 files), and the cache is process-wide, so what pays is one
    --all run sharing every hub schema across all 68 resolves.

    Returns a DEEPCOPY, not the cached object. The resolver rewrites refs in place as it inlines,
    so a shared dict would let one block's resolution mutate what the next one reads: a cache that
    changes the answer is worse than no cache. Copying an already-parsed document is far cheaper
    than lexing the YAML again, which is the cost being removed.
    """
    key = str(path)
    try:
        st = os.stat(path)
        stamp = (st.st_mtime_ns, st.st_size)
    except OSError:
        stamp = None
    if stamp is not None:
        hit = _FILE_CACHE.get(key)
        if hit is not None and (hit[0], hit[1]) == stamp:
            return copy.deepcopy(hit[2])
    with open(path, "r", encoding="utf-8") as f:
        if path.suffix in (".yaml", ".yml"):
            doc = yaml.safe_load(f) or {}
        else:
            doc = json.load(f)
    if stamp is not None:
        _FILE_CACHE[key] = (stamp[0], stamp[1], doc)
        return copy.deepcopy(doc)
    return doc


# ---------------------------------------------------------------------------
# JSON Pointer resolution
# ---------------------------------------------------------------------------

def resolve_fragment(schema: dict, pointer: str) -> Any:
    """Resolve a JSON Pointer (e.g., '/$defs/Identifier') within a schema."""
    parts = pointer.lstrip("/").split("/")
    current = schema
    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, list):
            current = current[int(part)]
        else:
            raise KeyError(f"Cannot resolve pointer /{'/'.join(parts)} at part '{part}'")
    return current


# ---------------------------------------------------------------------------
# No-op allOf pruning
# ---------------------------------------------------------------------------

def prune_noop_allof(schema: Any) -> Any:
    """Recursively drop allOf branches that constrain nothing.

    Flattening a nested composition leaves husks behind: when a branch's `properties` are
    hoisted into the enclosing object what remains is `{"type": "object"}`, and a branch
    consumed entirely leaves `{}`. Both are inert, but they accumulate — adaProduct alone
    contributed two to every profile resolved downstream of it.

    Two rules, and the second is the one that matters:

      * `{}` is dropped unconditionally. The empty schema accepts everything, so it can
        never be load-bearing in an allOf.
      * `{"type": "object"}` is dropped ONLY where the enclosing schema asserts
        `type: object` itself. Where it does not, that branch may be the only thing
        requiring an object and dropping it would widen the schema — so it stays.
        Checking the sibling is what keeps this a formatting pass, not a semantic one.

    An allOf left empty is removed rather than kept as `"allOf": []`.
    """
    if isinstance(schema, dict):
        result = {k: prune_noop_allof(v) for k, v in schema.items()}
        branches = result.get("allOf")
        if isinstance(branches, list):
            typed_here = result.get("type") == "object"
            kept = [b for b in branches
                    if not (b == {} or (typed_here and b == {"type": "object"}))]
            if kept:
                result["allOf"] = kept
            else:
                result.pop("allOf", None)
        return result
    if isinstance(schema, list):
        return [prune_noop_allof(item) for item in schema]
    return schema


# ---------------------------------------------------------------------------
# Metadata stripping
# ---------------------------------------------------------------------------

def strip_metadata_keys(schema: Any, is_root: bool = True) -> Any:
    """Recursively remove $id, x-jsonld-*, nested $schema keys, and null values."""
    if isinstance(schema, dict):
        result = {}
        for k, v in schema.items():
            if k in STRIP_KEYS:
                continue
            if k.startswith("x-jsonld"):
                continue
            if k == "$schema" and not is_root:
                continue
            if v is None:
                continue  # drop null values (e.g. empty YAML description)
            result[k] = strip_metadata_keys(v, is_root=False)
        return result
    elif isinstance(schema, list):
        return [strip_metadata_keys(item, is_root=False) for item in schema]
    return schema


# ---------------------------------------------------------------------------
# Deep merge (for allOf flattening)
# ---------------------------------------------------------------------------

_SCHEMA_DEF_KEYS = frozenset({"type", "oneOf", "anyOf", "allOf", "$ref"})

# A conditional is one construct: these keys travel together or not at all.
_CONDITIONAL_KEYS = ("if", "then", "else")

# Array-level keywords a property can state beside its `items`.
_ARRAY_CONSTRAINT_KEYS = ("minItems", "maxItems", "uniqueItems",
                          "contains", "minContains", "maxContains")


# Keywords that make a schema a CHOICE between shapes rather than one shape.
# Two of these cannot be merged without deciding which wins, so a property
# definition carrying any of them is replaced rather than combined.
_CHOICE_KEYS = frozenset({"oneOf", "anyOf", "allOf", "$ref", "not",
                          "if", "then", "else"})


def _is_complete_schema(d: dict) -> bool:
    """Return True if d looks like a complete schema definition (has type, composition, or $ref)."""
    return bool(d.keys() & _SCHEMA_DEF_KEYS)


def _is_plain_object_schema(d: dict) -> bool:
    """One object shape stated as properties, with no choice between shapes.

    Two of these describe the same object from different angles, so merging
    them loses nothing and replacing one with the other loses whatever only
    it declared. That is the case the blanket replacement below got wrong:
    every module states the record's ``@context`` as a plain object of
    prefixes, so in a composite only the last module's prefixes survived --
    `cdifCore`'s five pins and its ``required`` reached no composite at all.
    """
    if d.get("type") != "object" or "properties" not in d:
        return False
    return not (d.keys() & _CHOICE_KEYS)


def _contains_entries(d: dict) -> list:
    """Every ``contains`` constraint a property definition carries.

    They live either directly on the definition or, after an earlier merge
    accumulated several, as ``{"contains": ...}`` entries in its ``allOf``.
    Returned as allOf-ready entries so a replacement can re-attach them.
    """
    out = []
    if "contains" in d:
        out.append({"contains": copy.deepcopy(d["contains"])})
    for entry in d.get("allOf") or []:
        if isinstance(entry, dict) and "contains" in entry:
            out.append(copy.deepcopy(entry))
    return out


def deep_merge(base: dict, overlay: dict) -> dict:
    """
    Deep merge overlay into base. Overlay values take precedence.
    For dicts, merge recursively. For everything else, overlay replaces base.

    Special handling for ``properties`` dicts: when an overlay provides a
    property definition that already exists in the base AND the overlay looks
    like a complete schema definition (has ``type``, ``oneOf``, ``anyOf``,
    ``allOf``, or ``$ref``), the overlay **replaces** the base definition
    entirely.  This prevents invalid schemas where, e.g., cdifCore's
    distribution (``anyOf``) and adaProduct's (``oneOf``) get combined.

    When the overlay is a partial constraint patch (no ``type`` or composition
    keywords at the property level — just nested ``items.properties…``), it is
    deep-merged so that the base structure (``type``, ``description``, ``oneOf``,
    etc.) is preserved alongside the new constraints.
    """
    return _deep_merge_inner(base, overlay, in_properties=False)


def _deep_merge_inner(base: dict, overlay: dict, in_properties: bool) -> dict:
    result = copy.deepcopy(base)
    for k, v in overlay.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            if in_properties and _is_complete_schema(v):
                # Complete property definition → replace entirely, BUT
                # preserve accumulated contains constraints from prior merges
                base_has_contains = "contains" in result[k]
                base_has_accumulated = any(
                    isinstance(e, dict) and "contains" in e
                    for e in result[k].get("allOf", [])
                ) if not base_has_contains else False
                overlay_has_contains = "contains" in v

                if overlay_has_contains and (base_has_contains or base_has_accumulated):
                    overlay_schema = copy.deepcopy(v)
                    overlay_contains = overlay_schema.pop("contains")
                    # Collect existing contains entries
                    accumulated = []
                    if base_has_contains:
                        accumulated.append({"contains": result[k].pop("contains")})
                    if base_has_accumulated:
                        for e in result[k].get("allOf", []):
                            if isinstance(e, dict) and "contains" in e:
                                accumulated.append(e)
                    accumulated.append({"contains": overlay_contains})
                    # Merge non-contains parts (overlay wins)
                    result[k] = overlay_schema
                    result[k]["allOf"] = accumulated
                elif "items" in result[k] and "items" in v:
                    # Both define items — wrap into items.allOf so constraints
                    # from each source are preserved (mirrors inline-mode resolver
                    # which keeps the multi-level allOf structure intact). Without
                    # this, the structured merge silently drops nested constraints
                    # from CDIF $refs (e.g. cdifProvActivity's @type contains
                    # schema:Action) when an ada profile extends the same property
                    # with additional sibling fields.
                    base_items = result[k]["items"]
                    overlay_items = copy.deepcopy(v["items"])
                    existing_allof = (base_items.get("allOf", [])
                                       if isinstance(base_items, dict) else [])
                    if existing_allof and not (set(base_items.keys()) - {"allOf"}):
                        # base_items is a pure {allOf: [...]} wrapper — extend
                        new_items_allof = existing_allof + [overlay_items]
                    else:
                        new_items_allof = [base_items, overlay_items]
                    overlay_schema = copy.deepcopy(v)
                    overlay_schema["items"] = {"allOf": new_items_allof}
                    # The array-level constraints sit beside items, not in it,
                    # so replacing the base with the overlay dropped them:
                    # xasCore's prov:wasGeneratedBy minItems + contains (the
                    # required analysis event) vanished under xasOptional's
                    # items-only patch. Keep the base's where the overlay
                    # states none of its own.
                    for kw in _ARRAY_CONSTRAINT_KEYS:
                        if kw in result[k] and kw not in overlay_schema:
                            overlay_schema[kw] = result[k][kw]
                    result[k] = overlay_schema
                elif _is_plain_object_schema(result[k]) \
                        and _is_plain_object_schema(v):
                    # Two statements of the same object shape: merge, do not
                    # choose. `required` is the union -- both modules' demands
                    # hold -- which the generic merge below would not do,
                    # because a list there is replaced wholesale.
                    union = sorted(set(result[k].get("required") or [])
                                   | set(v.get("required") or []))
                    result[k] = _deep_merge_inner(result[k], v,
                                                  in_properties=False)
                    if union:
                        result[k]["required"] = union
                else:
                    # Replacement is right -- the two state different shapes --
                    # but a `contains` the base accumulated is a separate
                    # constraint, not part of the shape, so it survives. Four
                    # merges of `dcterms:conformsTo` dropped a base holding
                    # nothing but accumulated `contains` entries, which is how
                    # a composite came to demand one module's profile URI and
                    # forget the rest.
                    carried = _contains_entries(result[k])
                    result[k] = copy.deepcopy(v)
                    if carried:
                        kept = _contains_entries(result[k])
                        for entry in kept:
                            if entry not in carried:
                                carried.append(entry)
                        result[k].pop("contains", None)
                        residual = [e for e in (result[k].get("allOf") or [])
                                    if not (isinstance(e, dict)
                                            and "contains" in e)]
                        if len(carried) == 1 and not residual:
                            result[k]["contains"] = carried[0]["contains"]
                        else:
                            result[k]["allOf"] = residual + carried
            elif k == "properties":
                result[k] = _deep_merge_inner(result[k], v, in_properties=True)
            elif k == "contains":
                # Both base and overlay have contains — accumulate as allOf entries
                # so that both constraints are enforced (e.g., multiple conformsTo URIs)
                base_contains = result.pop("contains")
                overlay_contains = copy.deepcopy(v)
                residual = result.get("allOf", [])
                residual.append({"contains": base_contains})
                residual.append({"contains": overlay_contains})
                result["allOf"] = residual
            else:
                result[k] = _deep_merge_inner(result[k], v, in_properties=False)
        elif k == "contains" and isinstance(v, dict):
            # Base has no contains but overlay does — check if base already has
            # accumulated contains in allOf from previous merges
            existing_allof = result.get("allOf", [])
            has_accumulated = any(
                isinstance(e, dict) and "contains" in e for e in existing_allof
            )
            if has_accumulated:
                existing_allof.append({"contains": copy.deepcopy(v)})
            else:
                result[k] = copy.deepcopy(v)
        elif k == "required" and isinstance(v, list) \
                and isinstance(result.get(k), list):
            # Every merge here is a conjunction (allOf flattening, $ref plus
            # siblings), so both lists' demands hold. Replacing the list let
            # cdifDiscovery's partial subjectOf patch, required:
            # [dcterms:conformsTo], erase cdifCore's five, so no composite
            # required the catalog record's @id, @type, schema:about or
            # schema:additionalType.
            result[k] = result[k] + [r for r in v if r not in result[k]]
        else:
            result[k] = copy.deepcopy(v)
    return result


# ---------------------------------------------------------------------------
# Core resolution
# ---------------------------------------------------------------------------

def resolve_file(path: Path, seen: set) -> dict:
    """Load a YAML or JSON schema file and resolve all $ref within it."""
    canonical = path.resolve()
    if canonical in seen:
        return {"$comment": f"circular ref to {_display_source(canonical)}"}
    seen = seen | {canonical}  # Copy to avoid mutation across branches

    schema = load_schema_file(canonical)
    if not isinstance(schema, dict):
        return schema

    # Resolve $defs so fragment-only refs (#/$defs/X) can find them.
    # Two-pass strategy:
    #   Pass 1 — resolve every def with an empty local-defs dict.  This expands
    #            all external file $refs but leaves cross-def fragment refs as
    #            "$comment: unresolved …" placeholders.
    #   Pass 2 — re-resolve every def, this time with the fully-populated defs
    #            dict so that cross-def fragment refs can be found.
    defs = {}
    if "$defs" in schema:
        raw_defs = schema["$defs"]
        for def_name, def_schema in raw_defs.items():
            defs[def_name] = resolve_node(def_schema, canonical.parent, {}, seen)
        # Pass 2: re-resolve with full defs.  Because pass 1 may have left
        # "$comment" placeholders instead of the resolved content, we also
        # inline those placeholders by re-walking the defs.
        for def_name in list(defs.keys()):
            defs[def_name] = _inline_unresolved_defs(defs[def_name], defs, canonical.parent, seen)

    # Walk and resolve the entire schema
    resolved = resolve_node(schema, canonical.parent, defs, seen)

    # Remove $defs from final output (they've been inlined)
    if isinstance(resolved, dict):
        resolved.pop("$defs", None)

    return resolved


def resolve_node(node: Any, base_dir: Path, defs: dict, seen: set) -> Any:
    """Recursively resolve $ref in a schema node."""
    if isinstance(node, dict):
        if "$ref" in node:
            ref = node["$ref"]
            resolved = _resolve_ref(ref, base_dir, defs, seen)

            # If $ref has sibling keys, merge resolved with siblings
            siblings = {k: v for k, v in node.items() if k != "$ref"}
            if siblings:
                siblings = resolve_node(siblings, base_dir, defs, seen)
                if isinstance(resolved, dict):
                    resolved = deep_merge(resolved, siblings)
                # If resolved is not a dict (unlikely), siblings are lost
            return resolved

        # Recurse into all dict values
        result = {}
        for k, v in node.items():
            result[k] = resolve_node(v, base_dir, defs, seen)
        return result

    elif isinstance(node, list):
        return [resolve_node(item, base_dir, defs, seen) for item in node]

    return node


def _inline_unresolved_defs(node: Any, defs: dict, base_dir: Path, seen: set,
                            resolving: frozenset = frozenset()) -> Any:
    """
    Walk *node* and replace ``{"$comment": "unresolved fragment ref: #/$defs/X"}``
    placeholders with the actual resolved content from *defs*.

    Handles placeholders with sibling keys (e.g. ``description`` next to the
    original ``$ref``) by deep-merging the siblings onto the replacement, and
    recurses into the replacement so nested placeholders inside it are also
    resolved. ``resolving`` tracks the chain of in-progress def replacements
    to break circular references.

    Also re-resolves any remaining ``$ref`` nodes with the full defs dict.
    """
    if isinstance(node, dict):
        # Check for placeholder left by pass 1 (with or without sibling keys)
        if "$comment" in node and isinstance(node["$comment"], str) \
                and node["$comment"].startswith("unresolved fragment ref: #/$defs/"):
            def_name = node["$comment"].split("/")[-1]
            if def_name in defs and def_name not in resolving:
                replacement = copy.deepcopy(defs[def_name])
                replacement = _inline_unresolved_defs(
                    replacement, defs, base_dir, seen, resolving | {def_name})
                siblings = {k: v for k, v in node.items() if k != "$comment"}
                if siblings and isinstance(replacement, dict):
                    siblings = {
                        k: _inline_unresolved_defs(v, defs, base_dir, seen, resolving)
                        for k, v in siblings.items()
                    }
                    replacement = deep_merge(replacement, siblings)
                return replacement
            if def_name in resolving:
                # Cycle break — emit a typed stub so resolved schema is self-validating.
                # Preserves any sibling keys (e.g. description) and replaces the
                # opaque placeholder with `type: object` and a clear cycle marker.
                stub = {k: v for k, v in node.items() if k != "$comment"}
                stub["type"] = "object"
                stub["$comment"] = f"cycle: {def_name}"
                return stub
            # Unknown def — leave placeholder as-is so missing def stays visible
        # Also resolve any leftover $ref
        if "$ref" in node:
            ref = node["$ref"]
            # Handle same-document #/$defs/X refs with cycle protection — these
            # can be self-recursive (e.g. StatisticalClassification.cdi:isVariantOf
            # → StatisticalClassification) and naive expansion blows up.
            if isinstance(ref, str) and ref.startswith("#/$defs/"):
                def_name = ref[len("#/$defs/"):]
                if def_name in defs and def_name not in resolving:
                    replacement = copy.deepcopy(defs[def_name])
                    replacement = _inline_unresolved_defs(
                        replacement, defs, base_dir, seen, resolving | {def_name})
                    siblings = {k: v for k, v in node.items() if k != "$ref"}
                    if siblings and isinstance(replacement, dict):
                        siblings = _inline_unresolved_defs(siblings, defs, base_dir, seen, resolving)
                        replacement = deep_merge(replacement, siblings)
                    return replacement
                if def_name in resolving:
                    stub = {k: v for k, v in node.items() if k != "$ref"}
                    stub["type"] = "object"
                    stub["$comment"] = f"cycle: {def_name}"
                    return stub
            resolved = _resolve_ref(ref, base_dir, defs, seen)
            siblings = {k: v for k, v in node.items() if k != "$ref"}
            if siblings:
                siblings = _inline_unresolved_defs(siblings, defs, base_dir, seen, resolving)
                if isinstance(resolved, dict):
                    resolved = deep_merge(resolved, siblings)
            return resolved
        result = {}
        for k, v in node.items():
            result[k] = _inline_unresolved_defs(v, defs, base_dir, seen, resolving)
        return result
    elif isinstance(node, list):
        return [_inline_unresolved_defs(item, defs, base_dir, seen, resolving) for item in node]
    return node


def _resolve_ref(ref: str, base_dir: Path, defs: dict, seen: set) -> Any:
    """Parse and resolve a $ref string."""
    if ref == "#":
        # Bare self-reference (recursive schema) -- mark as circular
        return {"$comment": "circular-ref"}

    if ref.startswith("#/"):
        # Fragment-only ref (e.g., #/$defs/Identifier)
        pointer = ref[1:]  # Strip leading #
        # Try the local defs dict first
        parts = pointer.lstrip("/").split("/")
        if len(parts) == 2 and parts[0] == "$defs" and parts[1] in defs:
            return copy.deepcopy(defs[parts[1]])
        # Fall through: shouldn't happen if $defs were resolved, but handle gracefully
        return {"$comment": f"unresolved fragment ref: {ref}"}

    # File ref, possibly with fragment
    if "#" in ref:
        file_part, fragment = ref.split("#", 1)
    else:
        file_part, fragment = ref, None

    # Handle URL refs (absolute or protocol-relative)
    if _is_url(file_part):
        local_path = _fetch_url_schema(file_part)
        if local_path is None:
            return {"$comment": f"failed to fetch URL: {file_part}"}
        file_path = local_path
    else:
        file_path = (base_dir / file_part).resolve()

    if not file_path.exists() or _should_refetch(file_path):
        # Inside the URL cache the target may be absent (never fetched) or present but stale.
        # Both go through the fetch path, the only place --refresh-remote applies.
        fetched = _fetch_relative_in_cache(file_path)
        if fetched is not None:
            file_path = fetched
        elif not file_path.exists():
            return {"$comment": f"file not found: {_display_source(file_path)}"}

    # For cross-file $defs fragment refs, resolve the defs from the raw schema
    # before resolve_file strips them.
    if fragment:
        parts = fragment.lstrip("/").split("/")
        if len(parts) >= 2 and parts[0] == "$defs":
            raw_schema = load_schema_file(file_path.resolve())
            if isinstance(raw_schema, dict) and "$defs" in raw_schema:
                canonical = file_path.resolve()
                file_seen = seen | {canonical}
                raw_defs = raw_schema["$defs"]
                resolved_defs = {}
                for def_name, def_schema in raw_defs.items():
                    resolved_defs[def_name] = resolve_node(
                        def_schema, canonical.parent, {}, file_seen
                    )
                for def_name in list(resolved_defs.keys()):
                    resolved_defs[def_name] = _inline_unresolved_defs(
                        resolved_defs[def_name], resolved_defs, canonical.parent, file_seen
                    )
                target_name = parts[1]
                if target_name in resolved_defs:
                    return copy.deepcopy(resolved_defs[target_name])
            return {"$comment": f"could not resolve fragment {fragment} in {_display_source(file_path)}"}

    resolved = resolve_file(file_path, seen)

    if fragment:
        try:
            resolved = resolve_fragment(resolved, fragment)
        except KeyError as e:
            return {"$comment": f"could not resolve fragment {fragment} in {_display_source(file_path)}: {e}"}
        # The fragment result might itself contain refs — resolve them
        resolved = resolve_node(resolved, file_path.parent, {}, seen)

    return resolved


# ---------------------------------------------------------------------------
# allOf flattening (optional)
# ---------------------------------------------------------------------------

def flatten_allof(schema: Any) -> Any:
    """
    Recursively flatten allOf entries into a single object.
    Merges properties, required, and other constraints from all allOf entries.
    Preserves anyOf/oneOf as-is (they represent valid polymorphic choices).

    Special handling for ``contains``: when multiple allOf entries (or the
    parent object) each define a ``contains`` constraint, they are preserved
    as separate ``allOf`` entries with ``{"contains": ...}`` rather than
    deep-merged (which would overwrite one constraint with another).
    """
    if isinstance(schema, dict):
        # Recurse first so nested allOf in properties/items are handled
        result = {}
        for k, v in schema.items():
            result[k] = flatten_allof(v)

        # Now flatten allOf in the current object
        if "allOf" in result:
            all_of = result.pop("allOf")
            merged = {}
            # Collect all non-allOf keys from the current object
            for k, v in result.items():
                merged[k] = v

            # Collect contains constraints separately to avoid overwrite
            contains_list = []
            if "contains" in merged:
                contains_list.append(merged.pop("contains"))

            for entry in all_of:
                if isinstance(entry, dict):
                    entry_copy = copy.deepcopy(entry)
                    if "contains" in entry_copy:
                        contains_list.append(entry_copy.pop("contains"))
                    if entry_copy:  # remaining keys after extracting contains
                        merged = deep_merge(merged, entry_copy)

            # Re-attach contains constraints
            if len(contains_list) == 1:
                merged["contains"] = contains_list[0]
            elif len(contains_list) > 1:
                residual = merged.get("allOf", [])
                for c in contains_list:
                    residual.append({"contains": c})
                merged["allOf"] = residual

            return merged

        return result

    elif isinstance(schema, list):
        return [flatten_allof(item) for item in schema]

    return schema


# ---------------------------------------------------------------------------
# Structured mode: resolve with $defs preserved
# ---------------------------------------------------------------------------

def _derive_def_name(file_path: Path) -> str:
    """Derive a PascalCase $def name from a schema file path.

    Uses the parent directory name (e.g., .../identifier/schema.yaml -> Identifier,
    .../cdifCatalogRecord/schema.yaml -> CdifCatalogRecord).
    """
    name = file_path.resolve().parent.name
    # PascalCase: split on non-alpha, capitalise each part
    import re
    parts = re.split(r'[_\-]+', name)
    return "".join(p[0].upper() + p[1:] if p else "" for p in parts)


def _collect_defs_from_bb(bb_path: Path, global_defs: dict, file_to_def: dict,
                          visited: set):
    """Collect $defs from a single building block schema file.

    Populates global_defs (defName -> canonical Path) and file_to_def (canonical Path -> defName).
    Only promotes $defs whose value is an external file $ref (not inline schemas).
    Then recursively scans each resolved type BB for its own $defs and inline $refs.
    """
    canonical = bb_path.resolve()
    if canonical in visited:
        return
    visited.add(canonical)

    schema = load_schema_file(canonical)
    if not isinstance(schema, dict):
        return

    defs = schema.get("$defs", {})
    for def_name, def_schema in defs.items():
        if not isinstance(def_schema, dict):
            continue
        ref = def_schema.get("$ref")
        if ref and isinstance(ref, str) and not ref.startswith("#"):
            # External file ref — this is a promotable $def
            if _is_url(ref):
                continue  # skip URL refs for structured mode
            ref_path = (canonical.parent / ref.split("#")[0]).resolve()
            if ref_path in file_to_def:
                # Already registered — just ensure consistent name
                continue
            global_defs[def_name] = ref_path
            file_to_def[ref_path] = def_name
            # Recursively collect from the target file too
            if ref_path.exists():
                _collect_defs_from_bb(ref_path, global_defs, file_to_def, visited)
        # else: inline schema (like action's target_type) — skip

    # Also scan the schema body for inline $refs to other BB files
    _scan_inline_refs(schema, canonical.parent, file_to_def, global_defs, visited)


def _scan_inline_refs(node: Any, base_dir: Path, file_to_def: dict,
                      global_defs: dict, visited: set):
    """Walk a schema node looking for $ref to external files not yet in file_to_def.

    When found, adds them to global_defs/file_to_def and recursively scans them.
    This catches cases like person -> ../identifier/schema.yaml.
    """
    if isinstance(node, dict):
        if "$ref" in node:
            ref = node["$ref"]
            if isinstance(ref, str) and not ref.startswith("#") and not _is_url(ref):
                ref_file = ref.split("#")[0]
                ref_path = (base_dir / ref_file).resolve()
                if ref_path not in file_to_def and ref_path.exists():
                    def_name = _derive_def_name(ref_path)
                    # Avoid name collisions with a different source file. The old
                    # parent-dir scheme could recompute an identical name (since
                    # _derive_def_name keys off the parent dir), silently
                    # overwriting the earlier mapping — e.g. a $def named
                    # CdifProvActivity pointing at xasGeneratedBy being clobbered
                    # by the real cdifProvActivity reached transitively. Append a
                    # numeric suffix until the name is unused.
                    if def_name in global_defs and global_defs[def_name] != ref_path:
                        base = def_name
                        i = 2
                        while f"{base}_{i}" in global_defs:
                            i += 1
                        def_name = f"{base}_{i}"
                    global_defs[def_name] = ref_path
                    file_to_def[ref_path] = def_name
                    _collect_defs_from_bb(ref_path, global_defs, file_to_def, visited)
            return  # don't recurse into $ref node's other keys for scanning
        for v in node.values():
            _scan_inline_refs(v, base_dir, file_to_def, global_defs, visited)
    elif isinstance(node, list):
        for item in node:
            _scan_inline_refs(item, base_dir, file_to_def, global_defs, visited)


def collect_global_defs(schema_path: Path) -> tuple[dict, dict]:
    """Phase 1: Collect all global $defs from a schema and its composing BBs.

    For profiles (top-level allOf of $refs), collects from each composing BB.
    For non-profiles, collects from the schema itself.

    Returns (global_defs: {name: Path}, file_to_def: {Path: name}).
    """
    schema = load_schema_file(schema_path.resolve())
    global_defs = {}    # defName -> canonical file path
    file_to_def = {}    # canonical file path -> defName
    visited = set()

    # Check if this is a profile (top-level allOf with $refs)
    all_of = schema.get("allOf", [])
    composing_bbs = []
    for entry in all_of:
        if isinstance(entry, dict) and "$ref" in entry:
            ref = entry["$ref"]
            if isinstance(ref, str) and not ref.startswith("#"):
                bb_path = (schema_path.resolve().parent / ref).resolve()
                if bb_path.exists():
                    composing_bbs.append(bb_path)

    if composing_bbs:
        # Profile: collect from each composing BB
        for bb_path in composing_bbs:
            _collect_defs_from_bb(bb_path, global_defs, file_to_def, visited)
    else:
        # Non-profile: collect from the schema itself
        _collect_defs_from_bb(schema_path.resolve(), global_defs, file_to_def, visited)

    return global_defs, file_to_def


def _unique_promoted_name(target_name: str, file_path: Path,
                          inline_def_map: dict, file_to_def: dict) -> str:
    """Pick a unique global $defs name for a promoted inline def.

    Tries the bare def name first. If it collides with a BB-level $def
    (file_to_def) or another promoted entry pointing at a different source,
    disambiguates with the source file's parent-directory PascalCase name.
    """
    used = set(file_to_def.values()) | set(inline_def_map.values())
    if target_name not in used:
        return target_name
    parent = _derive_def_name(file_path)
    candidate = f"{parent}_{target_name}"
    if candidate not in used:
        return candidate
    i = 2
    while f"{parent}_{target_name}_{i}" in used:
        i += 1
    return f"{parent}_{target_name}_{i}"


def _promote_inline_def(file_path: Path, target_name: str,
                        inline_def_map: dict, file_to_def: dict) -> str:
    """Get or assign a promoted name for an inline def at (file_path, target_name)."""
    canonical = file_path.resolve()
    key = (canonical, target_name)
    if key in inline_def_map:
        return inline_def_map[key]
    name = _unique_promoted_name(target_name, canonical, inline_def_map, file_to_def)
    inline_def_map[key] = name
    return name


def _resolve_node_structured(node: Any, base_dir: Path, local_defs: dict,
                             file_to_def: dict, inline_def_map: dict,
                             current_file: Path | None, seen: set,
                             resolving_defs: frozenset = frozenset()) -> Any:
    """Phase 2 node walker: resolve $refs but emit #/$defs/X for known types.

    - External file $refs whose target is in file_to_def -> {"$ref": "#/$defs/Name"}
    - Fragment-only $refs (#/$defs/X) where X maps to a known file -> {"$ref": "#/$defs/GlobalName"}
    - Cyclic refs (local self-recursion or mutual cross-file cycles) -> promoted to
      `inline_def_map` and emitted as `{"$ref": "#/$defs/<promoted_name>"}`. Promoted
      defs are resolved into the output's $defs by `_resolve_promoted_defs`.
    - Internal $defs (not in file_to_def, not cyclic) -> resolved inline normally
    - Everything else -> recursed into

    resolving_defs tracks local def names currently being resolved so that the
    second visit to a given def name promotes it (instead of expanding forever).
    current_file is the schema file these local refs resolve against; needed so a
    promotion key can be (file_path, def_name).
    """
    if isinstance(node, dict):
        if "$ref" in node:
            ref = node["$ref"]
            siblings = {k: v for k, v in node.items() if k != "$ref"}

            resolved_ref = _resolve_ref_structured(ref, base_dir, local_defs,
                                                    file_to_def, inline_def_map,
                                                    current_file, seen,
                                                    resolving_defs)

            if siblings:
                siblings = _resolve_node_structured(siblings, base_dir, local_defs,
                                                     file_to_def, inline_def_map,
                                                     current_file, seen,
                                                     resolving_defs)
                if isinstance(resolved_ref, dict) and "$ref" not in resolved_ref:
                    resolved_ref = deep_merge(resolved_ref, siblings)
                elif isinstance(resolved_ref, dict) and "$ref" in resolved_ref:
                    # Draft 2020-12: sibling keywords next to $ref are evaluated
                    # alongside the referenced schema, so merge them directly
                    # rather than wrapping in allOf.
                    merged = dict(resolved_ref)
                    merged.update(siblings)
                    return merged
            return resolved_ref

        result = {}
        for k, v in node.items():
            if k == "$defs":
                continue  # Strip $defs; they're promoted to global
            result[k] = _resolve_node_structured(v, base_dir, local_defs,
                                                  file_to_def, inline_def_map,
                                                  current_file, seen,
                                                  resolving_defs)
        return result

    elif isinstance(node, list):
        return [_resolve_node_structured(item, base_dir, local_defs,
                                          file_to_def, inline_def_map,
                                          current_file, seen,
                                          resolving_defs) for item in node]
    return node


def _resolve_ref_structured(ref: str, base_dir: Path, local_defs: dict,
                             file_to_def: dict, inline_def_map: dict,
                             current_file: Path | None, seen: set,
                             resolving_defs: frozenset = frozenset()) -> Any:
    """Resolve a $ref, returning #/$defs/X for known types or inline content."""
    if ref == "#":
        return {"$comment": "circular-ref"}

    if ref.startswith("#/"):
        # Fragment-only ref (e.g., #/$defs/Identifier)
        pointer = ref[1:]
        parts = pointer.lstrip("/").split("/")
        if len(parts) == 2 and parts[0] == "$defs" and parts[1] in local_defs:
            def_name = parts[1]
            local_def = local_defs[def_name]
            # Pure $ref to external file? Use that file's BB-level promotion.
            if isinstance(local_def, dict) and "$ref" in local_def:
                inner_ref = local_def["$ref"]
                if isinstance(inner_ref, str) and not inner_ref.startswith("#") \
                        and not _is_url(inner_ref):
                    ref_path = (base_dir / inner_ref.split("#")[0]).resolve()
                    if ref_path in file_to_def:
                        return {"$ref": f"#/$defs/{file_to_def[ref_path]}"}
            # Inline def: promote to global $defs and emit $ref. This is uniform
            # whether or not the def participates in a cycle — `inline_low_use_defs`
            # will later collapse non-cyclic, low-use defs back inline.
            if current_file is not None:
                promoted = _promote_inline_def(current_file, def_name,
                                               inline_def_map, file_to_def)
                return {"$ref": f"#/$defs/{promoted}"}
            # No file context (shouldn't happen in structured mode) — fall back
            # to inline expansion with cycle detection.
            if def_name in resolving_defs:
                return {"$comment": f"self-referential: {def_name}"}
            return _resolve_node_structured(copy.deepcopy(local_def), base_dir,
                                            local_defs, file_to_def,
                                            inline_def_map, current_file, seen,
                                            resolving_defs | {def_name})
        return {"$comment": f"unresolved fragment ref: {ref}"}

    # File ref, possibly with fragment
    if "#" in ref:
        file_part, fragment = ref.split("#", 1)
    else:
        file_part, fragment = ref, None

    if _is_url(file_part):
        # URL refs: fall back to full inline resolution
        local_path = _fetch_url_schema(file_part)
        if local_path is None:
            return {"$comment": f"failed to fetch URL: {file_part}"}
        file_path = local_path
    else:
        file_path = (base_dir / file_part).resolve()

    if not file_path.exists() or _should_refetch(file_path):
        fetched = _fetch_relative_in_cache(file_path)
        if fetched is not None:
            file_path = fetched
        elif not file_path.exists():
            return {"$comment": f"file not found: {_display_source(file_path)}"}

    # If the target file (without fragment) is a known $def, emit a $ref
    if not fragment and file_path in file_to_def:
        return {"$ref": f"#/$defs/{file_to_def[file_path]}"}

    # For cross-file fragment refs to $defs
    if fragment:
        parts = fragment.lstrip("/").split("/")
        if len(parts) >= 2 and parts[0] == "$defs":
            raw_schema = load_schema_file(file_path)
            if isinstance(raw_schema, dict) and "$defs" in raw_schema:
                target_name = parts[1]
                target_def = raw_schema["$defs"].get(target_name)
                if isinstance(target_def, dict):
                    # Pure $ref to another file? Use that file's promoted name.
                    tref = target_def.get("$ref")
                    if isinstance(tref, str) and not tref.startswith("#") \
                            and not _is_url(tref):
                        ref_path = (file_path.parent / tref.split("#")[0]).resolve()
                        if ref_path in file_to_def:
                            return {"$ref": f"#/$defs/{file_to_def[ref_path]}"}
                    # Inline def: promote to global $defs and emit $ref.
                    promoted = _promote_inline_def(file_path, target_name,
                                                   inline_def_map, file_to_def)
                    return {"$ref": f"#/$defs/{promoted}"}
            return {"$comment": f"could not resolve fragment {fragment} in {_display_source(file_path)}"}

    # Not a known def — resolve fully with def-awareness
    return resolve_def_aware(file_path, file_to_def, inline_def_map, seen)


def resolve_def_aware(path: Path, file_to_def: dict, inline_def_map: dict,
                      seen: set) -> dict:
    """Phase 2: Resolve a schema file with def-awareness.

    Like resolve_file but emits #/$defs/X refs for known types instead of inlining.
    """
    canonical = path.resolve()
    if canonical in seen:
        return {"$comment": f"circular ref to {_display_source(canonical)}"}
    seen = seen | {canonical}

    schema = load_schema_file(canonical)
    if not isinstance(schema, dict):
        return schema

    # Build local defs dict (raw, unresolved) for fragment ref lookup
    local_defs = schema.get("$defs", {})

    resolved = _resolve_node_structured(schema, canonical.parent, local_defs,
                                         file_to_def, inline_def_map,
                                         current_file=canonical, seen=seen)

    # Remove $defs (already stripped by _resolve_node_structured, but just in case)
    if isinstance(resolved, dict):
        resolved.pop("$defs", None)

    return resolved


def _resolve_promoted_defs(inline_def_map: dict, file_to_def: dict) -> dict:
    """Resolve every promoted (file, def_name) entry into a structured $def body.

    Iterates because resolving one def can introduce more promotions (e.g. a
    promoted Reference references ControlledVocabularyEntry, which then needs
    its own promotion).
    """
    resolved: dict[str, Any] = {}
    while True:
        pending = [k for k, name in inline_def_map.items() if name not in resolved]
        if not pending:
            break
        for key in pending:
            file_path, def_name = key
            promoted_name = inline_def_map[key]
            raw = load_schema_file(file_path)
            if not isinstance(raw, dict):
                resolved[promoted_name] = {}
                continue
            target_def = raw.get("$defs", {}).get(def_name)
            if not isinstance(target_def, dict):
                resolved[promoted_name] = {}
                continue
            local_defs = raw.get("$defs", {})
            body = _resolve_node_structured(
                copy.deepcopy(target_def), file_path.parent, local_defs,
                file_to_def, inline_def_map, current_file=file_path,
                seen=set(), resolving_defs=frozenset({def_name})
            )
            if isinstance(body, dict):
                body.pop("$defs", None)
            resolved[promoted_name] = body
    return resolved


def merge_profile_structured(profile_path: Path, global_defs: dict,
                              file_to_def: dict, inline_def_map: dict) -> dict:
    """Phase 3: Merge composing BBs for a profile, preserving $defs references.

    Returns the merged schema with properties, allOf constraints, and $defs.
    """
    schema = load_schema_file(profile_path.resolve())
    base_dir = profile_path.resolve().parent

    top_all_of = schema.get("allOf", [])
    merged_properties = {}
    constraint_entries = []  # allOf entries that aren't composing BB refs

    for entry in top_all_of:
        if isinstance(entry, dict) and "$ref" in entry:
            ref = entry["$ref"]
            if isinstance(ref, str) and not ref.startswith("#"):
                bb_path = (base_dir / ref).resolve()
                if bb_path.exists():
                    # Resolve the BB with def-awareness
                    resolved_bb = resolve_def_aware(bb_path, file_to_def,
                                                    inline_def_map, seen=set())

                    # Extract properties and merge
                    bb_props = resolved_bb.get("properties", {})
                    merged_properties = _deep_merge_inner(merged_properties, bb_props,
                                                          in_properties=True)

                    # Process allOf entries from the BB: merge properties,
                    # collect non-property constraints
                    bb_allof = resolved_bb.get("allOf", [])
                    for constraint in bb_allof:
                        if isinstance(constraint, dict) and "properties" in constraint:
                            # Merge properties from allOf sub-entries
                            sub_props = constraint.get("properties", {})
                            merged_properties = _deep_merge_inner(
                                merged_properties, sub_props, in_properties=True)
                            # Keep non-properties parts as constraints
                            non_prop = {k: v for k, v in constraint.items()
                                        if k != "properties"}
                            if non_prop:
                                constraint_entries.append(non_prop)
                        else:
                            constraint_entries.append(constraint)

                    # Top-level keys other than the ones already handled
                    # (`properties`, `allOf`, identity/metadata) — for example
                    # `required`, `contains`, `minProperties` — must remain at
                    # schema level, not be stuffed into `properties`. Push each
                    # as its own allOf constraint so multiple composing BBs'
                    # required-lists (etc.) compose by intersection.
                    # `if`/`then`/`else` are one coupled construct and must stay
                    # in a SINGLE entry: split across entries, `if` alone is a
                    # no-op and `then` alone is ignored (JSON Schema 2020-12),
                    # so the conditional silently stops constraining anything.
                    conditional = {k: resolved_bb[k] for k in _CONDITIONAL_KEYS
                                   if k in resolved_bb}
                    for k, v in resolved_bb.items():
                        if k in ("properties", "allOf", "$schema", "$defs",
                                 "type", "title", "description"):
                            continue
                        if k in _CONDITIONAL_KEYS:
                            continue
                        constraint_entries.append({k: v})
                    if conditional:
                        constraint_entries.append(conditional)
                    continue

        # Non-$ref allOf entries are constraint entries
        if isinstance(entry, dict):
            resolved_entry = _resolve_node_structured(
                entry, base_dir, schema.get("$defs", {}),
                file_to_def, inline_def_map,
                current_file=profile_path.resolve(), seen=set())
            constraint_entries.append(resolved_entry)

    # Resolve global $defs
    resolved_defs = {}
    for def_name, def_path in global_defs.items():
        resolved_defs[def_name] = resolve_def_aware(def_path, file_to_def,
                                                    inline_def_map, seen=set())

    # Build output schema
    result = {}
    if "$schema" in schema:
        result["$schema"] = schema["$schema"]
    result["type"] = schema.get("type", "object")
    if "title" in schema:
        result["title"] = schema["title"]
    if "description" in schema:
        result["description"] = schema["description"]

    if merged_properties:
        result["properties"] = merged_properties

    if constraint_entries:
        result["allOf"] = constraint_entries

    if resolved_defs:
        result["$defs"] = resolved_defs

    return result


def _merge_non_profile_structured(schema_path: Path, global_defs: dict,
                                   file_to_def: dict, inline_def_map: dict) -> dict:
    """Resolve a non-profile BB with def-awareness and attach global $defs."""
    resolved = resolve_def_aware(schema_path.resolve(), file_to_def,
                                  inline_def_map, seen=set())

    # Resolve global $defs
    resolved_defs = {}
    for def_name, def_path in global_defs.items():
        resolved_defs[def_name] = resolve_def_aware(def_path, file_to_def,
                                                    inline_def_map, seen=set())

    # The document's OWN $defs. resolve_def_aware drops them deliberately — a normal BB's local defs
    # are hoisted into global_defs by collect_global_defs, which scans REFERENCED files and so never
    # picks up the root's own. That is invisible until a schema's $defs are its whole point: every
    # composition module under BaseSchema/modules/ resolved to nothing but $schema, title and
    # description, because all nine of ReportingCore's defs went out this way. Added with setdefault
    # so a global of the same name still wins, leaving existing behaviour alone.
    own = load_schema_file(schema_path.resolve()).get("$defs") or {}
    for def_name, def_body in own.items():
        resolved_defs.setdefault(def_name, _resolve_node_structured(
            def_body, schema_path.parent, own, file_to_def, inline_def_map,
            current_file=schema_path.resolve(), seen=set()))

    if resolved_defs:
        resolved["$defs"] = resolved_defs

    return resolved


def count_def_refs(schema: Any) -> dict:
    """Phase 4: Count occurrences of {"$ref": "#/$defs/X"} in the schema."""
    counts = {}
    _count_refs_walk(schema, counts)
    return counts


def _count_refs_walk(node: Any, counts: dict):
    if isinstance(node, dict):
        if "$ref" in node:
            ref = node["$ref"]
            if isinstance(ref, str) and ref.startswith("#/$defs/"):
                name = ref[len("#/$defs/"):]
                counts[name] = counts.get(name, 0) + 1
        for v in node.values():
            _count_refs_walk(v, counts)
    elif isinstance(node, list):
        for item in node:
            _count_refs_walk(item, counts)


def _has_ref_to(node: Any, target_name: str) -> bool:
    """Return True if `node` contains any `$ref: #/$defs/<target_name>`."""
    target = f"#/$defs/{target_name}"
    if isinstance(node, dict):
        if node.get("$ref") == target:
            return True
        return any(_has_ref_to(v, target_name) for v in node.values())
    if isinstance(node, list):
        return any(_has_ref_to(item, target_name) for item in node)
    return False


def _refs_in(node: Any) -> set[str]:
    """Every `#/$defs/<name>` referenced anywhere in `node`, collected in ONE walk.

    The counterpart of _has_ref_to, inverted. Asking "does this body reference X?" once per
    candidate X meant re-walking the body for every def in the file; collecting the targets
    instead answers the same question for all of them at once.
    """
    out: set[str] = set()
    stack = [node]
    while stack:
        n = stack.pop()
        if isinstance(n, dict):
            r = n.get("$ref")
            if isinstance(r, str) and r.startswith("#/$defs/"):
                out.add(r[len("#/$defs/"):])
            stack.extend(n.values())
        elif isinstance(n, list):
            stack.extend(n)
    return out


def _cyclic_defs(defs: dict) -> set[str]:
    """The names that participate in a $defs cycle, direct or transitive.

    One walk per body builds the edge map; then each def's reachable set is closed over that
    map and a def is cyclic iff it reaches itself. Identical relation to the pairwise
    _has_ref_to test it replaces, so identical answers -- see _refs_in for why the pairwise
    form was expensive.
    """
    edges = {name: (_refs_in(body) & set(defs)) for name, body in defs.items()}
    cyclic: set[str] = set()
    for start in edges:
        reachable: set[str] = set()
        stack = list(edges[start])
        while stack:
            cur = stack.pop()
            if cur in reachable:
                continue
            reachable.add(cur)
            stack.extend(edges.get(cur, ()))
        if start in reachable:
            cyclic.add(start)
    return cyclic


def _is_in_cycle(name: str, defs: dict) -> bool:
    """Return True if `name` participates in a $defs cycle (direct or transitive).

    Kept for callers that ask about one name. inline_low_use_defs uses _cyclic_defs instead,
    which answers for every name at the cost of one pass.
    """
    return name in defs and name in _cyclic_defs(defs)


_DEFS_ONLY_META = {"$schema", "$id", "title", "description", "$comment", "$defs"}


def _has_structure_outside_defs(schema: dict) -> bool:
    """True unless the document is nothing but metadata and `$defs`.

    A defs-only schema is a library of named shapes for other files to reference, not a schema that
    constrains anything itself — the composition modules are the case in hand.
    """
    return bool(set(schema) - _DEFS_ONLY_META)


def inline_low_use_defs(schema: dict, threshold: int = 2) -> dict:
    """Phase 5: Inline $defs used <= threshold times. Iterate until stable.

    Inlines one def per pass to avoid dangling refs when an inlined def's
    content references another def that was removed in the same pass.
    Cyclic defs (direct or mutual) are kept as $refs even at low use counts,
    because inlining them would leave dangling self-references.
    """
    schema = copy.deepcopy(schema)
    while True:
        counts = count_def_refs(schema)
        defs = schema.get("$defs", {})
        # Once per pass, not once per candidate: the cyclic set is a property of this pass's
        # $defs, and asking per name re-derived the whole graph each time.
        cyclic = _cyclic_defs(defs)
        # Find one def to inline
        to_inline = None
        for name in list(defs):
            if counts.get(name, 0) <= threshold:
                if name in cyclic:
                    continue
                to_inline = name
                break
        if to_inline is None:
            break
        replacement = defs.pop(to_inline)
        schema = _replace_ref_everywhere(schema, to_inline, replacement)
        if not defs:
            schema.pop("$defs", None)
            break
    return schema


def _replace_ref_everywhere(node: Any, def_name: str, replacement: Any) -> Any:
    """Replace all {"$ref": "#/$defs/<def_name>"} with the replacement content."""
    if isinstance(node, dict):
        if "$ref" in node and node["$ref"] == f"#/$defs/{def_name}":
            siblings = {k: v for k, v in node.items() if k != "$ref"}
            result = copy.deepcopy(replacement)
            if siblings and isinstance(result, dict):
                result = deep_merge(result, siblings)
            return result
        return {k: _replace_ref_everywhere(v, def_name, replacement)
                for k, v in node.items()}
    elif isinstance(node, list):
        return [_replace_ref_everywhere(item, def_name, replacement) for item in node]
    return node


def _is_profile_schema(schema: dict) -> bool:
    """Check if a schema is a profile (top-level allOf with external $refs only)."""
    all_of = schema.get("allOf", [])
    if not all_of:
        return False
    # A profile has allOf entries that are all external $refs
    has_ext_ref = False
    for entry in all_of:
        if isinstance(entry, dict) and "$ref" in entry:
            ref = entry["$ref"]
            if isinstance(ref, str) and not ref.startswith("#"):
                has_ext_ref = True
    # Also check: no properties at top level (profiles just compose BBs)
    return has_ext_ref and "properties" not in schema


def _is_type_library(schema_path: Path) -> bool:
    """Does this block exist to publish $defs for others to $ref?

    Marked with `isTypeLibrary: true` in bblock.json -- the same flag
    audit_building_blocks.py uses to skip the example check, since a type
    library has no instances of its own to exemplify.

    It matters here because the low-use inlining pass would otherwise
    delete the block's entire reason for existing. A type library's $defs
    are referenced from OUTSIDE the file, so their internal use count is
    zero, and a def used zero times is inlined into nothing and dropped.
    cdifBioschemasProperties lost all 8 -- ComputationalWorkflow and
    Sample vanished outright -- while the source still declared them.
    """
    bblock = schema_path.parent / "bblock.json"
    if not bblock.exists():
        return False
    try:
        return bool(json.loads(bblock.read_text(encoding="utf-8"))
                    .get("isTypeLibrary", False))
    except (json.JSONDecodeError, OSError):
        return False


def resolve_structured(schema_path: Path) -> dict:
    """Orchestrator: produce a structured schema with $defs.

    Phase 1: collect global $defs
    Phase 2-3: resolve/merge with def-awareness
    Phase 4-5: count and inline low-use defs
    Phase 6: strip metadata, output
    """
    schema_path = schema_path.resolve()
    schema = load_schema_file(schema_path)

    # Phase 1: collect global defs
    global_defs, file_to_def = collect_global_defs(schema_path)

    print(f"  Collected {len(global_defs)} global $defs", file=sys.stderr)
    for name, path in sorted(global_defs.items()):
        rel = path.relative_to(REPO_ROOT) if path.is_relative_to(REPO_ROOT) else path
        print(f"    {name}: {rel}", file=sys.stderr)

    # Phase 2-3: resolve/merge. inline_def_map collects (file, def_name) pairs
    # encountered as cross-file or cyclic inline refs; each gets a unique
    # promoted name and is later resolved into a top-level $def.
    inline_def_map: dict = {}
    if _is_profile_schema(schema):
        result = merge_profile_structured(schema_path, global_defs, file_to_def,
                                          inline_def_map)
    else:
        result = _merge_non_profile_structured(schema_path, global_defs, file_to_def,
                                               inline_def_map)

    # A type library exists to publish $defs for OTHER blocks to $ref.
    # Those defs are, by definition, not reachable from this block's own
    # properties, so the merge above never encounters them and never
    # collects them. Seed them explicitly and let Phase 3.5 resolve them
    # like any other promoted def.
    #
    # Without this the artifact ships without the thing it exists to
    # provide: ddicdiDataTypes declares 28 $defs and its published
    # resolvedSchema.json contains none of them.
    if _is_type_library(schema_path):
        for def_name in (schema.get("$defs") or {}):
            inline_def_map.setdefault((schema_path, def_name), def_name)

    # Phase 3.5: resolve every promoted inline def and merge into $defs.
    if inline_def_map:
        promoted_resolved = _resolve_promoted_defs(inline_def_map, file_to_def)
        existing = result.get("$defs", {}) or {}
        existing.update(promoted_resolved)
        result["$defs"] = existing
        print(f"  Promoted {len(promoted_resolved)} inline $defs ({', '.join(sorted(promoted_resolved.keys()))})",
              file=sys.stderr)

    # Phase 4-5: inline low-use defs (skips cyclic ones automatically).
    #
    # Skipped for a block whose $defs ARE its public surface. Inlining prunes a $def the document
    # itself barely references, which is right for a local helper and wrong here: those defs are
    # $ref'd from OTHER files, so every internal use count is zero and the pass would delete all of
    # them. TWO independent tests, because neither subsumes the other:
    #
    #   isTypeLibrary         declared in bblock.json, so authoritative where it is set -- but only
    #                         6 of 241 blocks in geochemBuildingBlocks set it, and none of the
    #                         composition modules do.
    #   no structure outside  a defs-only document has nothing to inline INTO, so the pass has no
    #   $defs                 work there. This is the test that caught the modules, which were
    #                         losing every def and publishing a resolvedSchema.json holding
    #                         nothing but $schema, title and description.
    if _is_type_library(schema_path):
        print("  Type library (isTypeLibrary=true): keeping all $defs, "
              "skipping low-use inlining", file=sys.stderr)
    elif not _has_structure_outside_defs(result):
        print("  No structure outside $defs: keeping all $defs, skipping low-use inlining",
              file=sys.stderr)
    else:
        result = inline_low_use_defs(result, threshold=2)

    # Phase 6: strip metadata
    result = strip_metadata_keys(result, is_root=True)

    # Phase 7: drop the allOf husks flattening left behind. Last, so it also clears any
    # branch the earlier phases emptied.
    result = prune_noop_allof(result)

    return result


def resolve_and_write_structured(schema_path: Path, allow_unresolved: bool = False) -> Path:
    """Resolve structured and write resolvedSchema.json next to schema. Returns output path.

    Resolve, INSPECT, then write. A schema whose refs did not resolve is not written and
    raises UnresolvedRefs instead: a degraded artifact must not quietly replace a good one
    on disk. The check lives here rather than in main() because build_pathdriven.py calls
    this directly, and a pipeline stage writing a schema with a missing branch is the same
    failure as the CLI doing it.

    Writes LF explicitly. Without it this wrote the platform default, so every resolve on
    Windows rewrote all 240 files with CRLF and buried the real changes -- one regeneration
    reported 486 modified files when 24 had actually changed.
    """
    structured = resolve_structured(schema_path)
    unresolved = find_unresolved(structured) + find_self_referential_defs(structured)
    if unresolved and not allow_unresolved:
        raise UnresolvedRefs(schema_path, unresolved)
    out_path = schema_path.parent / "resolvedSchema.json"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(structured, indent=2, ensure_ascii=False) + "\n")
    return out_path


# ---------------------------------------------------------------------------
# Profile entry point resolution
# ---------------------------------------------------------------------------

def _find_profile_dir(name: str) -> Path:
    """Find a BB directory by its (pre-reorg) identity name under the group-by-technique layout —
    including the role-renamed dirs (<x>TAPP, detail<X>, ada<X>, geochem profiles). Falls back to
    the legacy flat profiles/ layout."""
    import bb_locate
    hit = bb_locate.find_bb_dir(name, SOURCES_DIR)
    if hit is not None:
        return hit
    legacy = SOURCES_DIR / "profiles"
    if legacy.exists():
        for subdir in legacy.iterdir():
            if subdir.is_dir() and (subdir / name).is_dir():
                return subdir / name
    raise FileNotFoundError(f"Profile/BB directory not found: {name}")


def find_profile_schema(name: str) -> Path:
    """Find the schema entry point for a profile name."""
    try:
        profile_dir = _find_profile_dir(name)
    except FileNotFoundError:
        print(f"ERROR: Cannot find schema for profile '{name}'", file=sys.stderr)
        print(f"  Looked in: {SOURCES_DIR / 'profiles'}", file=sys.stderr)
        sys.exit(1)

    # Try schema.yaml first
    yaml_path = profile_dir / "schema.yaml"
    if yaml_path.exists():
        return yaml_path

    # Fall back to any .json file in the profile directory (e.g., CDIFDiscoveryProfileSchema.json)
    json_files = sorted(profile_dir.glob("*Schema.json"))
    if json_files:
        return json_files[0]
    # Try any .json that isn't bblock.json or example files
    for jf in sorted(profile_dir.glob("*.json")):
        if jf.name not in ("bblock.json",) and "example" not in jf.name.lower():
            return jf

    print(f"ERROR: Cannot find schema for profile '{name}'", file=sys.stderr)
    print(f"  Looked in: {profile_dir}", file=sys.stderr)
    sys.exit(1)


# ---------------------------------------------------------------------------
# Scan for building blocks with external $refs
# ---------------------------------------------------------------------------

def _has_external_refs(node: Any) -> bool:
    """Return True if *node* contains any $ref pointing to an external file."""
    if isinstance(node, dict):
        if "$ref" in node and not node["$ref"].startswith("#"):
            return True
        return any(_has_external_refs(v) for v in node.values())
    if isinstance(node, list):
        return any(_has_external_refs(item) for item in node)
    return False


def find_all_schemas_with_external_refs() -> list[Path]:
    """Find every schema.yaml under _sources/ that contains external $refs."""
    results = []
    for schema_path in sorted(SOURCES_DIR.rglob("schema.yaml")):
        schema = load_schema_file(schema_path)
        if isinstance(schema, dict) and _has_external_refs(schema):
            results.append(schema_path)
    return results


def find_all_resolvable_schemas() -> list[Path]:
    """Every schema.yaml `--all` should refresh.

    External $refs are one reason to resolve a block. The other is that a
    `resolvedSchema.json` already exists beside it: that file is published
    and consumed, so leaving it behind after a source edit makes it a lie.

    Selecting on external refs alone skipped 13 blocks that ship a resolved
    schema -- among them cdifCodelist, cdifConceptScheme, skosConcept and
    identifier. Editing any of their schema.yaml files and running `--all`
    refreshed nothing, and said nothing about it.
    """
    with_refs = set(find_all_schemas_with_external_refs())
    results = list(with_refs)
    for schema_path in sorted(SOURCES_DIR.rglob("schema.yaml")):
        if schema_path in with_refs:
            continue
        if (schema_path.parent / "resolvedSchema.json").exists():
            results.append(schema_path)
    return sorted(results)




# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _report_unresolved(broken: list) -> None:
    """Print what could not be resolved, and where it belonged.

    This used to be a WARNING line on stderr followed by a written file, so a
    ref that had gone dead produced a schema missing whole branches and a run
    that still looked successful. ecrrBuildingBlocks is what that policy
    produces given time: all 25 of its cross-repo refs 404, and its committed
    resolvedSchema.json were generated with every one of them failing.
    """
    print("\nERROR: refs could not be resolved. Nothing was written for the "
          "schemas listed below --", file=sys.stderr)
    print("a schema missing the content behind a ref is not a valid stand-in "
          "for one that has it.\n", file=sys.stderr)
    for name, items in broken:
        print(f"  {name}", file=sys.stderr)
        for loc, comment in items[:8]:
            print(f"      {loc}\n        {comment}", file=sys.stderr)
        if len(items) > 8:
            print(f"      ... and {len(items) - 8} more", file=sys.stderr)
    print("\nUsual causes: the target moved (check for a rename), the host is "
          "wrong, or the\nfragment no longer exists in the target file. To "
          "write anyway, leaving placeholders\nwhere the content should be, "
          "re-run with --allow-unresolved.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="Resolve OGC Building Block schemas into a single complete JSON Schema.",
    )
    parser.add_argument(
        "profile",
        nargs="?",
        help="Profile name (e.g., adaEPMA, adaProduct, CDIFDiscoveryProfile)",
    )
    parser.add_argument(
        "--file",
        type=Path,
        help="Resolve an arbitrary schema file instead of a profile",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Find and resolve all building blocks with external $refs",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Write to this path instead of the schema's own "
             "resolvedSchema.json. Ignored with --all.",
    )
    parser.add_argument(
        "--stdout",
        action="store_true",
        help="Print the resolved schema instead of writing it. Was the "
             "default, which silently left resolvedSchema.json stale.",
    )
    parser.add_argument(
        "--structured",
        action="store_true",
        help="(deprecated, ignored — structured form is now the only output mode)",
    )
    parser.add_argument(
        "--only",
        action="append",
        default=[],
        help="with --all, restrict the techniqueProfile schemas to those whose path contains one "
             "of these (repeatable; e.g. --only EPMA --only LA-Q-ICPMS). Shared schemas under "
             "BaseSchema/ and registry/ are ALWAYS resolved, because the module and registry "
             "stages rebuild them on every run and a stale resolvedSchema there is what silently "
             "poisons every technique that composes it.",
    )
    parser.add_argument(
        "--allow-unresolved",
        action="store_true",
        help="write the schema even when refs did not resolve, leaving placeholders where "
             "the content should be. Off by default: validate_examples.py reads "
             "resolvedSchema.json, so a schema missing a branch makes the examples that "
             "should have failed pass instead.",
    )
    parser.add_argument(
        "--refresh-remote",
        action="store_true",
        help="fetch remote $refs from the network and re-pin them under vendor/remote. Without "
             "this the vendored copies are used and a missing one is an error, so a build "
             "cannot silently pick up an upstream change.",
    )
    args = parser.parse_args()

    global _ALLOW_FETCH
    _ALLOW_FETCH = args.refresh_remote
    _load_lock()

    if args.all:
        # mbb's discovery, which also picks up a block that HAS a resolvedSchema.json but no
        # external refs -- those were skipped entirely before, so a stale one was never refreshed.
        schemas = find_all_resolvable_schemas()
        if args.only:
            keep = []
            for sp in schemas:
                rel = str(sp).replace("\\", "/")
                if "/techniqueProfile/" not in rel or any(o in rel for o in args.only):
                    keep.append(sp)
            print(f"--only {', '.join(args.only)}: {len(keep)} of {len(schemas)} schemas "
                  f"({len(schemas) - len(keep)} technique schemas skipped)", file=sys.stderr)
            schemas = keep
        print(f"Found {len(schemas)} building blocks to resolve "
              f"(external $refs, or an existing resolvedSchema.json)", file=sys.stderr)
        changed = 0
        broken: list[tuple[Path, list[tuple[str, str]]]] = []
        for schema_path in schemas:
            rel = schema_path.relative_to(REPO_ROOT)
            out_path = schema_path.parent / "resolvedSchema.json"

            # Resolve first, inspect, then write. A schema whose refs did not resolve is NOT
            # written: a degraded artifact must not quietly replace a good one on disk.
            structured = resolve_structured(schema_path)
            unresolved = find_unresolved(structured) + find_self_referential_defs(structured)
            if unresolved and not args.allow_unresolved:
                broken.append((rel, unresolved))
                print(f"  UNRESOLVED  {rel} ({len(unresolved)} ref(s)) - not written",
                      file=sys.stderr)
                continue

            # Bytes, not text: text mode normalises line endings, so a CRLF file compared equal
            # to LF output and every run reported "0 updated" while rewriting every file.
            previous = out_path.read_bytes() if out_path.exists() else None
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(structured, indent=2, ensure_ascii=False) + "\n")
            if previous != out_path.read_bytes():
                changed += 1
                print(f"  UPDATED  {rel}", file=sys.stderr)
        # Say what MOVED, not just how many ran: a bare "Resolved 240 schemas" reads the same
        # whether it rewrote everything or nothing.
        ok = len(schemas) - len(broken)
        print(f"Resolved {ok} schemas: {changed} updated, {ok - changed} already current",
              file=sys.stderr)
        _save_lock()
        if broken:
            _report_unresolved(broken)
            sys.exit(1)
        return

    if not args.profile and not args.file:
        parser.error("Specify a profile name, --file <path>, or --all")

    if args.file:
        schema_path = args.file.resolve()
        if not schema_path.exists():
            print(f"ERROR: File not found: {schema_path}", file=sys.stderr)
            sys.exit(1)
    else:
        schema_path = find_profile_schema(args.profile)

    print(f"Resolving: {schema_path}", file=sys.stderr)

    structured = resolve_structured(schema_path)

    unresolved = find_unresolved(structured) + find_self_referential_defs(structured)
    if unresolved and not args.allow_unresolved:
        _report_unresolved([(schema_path, unresolved)])
        sys.exit(1)

    output_json = json.dumps(structured, indent=2, ensure_ascii=False) + "\n"

    # Write in place unless told otherwise. Printing used to be the default,
    # and it made `resolve_schema.py cdifManifest` look like it had done the
    # job -- it reported the $defs and the byte count on stderr while the
    # resolvedSchema.json beside the source stayed stale. `--all` wrote in
    # place, so one tool had two opposite behaviours and the quieter one was
    # the default.
    if args.stdout:
        sys.stdout.write(output_json)
    else:
        out_path = args.output or (schema_path.parent / "resolvedSchema.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        # Compare and write raw bytes. Reading in text mode normalises line
        # endings, so a file already on disk as CRLF compared equal to LF
        # output and reported "unchanged" while git saw every line change.
        expected = output_json.encode("utf-8")
        previous = out_path.read_bytes() if out_path.exists() else None
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(output_json)
        state = "unchanged" if previous == expected else "updated"
        print(f"Wrote: {out_path} ({state})", file=sys.stderr)

    defs = structured.get("$defs", {})
    print(f"  $defs: {len(defs)} ({', '.join(sorted(defs.keys()))})",
          file=sys.stderr)
    print(f"  Size: {len(output_json):,} bytes", file=sys.stderr)
    _save_lock()


if __name__ == "__main__":
    main()
