#!/usr/bin/env python3
"""Audit the release-repo Implementation Guides against the schemas they describe.

Phase 1 of the IG generator work: this tool *detects* drift, it never rewrites a
guide. The guides were produced once by ``generate_ig_draft.py`` and hand-edited
thereafter, so nothing has connected them to their schema since. Three failure
modes follow from that, and this checks for all three:

  undeclared   a guide documents a property that appears nowhere in the profile
               schema. The profiles are open-world, so a record copied from the
               guide validates green while the property carries no meaning --
               the defect is invisible to every validator CDIF runs.
  cardinality  a guide states Required for a property the schema never requires,
               or Optional for one it always requires. The second direction
               fails records outright.
  divergence   the same property documented at materially different depth in two
               guides, or carrying a Cardinality bullet with no Description.

What it deliberately does NOT check: the free-text **Content:** bullet. The
guides describe content in a prose vocabulary ("string, object reference, or
DefinedTerm") that does not map onto JSON Schema types without a translation
table, and a check that guesses would report noise rather than defects.

Property blocks are located with ``clean_ig.py``'s parser so this tool and the
cleaner agree on what a property block is; the guide/profile mapping is taken
from ``sync_release_repos.py`` so there is one table, not two.

It reads the **$ref graph** under ``_sources/``, not the generated
``*StructuredSchema.json``. The resolver inlines every ``$ref`` into an
anonymous object, so ``schema:distribution`` arrives as ``anyOf: [{required:
[@type]}, {required: [serviceType, potentialAction, termsOfService]}]`` when the
source says ``anyOf: [{$ref: DataDownload}, {$ref: WebAPI}]`` -- a union of two
named types whose three properties are the WebAPI block's own contract. Reading
the flattened form, the tool reported each of them, in four guides, as wrongly
documented. Walking the graph keeps the branch identity.

Usage:
    python tools/audit_ig_consistency.py                  # all guides, all checks
    python tools/audit_ig_consistency.py -c undeclared    # one check
    python tools/audit_ig_consistency.py -g profile-core  # one guide
    python tools/audit_ig_consistency.py --strict         # exit 1 on any finding
    python tools/audit_ig_consistency.py --self-test      # prove the checks fire
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

MBB_ROOT = Path(__file__).resolve().parent.parent
CDIF_ROOT = MBB_ROOT.parent
CHECKS = ("undeclared", "cardinality", "divergence")


def _load(name):
    spec = importlib.util.spec_from_file_location(name, MBB_ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


clean_ig = _load("clean_ig")
sync_release_repos = _load("sync_release_repos")
resolve_schema = _load("resolve_schema")   # load_schema_file, resolve_fragment

FIELD_RE = re.compile(r"^\s*[-*]?\s*\*\*([A-Za-z][A-Za-z /]*?)\s*:?\*\*\s*(.*)$")


def guide_path(repo_rel):
    """The single *ImplementationGuide.md in a release repo, or None."""
    d = CDIF_ROOT / repo_rel
    hits = sorted(p for p in d.glob("*ImplementationGuide.md") if p.is_file())
    return hits[0] if hits else None


def prop_name(title):
    """Property name from a heading: drop anchors and markdown emphasis.

    Underscores are preserved -- cdi:has_DataStructureComponent is a real DDI-CDI
    name, and stripping `_` as emphasis turns it into a phantom missing property.
    """
    t = re.sub(r"\{#[^}]+\}", "", title or "")
    t = t.replace("\\", "").replace('"', "").replace("'", "")
    t = re.sub(r"\*\*|\*|`", "", t)
    # `prov: wasGeneratedBy` is a heading typo for a real property, not a
    # different property -- normalise so it resolves instead of reporting a
    # phantom missing one.
    t = re.sub(r"\s*:\s*", ":", t)
    return t.strip().rstrip(":").strip()


# A property heading is a single token, optionally prefixed. clean_ig.is_property
# also accepts any lowercase-initial heading, which sweeps in narrative titles
# ("identifier and version identify different things"); those are not properties
# and reporting them as undeclared is noise, not a finding.
PROP_TOKEN_RE = re.compile(r"^@?[A-Za-z][\w.\-]*(?::[A-Za-z_@][\w.\-]*)?$")


def parse_fields(body_text):
    """The **Label:** bullets of a property block, lowercased keys."""
    out, cur = {}, None
    for ln in body_text.splitlines():
        m = FIELD_RE.match(ln)
        if m:
            cur = m.group(1).strip().lower()
            out[cur] = m.group(2).strip()
        elif cur and ln.strip():
            out[cur] += " " + ln.strip()
    return out


def read_guide(path):
    """[{name, line, fields, body}] for each property block in a guide."""
    text = path.read_text(encoding="utf-8", errors="replace")
    blocks = clean_ig.parse_blocks(text)
    out = []
    for b in blocks:
        if b["level"] == 0:
            continue
        # parse_blocks records this; do not recover it by re-scanning for
        # HEADING_RE, which has no fence tracking. A `#` comment inside a code
        # fence is then counted as a heading and every later block reports the
        # line of the PREVIOUS one -- which still looks like a heading, so the
        # error is invisible until you read the block it names. One such comment
        # in CDIFDiscoveryImplementationGuide.md misplaced edits three times.
        line = b["line"]
        if not clean_ig.is_property(b):
            continue
        body = "".join(b["body"])
        name = prop_name(b["title"])
        if not name or name in ("@type", "@id", "@context"):
            continue
        if not PROP_TOKEN_RE.match(name):
            continue
        out.append({"name": name, "line": line, "fields": parse_fields(body), "body": body})
    return out


def _is_sealed_ref(branch):
    """The `{'@id': ...}` reference form: sealed, and requiring only @id."""
    return (isinstance(branch, dict)
            and branch.get("additionalProperties") is False
            and list(branch.get("required") or []) == ["@id"])


def _inline_of_ref_idiom(branches):
    """For `anyOf: [inline class, sealed @id reference]`, return the inline branch.

    Returns None when this is a genuine choice between alternatives, in which
    case no branch's `required` holds unconditionally.
    """
    if len(branches) != 2:
        return None
    sealed = [b for b in branches if _is_sealed_ref(b)]
    others = [b for b in branches if not _is_sealed_ref(b)]
    if len(sealed) == 1 and len(others) == 1 and isinstance(others[0], dict):
        return others[0]
    return None


def resolve_bare(name, declared):
    """Which declared property an UNPREFIXED guide heading means.

    The guides write schema.org properties bare (`name`, `identifier`, `url`)
    and give everything else an explicit prefix: measured across the 12 guides,
    352 bare headings resolve to exactly one `schema:` property and 4 to
    `dcterms:`. So `schema:<name>` wins whenever it is declared.

    This matters more than it looks. 53 bare headings have several candidates
    (`name` is both `cdif:name` and `schema:name`), and picking by sort order
    chose `cdif:name` -- never required -- and reported `schema:name`, required
    in two scopes, as a property "the schema never requires". Sorting had fixed
    an earlier non-determinism here, which made the wrong answer a *stable*
    wrong answer rather than a correct one.

    Where `schema:` is not among the candidates and there is more than one, the
    heading is genuinely ambiguous and this returns None rather than guessing.
    """
    cands = [d for d in declared if d.split(":")[-1] == name]
    if not cands:
        return None
    if len(cands) == 1:
        return cands[0]
    return next((d for d in cands if d.startswith("schema:")), None)


def index_schema(schema, base_dir=None):
    """Every property the profile declares, and where it is required.

    With `base_dir`, `$ref`s are followed across files and the **$ref graph** is
    walked rather than a resolved schema. That difference is not cosmetic. The
    generated `*StructuredSchema.json` inlines every `$ref` into an anonymous
    object, so `schema:distribution` arrives as

        anyOf: [ {required: [@type]}, {required: [serviceType, potentialAction,
                 termsOfService]} ]

    where the source says

        anyOf: [ {$ref: DataDownload}, {$ref: WebAPI} ]

    -- a union of two named types, in which the three properties are the WebAPI
    block's own contract. Reading the flattened form, the tool could only guess
    at a relationship between the branches, and guessed wrong. Walking the graph
    keeps the branch's identity, so requiredness can be stated as "required when
    the distribution is a WebAPI".

    Returns (declared, required_scopes, property_scopes, repeatable,
    required_anywhere, choice_groups, type_unions).
    """
    declared, required_scopes, property_scopes, repeatable = set(), {}, {}, set()
    required_anywhere = set()
    choice_groups = {}          # prop -> {(scope, frozenset) 'at least one of'}
    type_unions = {}            # prop -> {named type that requires it}
    type_names = set()          # $defs / block names -- these are CLASSES,
                                # not properties, however a guide heads them

    def note(scope, props, required, conditional_required=()):
        for name, spec in (props or {}).items():
            declared.add(name)
            property_scopes.setdefault(name, set()).add(scope)
            if isinstance(spec, dict) and spec.get("type") == "array":
                repeatable.add(name)
        for name in (required or []):
            required_scopes.setdefault(name, set()).add(scope)
        required_anywhere.update(required or ())
        required_anywhere.update(conditional_required)

    stack = set()     # (file, pointer) currently being walked -- recursive types
    done = set()      # (file, pointer, scope, unconditional) already indexed
    cache = {}        # path -> parsed schema, so a shared block parses once

    def deref(node, cur_dir, root):
        """Follow a $ref, returning (target_node, name, new_dir, new_root).

        Name is the referenced block's identity: the directory name for an
        external file (webAPI/ -> WebAPI), the $defs key for an internal one.
        Returns None when there is no ref or it cannot be followed.
        """
        ref = node.get("$ref")
        if not ref or cur_dir is None or ref.startswith(("http://", "https://")):
            return None
        if ref.startswith("#/"):
            try:
                target = resolve_schema.resolve_fragment(root, ref[1:])
            except (KeyError, IndexError, ValueError):
                return None
            return target, ref.rsplit("/", 1)[-1], cur_dir, root
        file_part, _, frag = ref.partition("#")
        path = (cur_dir / file_part).resolve()
        if not path.is_file():
            return None
        if path in cache:
            target_root = cache[path]
        else:
            try:
                target_root = cache[path] = resolve_schema.load_schema_file(path)
            except Exception:
                return None
        target = target_root
        if frag:
            try:
                target = resolve_schema.resolve_fragment(target_root, frag)
            except (KeyError, IndexError, ValueError):
                return None
        return target, resolve_schema._derive_def_name(path), path.parent, target_root

    def deref_chain(branch, cur_dir, root, hops=8):
        """Follow a chain of $refs to the node that actually carries content.

        A profile names its types through a two-hop chain: `#/$defs/WebAPI` ->
        `{$ref: ../../schemaorgProperties/webAPI/schema.yaml}`. Stopping at the
        first hop finds a node holding nothing but another $ref, so the block's
        own `required` list is invisible. The NAME comes from the first hop --
        that is what the profile calls the branch.
        """
        if not isinstance(branch, dict):
            return None
        got = deref(branch, cur_dir, root)
        if not got:
            return None
        name = got[1]
        for _ in range(hops):
            target, _n, d, r = got
            if not (isinstance(target, dict) and "$ref" in target):
                break
            nxt = deref(target, d, r)
            if not nxt:
                break
            got = nxt
        return got[0], name, got[2], got[3]

    def branch_identity(branch, cur_dir, root):
        """The named type a union branch refers to, or None for an inline branch."""
        got = deref_chain(branch, cur_dir, root)
        return got[1] if got else None

    def walk(node, scope, unconditional=True, cur_dir=None, root=None):
        """`unconditional` is False inside anyOf/oneOf/if/then/else/not.

        Only the node itself and its allOf chain impose requirements that always
        hold. An anyOf of required-branches is a CHOICE -- `anyOf: [{required:
        [license]}, {required: [conditionsOfAccess]}]` requires neither on its
        own, and counting both as mandatory turns every choice group into a
        phantom "the guide is wrong" finding. Properties named anywhere still
        count as declared; only their requiredness is scoped.
        """
        if isinstance(node, dict):
            if isinstance(node.get("$defs"), dict):
                type_names.update(node["$defs"])
            got = deref(node, cur_dir, root)
            if got is not None:
                target, name, new_dir, new_root = got
                type_names.add(name)
                # The fragment is part of the target's identity. `name` comes from
                # the FILE for an external ref, so without it every
                # `cdifDataStructureComponent/schema.yaml#/$defs/<X>` shared one key:
                # after MeasureComponent was indexed, VariableDescriptorComponent
                # (referenced from the same scope) counted as done and was never
                # walked, taking cdifDescriptorVariable with it -- five properties
                # reported "undeclared" and two cardinalities "never required"
                # (release-guide review V22, 2026-12-04).
                key = (str(new_dir), name, node["$ref"].partition("#")[2])
                seen_key = key + (scope, unconditional)
                # `stack` stops recursive types looping; `done` stops the
                # exponential re-walk of diamond $ref patterns -- indexing the
                # same target in the same configuration twice adds nothing.
                if key not in stack and seen_key not in done:
                    stack.add(key); done.add(seen_key)
                    # Entering a NAMED type starts a new scope, and inside that
                    # scope its own `required` is unconditional: LanguageTaggedValue
                    # requires @language whenever a value is a LanguageTaggedValue.
                    # Whether the branch is taken at all is a fact about the
                    # reference, not about the type's contract -- inheriting the
                    # reference's conditionality silently erased those contracts.
                    walk(target, name, True, new_dir, new_root)
                    stack.discard(key)
                # a node may carry $ref plus sibling keywords; fall through
            # A branch may carry `required` with no `properties` of its own --
            # cdifCore's real required list lives in allOf[1] exactly that way.
            # Keying this off `properties` made every such requirement invisible.
            if isinstance(node.get("properties"), dict) or node.get("required"):
                note(scope, node.get("properties"),
                     node.get("required") if unconditional else None,
                     () if unconditional else (node.get("required") or ()))
            for br in node.get("allOf", []) or []:
                walk(br, scope, unconditional, cur_dir, root)
            for key in ("anyOf", "oneOf"):
                branches = node.get(key, []) or []
                names = [branch_identity(b, cur_dir, root) for b in branches]
                if sum(1 for n in names if n) >= 2:
                    # A union of NAMED types: `anyOf: [{$ref: DataDownload},
                    # {$ref: WebAPI}]`. Each branch carries its own contract, so
                    # a property required inside one is "required when the value
                    # is that type" -- not an alternative to its siblings. The
                    # resolved schema erases these names, which is what made the
                    # union look like an at-least-one-of over the WebAPI block's
                    # three required properties.
                    for b, nm in zip(branches, names):
                        if not nm:
                            continue
                        got = deref_chain(b, cur_dir, root)
                        tgt = got[0] if got else {}
                        for rq in (tgt.get("required") or ()):
                            type_unions.setdefault(rq, set()).add(nm)
                reqs = [set(b.get("required") or ())
                        for b in branches if isinstance(b, dict)]
                if len(reqs) >= 2 and all(reqs):
                    common = set.intersection(*reqs)
                    union = set.union(*reqs)
                    if common and unconditional:
                        # Required by EVERY branch, so required outright however
                        # the choice resolves -- e.g. @type across a subclass union.
                        for n in common:
                            required_scopes.setdefault(n, set()).add(scope)
                        required_anywhere.update(common)
                    elif not common and all(len(r) == 1 for r in reqs):
                        # The "at least one of" idiom, and ONLY this shape: every
                        # branch requires exactly one property. A branch requiring
                        # several means "this whole set, or that whole set" --
                        # schema:distribution is `[[@type], [potentialAction,
                        # serviceType, termsOfService]]`, where the second branch
                        # needs all three together. Taking the union across
                        # branches called that "at least one of the three" and
                        # produced 12 confidently wrong findings.
                        members = frozenset(next(iter(r)) for r in reqs)
                        # A branch satisfied by @id/@type alone is an escape
                        # hatch: the group can be met without any real member, so
                        # it constrains none of them.
                        if not (members & {"@id", "@type"}) and len(members) >= 2:
                            for n in members:
                                choice_groups.setdefault(n, set()).add((scope, members))
                inline = _inline_of_ref_idiom(branches)
                if inline is not None:
                    # `anyOf: [inline class, sealed {@id} reference]` is a CONTENT
                    # alternative, not a cardinality choice: whichever form you
                    # use, the inline branch's required list is the class's real
                    # contract. Treating it as conditional made every class whose
                    # body sits behind the idiom -- GeoCoordinates, the DDI-CDI
                    # components -- look like it required nothing.
                    walk(inline, scope, unconditional, cur_dir, root)
                    continue
                for br in branches:
                    walk(br, scope, False, cur_dir, root)
            for key in ("if", "then", "else", "not"):
                if isinstance(node.get(key), dict):
                    walk(node[key], scope, False, cur_dir, root)
            if isinstance(node.get("items"), dict):
                walk(node["items"], scope, unconditional, cur_dir, root)
            # `contains` was not walked at all until 2026-09-26, and it is used in
            # 76 of the register's schema files -- every `@type` token check is one.
            # Conditional, like an anyOf branch: `contains: X` says at least one item
            # matches X, so a property X requires is required OF THAT ITEM, not of
            # every item. That still registers it in required_anywhere, which is what
            # stops "guide says Required; schema never requires it" firing falsely.
            #
            # The gap stayed hidden because a root schema's $defs are enumerated
            # directly further down, so anything reachable only through `contains`
            # was still indexed when that file WAS the root. It broke the moment a
            # module was indexed as part of its composite instead:
            # cdifDataStructure reaches $defs/StructuredDataDownload -- which is
            # where cdi:isStructuredBy is required -- only via
            # `contains: {anyOf: [{$ref: '#/$defs/StructuredDataDownload'}, ...]}`.
            if isinstance(node.get("contains"), dict):
                walk(node["contains"], scope, False, cur_dir, root)
            for name, sub in (node.get("properties") or {}).items():
                if isinstance(sub, dict):
                    walk(sub, f"{scope}/{name}", unconditional, cur_dir, root)
        elif isinstance(node, list):
            for v in node:
                walk(v, scope, unconditional, cur_dir, root)

    type_names.update(schema.get("$defs") or {})
    walk({k: v for k, v in schema.items() if k != "$defs"}, "$root",
         True, base_dir, schema)
    for cls, sub in (schema.get("$defs") or {}).items():
        walk(sub, f"$defs.{cls}", True, base_dir, schema)
    return (declared, required_scopes, property_scopes, repeatable,
            required_anywhere, choice_groups, type_unions, type_names)


# A correctly-stated choice. "Choice-at least one of a, b is required" contains
# "required" but is not a flat Required claim -- it states exactly the constraint
# an `anyOf` of required-lists imposes, and flagging it would be telling the
# author to un-say something true. Kept separate from the "if no" / "if " tests
# so the accepted phrasings are visible in one place.
CHOICE_PHRASE_RE = re.compile(r"at least one of|choice", re.I)


def states_choice(card):
    return bool(CHOICE_PHRASE_RE.search(card or ""))


def states_required(card):
    c = (card or "").lower()
    if states_choice(c):
        return False
    return "required" in c and "if no" not in c and "if " not in c


def states_optional(card):
    return (card or "").lower().strip().startswith("optional")


COMPOSITE_DIR = "_sources/profiles/cdifCompositeProfile"


def _composite_members():
    """{composite src_rel: {module src_rel}} read from each composite's own allOf.

    Derived rather than hand-listed: a composite that gains or loses a module
    would otherwise silently keep the old mapping, and the whole point of this
    map is to stop the audit judging a guide against the wrong schema.
    """
    out = {}
    root = MBB_ROOT / COMPOSITE_DIR
    if not root.is_dir():
        return out
    for d in sorted(root.iterdir()):
        src = d / "schema.yaml"
        if not src.is_file():
            continue
        try:
            sch = resolve_schema.load_schema_file(src)
        except Exception:
            continue
        mods = set()
        for branch in (sch.get("allOf") or []):
            ref = isinstance(branch, dict) and branch.get("$ref")
            if not ref:
                continue
            tgt = (src.parent / ref).resolve()
            try:
                rel = tgt.parent.relative_to(MBB_ROOT).as_posix()
            except ValueError:
                continue
            mods.add(rel)
        if mods:
            out[f"{COMPOSITE_DIR}/{d.name}"] = mods
    return out


def resolution_target(src_rel):
    """The schema a guide should be judged against: (src_rel, note).

    A release guide describes a conforming RECORD, not one module in isolation.
    profile-datastructure documents the catalog record because a reader of that
    profile needs it -- but schema:about, schema:sdDatePublished and
    schema:encodingFormat are declared by cdifCore and dataDownload, so judging
    that guide against cdifDataStructure alone reported three properties as
    undocumented-by-the-schema and schema:about as never-required. Measured
    2026-09-26: a record whose catalog record omits schema:about FAILS the
    composite and PASSES the module. The guide was right and the audit was
    asking the wrong schema.

    Resolving against the NARROWEST composite containing the module keeps the
    check honest in the other direction: cdifDataDescription is not part of
    CoreDiscovery, so a cdifDataDescription property documented in
    profile-core is still reported.

    A module in no composite -- cdifCodelist and cdifConceptScheme are
    self-contained -- is judged against itself, as before.
    """
    members = _composite_members()
    if src_rel in members:
        return src_rel, ""           # already a composite
    holding = {c: m for c, m in members.items() if src_rel in m}
    if not holding:
        return src_rel, ""
    best = min(holding, key=lambda c: (len(holding[c]), c))
    return best, f" (via {best.rsplit('/', 1)[-1]})"


# Properties whose description legitimately differs between guides, with the
# reason. The divergence check measures description-LENGTH variance, which cannot
# tell "the guides disagree" from "the property means different things in
# different places" -- and these do. `url` on a Dataset is the landing page; on an
# Identifier it is "web-resolveable string for the identifier; host name part is
# location of a resolver". Flattening those is not consistency, it is an error.
#
# Reviewed and accepted 2026-09-26. A name is listed here only because a person
# looked at the variants and judged them correct, so the list is a record of
# decisions, not a way to quieten the check: adding to it without that review
# turns the divergence check into one that cannot fail.
# Raised only by the self-test, to prove the divergence check can still fire.
DIVERGENCE_PREFIX_MIN = 60

DIVERGENCE_ACCEPTED = {
    "name": "used in different contexts; the distinct descriptions are correct",
    "schema:name": "used in different contexts; the distinct descriptions are correct",
    "identifier": "used in different contexts; the distinct descriptions are correct",
    "schema:identifier": "used in different contexts; the distinct descriptions are correct",
    "propertyID": "used in different contexts; the distinct descriptions are correct",
    "skos:definition": "used in different contexts; the distinct descriptions are correct",
    # Two genuinely different properties sharing a name: on cdif:ForeignKey it is
    # the key's target, on a value domain it is the codelist supplying the allowed
    # values. Both texts are set deliberately; the divergence is the point.
    "cdif:references": "two senses -- ForeignKey target vs enumeration-domain codelist",
}


def _common_prefix_len(texts):
    """Length of the longest opening shared by every description, whitespace- and
    markup-normalised so ``x`` and `x` count as the same word."""
    norm = [re.sub(r"\s+", " ", t.replace("`", "").replace("*", "")).strip().lower()
            for t in texts]
    if len(norm) < 2:
        return 0
    first, rest = norm[0], norm[1:]
    n = 0
    for i, ch in enumerate(first):
        if all(len(o) > i and o[i] == ch for o in rest):
            n = i + 1
        else:
            break
    return n


def audit(selected_checks, only_guide):
    findings = []
    descriptions = {}          # prop -> {guide: description}

    for repo_rel, src_rel, schema_name, _shacl in sync_release_repos.REPOS:
        repo_key = repo_rel.split("/")[0]
        if only_guide and only_guide not in repo_rel:
            continue
        gp = guide_path(repo_rel)
        if gp is None:
            findings.append(("missing-guide", repo_key, 0, "", "no *ImplementationGuide.md in this repo"))
            continue
        # The $ref graph, not the flattened artifact: the source keeps each
        # branch's identity (DataDownload / WebAPI), which the generated
        # *StructuredSchema.json inlines away.
        target_rel, via = resolution_target(src_rel)
        src = MBB_ROOT / target_rel / "schema.yaml"
        if not src.exists():
            findings.append(("missing-schema", repo_key, 0, "", f"{target_rel}/schema.yaml not found"))
            continue
        schema = resolve_schema.load_schema_file(src)
        schema_name = f"{target_rel}/schema.yaml"
        (declared, required_scopes, property_scopes, repeatable, required_anywhere,
         choice_groups, type_unions, type_names) = index_schema(schema, src.parent)

        for blk in read_guide(gp):
            name, line, f = blk["name"], blk["line"], blk["fields"]
            desc = f.get("description", "")
            if desc:
                descriptions.setdefault(name, {})[repo_key] = desc

            # An explicit prefix is a claim about the exact property IRI, so only
            # an unprefixed heading ("name", "identifier") may match on the local
            # name. Matching `schema:identifier` against any declared *:identifier
            # made the undeclared check unable to fail -- it reported zero on a
            # corpus known to contain documented-but-undeclared properties.
            if name in declared:
                hit = name
            elif ":" in name:
                hit = None
            else:
                hit = resolve_bare(name, declared)

            if hit is None and name in type_names:
                # A guide heads its class sections the same way it heads
                # properties -- `### cdifConceptOrTerm`, `### xsdDataType`.
                # Those name $defs in the register, not properties, so
                # demanding they be declared as properties reports the guide
                # for documenting a type.
                continue
            if hit is None and ":" not in name and any(
                    d.split(":")[-1] == name for d in declared):
                # Declared under several prefixes, none of them schema: -- the
                # heading is ambiguous, not missing. Reporting it as undeclared
                # would be false; judging its cardinality would be a guess.
                continue
            if "undeclared" in selected_checks and hit is None:
                findings.append(("undeclared", repo_key, line, name,
                                 f"documented but absent from {schema_name}"))
                continue
            if hit is None:
                continue

            if "cardinality" in selected_checks and "cardinality" in f:
                card = f["cardinality"]
                req_in = required_scopes.get(hit, set())
                decl_in = property_scopes.get(hit, set())
                # Only a property required NOWHERE -- not even inside one branch
                # of a subclass union -- contradicts a Required claim. Guides
                # document per class, and cdi:has_DataStructureComponent is
                # genuinely required by three of four DataStructure subclasses.
                # Only report a choice group when the class is unambiguous: the
                # property is declared in exactly one scope and belongs to exactly
                # one group there. Guides document per class, and a name like
                # schema:name is required outright on the root Dataset while also
                # being one alternative inside a nested DefinedTerm -- without a
                # guide-block -> schema-class mapping, judging the ambiguous ones
                # produces noise, not findings.
                groups = choice_groups.get(hit) or set()
                if hit in type_unions:
                    # Required by a NAMED branch of a type union: the honest
                    # statement is "required when the value is a WebAPI", not
                    # "one of these siblings". Don't judge the guide on it.
                    groups = set()
                unambiguous = (len(groups) == 1
                               and len(property_scopes.get(hit, ())) == 1
                               and next(iter(groups))[0] in property_scopes.get(hit, ()))
                if unambiguous:
                    groups = {next(iter(groups))[1]}
                    # "at least one of" -- the group is mandatory, no member is.
                    # A conditional phrasing ("Required if no X") states this
                    # correctly and states_required/states_optional both reject it.
                    others = sorted(n for g in groups for n in g if n != hit)
                    alts = ", ".join(others)
                    if states_required(card):
                        findings.append(("cardinality", repo_key, line, name,
                                         f"guide says Required flatly; schema requires at least "
                                         f"one of this and {alts} -- phrase it "
                                         f"'Required if no {others[0]}' or "
                                         f"'Choice-at least one of {hit}, {alts} is required'"))
                    elif states_optional(card):
                        findings.append(("cardinality", repo_key, line, name,
                                         f"guide says Optional; schema requires at least one of "
                                         f"this and {alts}, so omitting them all FAILS the record"))
                elif states_required(card) and hit not in required_anywhere:
                    findings.append(("cardinality", repo_key, line, name,
                                     "guide says Required; schema never requires it, "
                                     "in any class or branch"))
                elif states_optional(card) and decl_in and req_in >= decl_in:
                    findings.append(("cardinality", repo_key, line, name,
                                     "guide says Optional; schema requires it wherever declared "
                                     "-- records following the guide will FAIL"))

            if "divergence" in selected_checks and "cardinality" in f and not desc:
                findings.append(("divergence", repo_key, line, name,
                                 "has a Cardinality bullet but no Description"))

    if "divergence" in selected_checks:
        for prop, by_guide in sorted(descriptions.items()):
            if len(by_guide) < 2 or prop in DIVERGENCE_ACCEPTED:
                continue
            lens = sorted(len(v) for v in by_guide.values())
            # Guides that all OPEN with the same definition agree about the
            # property; the longer ones merely elaborate -- a document-level guide
            # continues into a profile-comparison table or the physical-realization
            # detail. Length variance alone called that a disagreement, so
            # `result`, `spatialCoverage` and `variableMeasured` stayed flagged
            # after every guide had been set to the agreed text. A shared opening
            # this long cannot happen by accident, and two genuinely different
            # descriptions will not have one.
            if _common_prefix_len(by_guide.values()) >= DIVERGENCE_PREFIX_MIN:
                continue
            if lens[-1] >= 40 and lens[-1] >= 3 * max(lens[0], 1):
                spread = ", ".join(f"{g}:{len(v)}" for g, v in
                                   sorted(by_guide.items(), key=lambda kv: -len(kv[1])))
                findings.append(("divergence", "(cross-guide)", 0, prop,
                                 f"description depth varies {lens[0]}->{lens[-1]} chars [{spread}]"))
    return findings


CHECK_BLURB = {
    "undeclared": "The guide documents a property the profile schema does not declare. "
                  "The profiles are open-world, so a record copied from the guide validates "
                  "green while the property carries no meaning. Either the guide is stale "
                  "(a rename it never received) or the schema is missing something the "
                  "guide promises -- which of the two is a spec decision, not a doc fix.",
    "cardinality": "A Required/Optional claim the schema contradicts. 'Optional; schema "
                   "requires it wherever declared' is the direction that FAILS records: an "
                   "author following the guide omits the property and validation rejects "
                   "the result. 'Required; schema never requires it' over-promises instead, "
                   "which is harmless to validation but misleads implementers.",
    "divergence": "Either the same property documented at very different length in two "
                  "guides, or a property with a Cardinality bullet and no Description at "
                  "all. Some depth difference is legitimate -- a composite guide reasonably "
                  "says more than a module guide -- so this check needs human triage more "
                  "than the other two.",
}


def write_markdown(findings, path):
    """A grouped report for reading, rather than the flat stdout list."""
    from collections import defaultdict
    import datetime
    by_check = defaultdict(list)
    for kind, guide, line, name, msg in findings:
        by_check[kind].append((guide, line, name, msg))

    out = ["# Implementation guide consistency report", "",
           f"Generated {datetime.date.today().isoformat()} by `tools/audit_ig_consistency.py`.",
           "", f"**{len(findings)} findings** across {len(by_check)} checks.", "",
           "| check | findings | ", "|---|---|"]
    for kind in sorted(by_check):
        out.append(f"| [{kind}](#{kind}) | {len(by_check[kind])} |")
    out.append("")
    out.append("This tool detects; it does not rewrite. Every finding below is a place where "
               "a guide and the schema it describes disagree, or where two guides disagree "
               "with each other.")
    out.append("")

    for kind in sorted(by_check):
        rows = by_check[kind]
        out += [f"## {kind}", "", CHECK_BLURB.get(kind, ""), "",
                f"{len(rows)} findings.", ""]
        per_guide = defaultdict(list)
        for guide, line, name, msg in rows:
            per_guide[guide].append((line, name, msg))
        for guide in sorted(per_guide):
            out += [f"### {guide}", "", "| line | property | finding |", "|---|---|---|"]
            for line, name, msg in sorted(per_guide[guide]):
                loc = str(line) if line else "--"
                out.append(f"| {loc} | `{name}` | {msg} |")
            out.append("")
    Path(path).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {path} ({len(findings)} findings)")


def write_json(findings, path):
    """Write the findings as JSON, each with a `fix` field to annotate.

    An existing file's `fix` text is CARRIED FORWARD onto the matching finding,
    so re-running the audit never discards annotation work -- which is the whole
    reason this format is useful: a reviewer writes the fix once, the fix
    survives every later run, and a fix that no longer has a finding has either
    been implemented or gone stale.

    Rows are matched on (check, guide, property), not on `line`: line numbers
    move as soon as anything above them is edited. Where one guide carries the
    same property twice, the fixes are handed back in document order.
    """
    rows = [{"check": k, "guide": g, "line": l, "property": n, "message": m, "fix": ""}
            for k, g, l, n, m in findings]

    carried = dropped = 0
    prev = Path(path)
    if prev.exists():
        try:
            old_rows = json.loads(prev.read_text(encoding="utf-8"))
        except (ValueError, OSError) as e:
            print(f"  ! could not read {path} to carry fixes forward: {e}")
            old_rows = []
        pool = {}
        for r in old_rows:
            if isinstance(r, dict) and (r.get("fix") or "").strip():
                pool.setdefault((r.get("check"), r.get("guide"), r.get("property")),
                                []).append(r["fix"])
        for row in rows:
            key = (row["check"], row["guide"], row["property"])
            if pool.get(key):
                row["fix"] = pool[key].pop(0)
                carried += 1
        dropped = sum(len(v) for v in pool.values())

    Path(path).write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"Wrote {path} ({len(rows)} findings)")
    if carried or dropped:
        print(f"  carried {carried} existing fix(es) forward; "
              f"{dropped} fix(es) had no matching finding "
              f"(implemented, or the finding changed)")


def report(findings):
    if not findings:
        print("No findings.")
        return
    by_check = {}
    for kind, guide, line, name, msg in findings:
        by_check.setdefault(kind, []).append((guide, line, name, msg))
    for kind in sorted(by_check):
        rows = by_check[kind]
        print(f"\n== {kind}  ({len(rows)})")
        for guide, line, name, msg in rows:
            loc = f"{guide}:{line}" if line else guide
            print(f"   {loc:34s} {name:38s} {msg}")
    print(f"\n{len(findings)} finding(s) across {len(by_check)} check(s).")


SELF_TEST_GUIDE = """# Fixture

The fenced block below is why block line numbers are recorded by
parse_blocks rather than recovered by re-scanning for headings: the `#`
comment in it is not a heading, and a fence-blind scan that counts it
shifts every block after this point onto the PREVIOUS heading.

```bash
# not a heading
python tools/audit_ig_consistency.py
```

## schema:Dataset

### schema:realProp

- **Cardinality:** Optional
- **Content:** string
- **Description:** A property the schema declares and does not require.

### schema:phantomProp

- **Cardinality:** Optional
- **Content:** string
- **Description:** A property no schema declares.

### schema:neverRequired

- **Cardinality:** Required
- **Content:** string
- **Description:** Guide claims required; schema never requires it.

### schema:alwaysRequired

- **Cardinality:** Optional
- **Content:** string
- **Description:** Guide claims optional; schema always requires it.

### schema:noDescription

- **Cardinality:** Optional
- **Content:** string

### name

- **Cardinality:** Required
- **Content:** string
- **Description:** Bare heading: means schema:name, which is required.
  cdif:name also exists and is never required.

### schema:sameLocalName

- **Cardinality:** Optional
- **Content:** string
- **Description:** Only cdif:sameLocalName exists; the prefix makes these different IRIs.

### schema:choiceMember

- **Cardinality:** Optional
- **Content:** string
- **Description:** Required only inside an anyOf branch, so genuinely optional.

### schema:inlineRequired

- **Cardinality:** Required
- **Content:** string
- **Description:** Required by a class sitting behind the sealed-reference idiom.

### schema:unionDiscriminator

- **Cardinality:** Required
- **Content:** string
- **Description:** Required by every branch of the union, so required outright.

### schema:choiceOther

- **Cardinality:** Required
- **Content:** string
- **Description:** Required by one branch of a union; documenting it as Required
  under that branch's class is correct and must not be reported.
"""

SELF_TEST_SCHEMA = {
    "type": "object",
    "properties": {
        "schema:realProp": {"type": "string"},
        "schema:phantomPropNOT": {"type": "string"},
        "schema:neverRequired": {"type": "string"},
        "schema:alwaysRequired": {"type": "string"},
        "schema:noDescription": {"type": "string"},
        "cdif:sameLocalName": {"type": "string"},
        "cdif:name": {"type": "string"},
        "schema:name": {"type": "string"},
        "schema:unionDiscriminator": {"type": "string"},
        "schema:choiceMember": {"type": "string"},
        "schema:choiceOther": {"type": "string"},
        "schema:multiA": {"type": "string"},
        "schema:multiB": {"type": "string"},
        "schema:escapeHatch": {"type": "string"},
    },
    "allOf": [
        {"required": ["schema:alwaysRequired", "schema:name"]},
        {"anyOf": [{"required": ["schema:choiceMember"]},
                   {"required": ["schema:choiceOther"]}]},
        # a branch requiring SEVERAL properties is not "at least one of"
        {"anyOf": [{"required": ["@type"]},
                   {"required": ["schema:multiA", "schema:multiB"]}]},
        # a branch satisfied by @id alone constrains nothing
        {"anyOf": [{"required": ["@id"]},
                   {"required": ["schema:escapeHatch"]}]},
        # every branch requires the discriminator -> unconditional
        {"anyOf": [{"required": ["schema:unionDiscriminator", "schema:realProp"]},
                   {"required": ["schema:unionDiscriminator", "schema:noDescription"]}]},
    ],
    "$defs": {
        "Thing": {
            "anyOf": [
                {"type": "object",
                 "properties": {"schema:inlineRequired": {"type": "string"}},
                 "required": ["schema:inlineRequired"]},
                {"type": "object", "additionalProperties": False,
                 "properties": {"@id": {"type": "string"}}, "required": ["@id"]},
            ]
        }
    },
}


def _divergence_self_test():
    """Prove the divergence check still fires, and that the accepted list is live.

    This check now reports nothing on the register, which is the same output a
    check that has stopped working produces. So: suppress the two things that
    silence it legitimately, and the known cases must come back.
    """
    global DIVERGENCE_PREFIX_MIN, DIVERGENCE_ACCEPTED
    ok = True
    cases = [
        (["Web location of a page describing the resource.",
          "Web location of a page describing the resource, and then some more."], 46),
        (["one thing entirely", "a completely different thing"], 0),
        # backticks stripped and runs of whitespace collapsed, so these are equal
        (["`schema:name` is the label", "schema:name   is the label"], 24),
    ]
    for texts, want in cases:
        got = _common_prefix_len(texts)
        passed = got == want
        print(f"  {'ok  ' if passed else 'FAIL'}  {'common prefix':28s} {got} (want {want})")
        ok = ok and passed

    keep_min, keep_acc = DIVERGENCE_PREFIX_MIN, DIVERGENCE_ACCEPTED
    try:
        DIVERGENCE_PREFIX_MIN = 10 ** 9      # no prefix can reach this
        DIVERGENCE_ACCEPTED = {}
        fired = [f for f in audit({"divergence"}, None) if f[1] == "(cross-guide)"]
    finally:
        DIVERGENCE_PREFIX_MIN, DIVERGENCE_ACCEPTED = keep_min, keep_acc
    passed = len(fired) > 0
    print(f"  {'ok  ' if passed else 'FAIL'}  {'divergence check still fires':28s} "
          f"{len(fired)} finding(s) with both tolerances disabled")
    ok = ok and passed

    # A name left in the accepted list after its property stopped being documented
    # in two guides is silently suppressing nothing -- and hides that the list has
    # drifted from the guides.
    descs = {}
    for repo_rel, _src, _n, _s in sync_release_repos.REPOS:
        gp = guide_path(repo_rel)
        if gp is None:
            continue
        for blk in read_guide(gp):
            if blk["fields"].get("description"):
                descs.setdefault(blk["name"], set()).add(repo_rel)
    stale = sorted(n for n in DIVERGENCE_ACCEPTED if len(descs.get(n, ())) < 2)
    passed = not stale
    print(f"  {'ok  ' if passed else 'FAIL'}  {'accepted list has no stale name':28s} "
          f"{('stale: ' + ', '.join(stale)) if stale else 'all live'}")
    return ok and passed


def _composite_self_test():
    """Prove composite resolution, and that `contains` is followed.

    Both need real files: the thing under test is that a MODULE indexed as part
    of its composite still yields everything it yields as a root. A root schema's
    $defs are enumerated directly, which masked the `contains` gap entirely --
    anything reachable only through `contains` was still found when the file was
    the root, and vanished the moment it was a $ref target.
    """
    import tempfile, textwrap
    ok = True
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "modA").mkdir()
        # propRequiredViaContains is required ONLY inside a $defs entry that is
        # reachable ONLY through `contains`. As a root this is found by the $defs
        # enumeration; as a $ref target it is found only if `contains` is walked.
        (root / "modA" / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'ex:fromA': {type: string}
              'ex:parts':
                type: array
                contains:
                  anyOf:
                  - '$ref': '#/$defs/StructuredPart'
            $defs:
              StructuredPart:
                type: object
                properties:
                  'ex:propRequiredViaContains': {type: string}
                required:
                - 'ex:propRequiredViaContains'
            """), encoding="utf-8")
        (root / "modB").mkdir()
        (root / "modB" / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'ex:fromB': {type: string}
            required:
            - 'ex:fromB'
            """), encoding="utf-8")
        (root / "composite").mkdir()
        (root / "composite" / "schema.yaml").write_text(textwrap.dedent("""            type: object
            allOf:
            - '$ref': '../modA/schema.yaml'
            - '$ref': '../modB/schema.yaml'
            """), encoding="utf-8")

        def idx(rel):
            src = root / rel / "schema.yaml"
            return index_schema(resolve_schema.load_schema_file(src), src.parent)

        a_decl, _, _, _, a_req, _, _, _ = idx("modA")
        c_decl, _, _, _, c_req, _, _, _ = idx("composite")

        checks = [
            # the point of resolving against the composite: a guide may document a
            # property its own module does not declare but a sibling module does
            ("sibling module's property is declared in the composite",
             "ex:fromB" in c_decl and "ex:fromB" not in a_decl),
            ("sibling module's requirement counts in the composite",
             "ex:fromB" in c_req),
            # the `contains` fix: identical answer as root and as $ref target
            ("contains-only requirement found when the module IS the root",
             "ex:propRequiredViaContains" in a_req),
            ("contains-only requirement found when the module is a $ref target",
             "ex:propRequiredViaContains" in c_req),
            ("the module's own property survives composition",
             "ex:fromA" in c_decl),
        ]
        for label, passed in checks:
            print(f"  {'ok  ' if passed else 'FAIL'}  {label}")
            ok = ok and passed

    # the module -> composite map is derived from the composites' own allOf, so a
    # composite that gains or loses a module cannot leave a stale mapping behind.
    # Check it still resolves the real register the way the guides need.
    expected = {
        "_sources/profiles/cdifProfile/cdifDataStructure":
            "_sources/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure",
        "_sources/profiles/cdifProfile/cdifCodelist":
            "_sources/profiles/cdifProfile/cdifCodelist",      # self-contained
    }
    for mod, want in expected.items():
        got, _ = resolution_target(mod)
        passed = got == want
        print(f"  {'ok  ' if passed else 'FAIL'}  resolution target "
              f"{mod.rsplit('/', 1)[-1]} -> {got.rsplit('/', 1)[-1]}")
        ok = ok and passed
    return ok


def _graph_self_test():
    """Prove the $ref graph keeps branch identity across a chained ref.

    The in-memory fixture cannot exercise this: it needs real files, because the
    thing being tested is that `#/$defs/WebAPI` -> `{$ref: ../webAPI/schema.yaml}`
    is followed to the block that owns the `required` list.
    """
    import tempfile, textwrap
    ok = True
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "webAPI").mkdir()
        (root / "webAPI" / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'schema:serviceType': {type: string}
              'schema:termsOfService': {type: string}
            required:
            - 'schema:serviceType'
            - 'schema:termsOfService'
            """), encoding="utf-8")
        (root / "dataDownload").mkdir()
        (root / "dataDownload" / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'schema:contentUrl': {type: string}
            required: ['@type']
            """), encoding="utf-8")
        prof = root / "profile"
        prof.mkdir()
        (prof / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'schema:distribution':
                type: array
                items:
                  anyOf:
                  - $ref: '#/$defs/DataDownload'
                  - $ref: '#/$defs/WebAPI'
            $defs:
              DataDownload:
                $ref: ../dataDownload/schema.yaml
              WebAPI:
                $ref: ../webAPI/schema.yaml
            """), encoding="utf-8")
        sch = resolve_schema.load_schema_file(prof / "schema.yaml")
        decl, req_sc, prop_sc, _rep, req_any, groups, unions, _tn = index_schema(sch, prof)

        # Two $defs of ONE external file, referenced from the same scope. The
        # walker's visited key once ignored the fragment, so the second was
        # taken for the first and never walked (V22: cdifDataStructureComponent's
        # VariableDescriptorComponent after MeasureComponent).
        (root / "components").mkdir()
        (root / "components" / "schema.yaml").write_text(textwrap.dedent("""            $defs:
              First:
                type: object
                properties:
                  'ex:inFirst': {type: string}
              Second:
                type: object
                properties:
                  'ex:inSecond': {type: string}
                required: ['ex:inSecond']
            """), encoding="utf-8")
        frag = root / "fragProfile"
        frag.mkdir()
        (frag / "schema.yaml").write_text(textwrap.dedent("""            type: object
            properties:
              'ex:part':
                anyOf:
                - $ref: '../components/schema.yaml#/$defs/First'
                - $ref: '../components/schema.yaml#/$defs/Second'
            """), encoding="utf-8")
        fsch = resolve_schema.load_schema_file(frag / "schema.yaml")
        fdecl, _rs, _ps, _r, freq_any, *_ = index_schema(fsch, frag)

        checks = [
            ("every $defs fragment of one file is walked",
             "ex:inFirst" in fdecl and "ex:inSecond" in fdecl),
            ("a fragment's own required list is seen",
             "ex:inSecond" in freq_any),
            ("branch identity survives the chained ref",
             unions.get("schema:serviceType") == {"WebAPI"}),
            ("the other branch is named too",
             "DataDownload" in {n for v in unions.values() for n in v}),
            ("a type union is NOT an at-least-one-of group",
             not groups.get("schema:serviceType")),
            ("properties behind the ref are reached",
             "schema:contentUrl" in decl and "schema:termsOfService" in decl),
        ]
        for label, passed in checks:
            print(f"  {'ok  ' if passed else 'FAIL'}  {label}")
            ok = ok and passed
    return ok


def self_test():
    """Prove each check rejects a case it should. A check that has stopped
    matching reports zero findings, which is indistinguishable from a clean
    run -- so the tool must demonstrate it still fires."""
    import tempfile
    ok = True
    with tempfile.TemporaryDirectory() as td:
        gp = Path(td) / "XImplementationGuide.md"
        gp.write_text(SELF_TEST_GUIDE, encoding="utf-8")
        (declared, required_scopes, property_scopes, _rep, required_anywhere,
         choice_groups, type_unions, type_names) = index_schema(SELF_TEST_SCHEMA)
        blocks = {b["name"]: b for b in read_guide(gp)}

        expectations = [
            ("schema:phantomProp", "undeclared",
             lambda n: n not in declared and not any(
                 d.split(":")[-1] == n.split(":")[-1] for d in declared)),
            ("schema:neverRequired", "cardinality-required",
             lambda n: states_required(blocks[n]["fields"]["cardinality"])
                       and n not in required_anywhere),
            ("schema:alwaysRequired", "cardinality-optional",
             lambda n: states_optional(blocks[n]["fields"]["cardinality"])
                       and required_scopes.get(n, set()) >= property_scopes.get(n, set())),
            ("schema:noDescription", "missing-description",
             lambda n: "cardinality" in blocks[n]["fields"]
                       and not blocks[n]["fields"].get("description")),
            ("schema:realProp", "clean (must NOT fire)",
             lambda n: not (states_required(blocks[n]["fields"]["cardinality"])
                            and n not in required_anywhere)
                       and bool(blocks[n]["fields"].get("description"))),
            # A prefixed name must not match a different prefix's local name,
            # or the undeclared check silently stops being able to fail.
            ("schema:sameLocalName", "undeclared despite local-name twin",
             lambda n: n not in declared),
            # Required inside an anyOf branch is a choice, not a mandate.
            ("schema:choiceMember", "anyOf choice is NOT mandatory",
             lambda n: not (required_scopes.get(n, set())
                            >= property_scopes.get(n, set()))),
            # ...but the sealed-reference idiom is a content alternative, so the
            # inline branch's requirements are real. "Required" here is correct
            # and must not be reported.
            ("schema:inlineRequired", "ref-idiom inline requirement is real",
             lambda n: bool(required_scopes.get(n))),
            # Required in one branch of a subclass union: a guide documenting it
            # as Required under that subclass is correct, so nothing may fire.
            ("schema:choiceOther", "branch requirement counts as required-somewhere",
             lambda n: n in required_anywhere),
            # `anyOf: [{required:[a]}, {required:[b]}]` is "at least one of": the
            # GROUP is mandatory even though neither member is. Documenting a
            # member as plain "Optional" is wrong -- omit them all and the record
            # fails -- and the tool was silent on every phrasing until 2026-09-24.
            ("schema:choiceMember", "'at least one of' group is detected",
             lambda n: {m for _scope, m in choice_groups.get(n, set())}
                       == {frozenset({"schema:choiceMember", "schema:choiceOther"})}),
            # The correct phrasing states the disjunction and must stay silent.
            ("schema:choiceMember", "conditional phrasing accepted",
             lambda n: not states_required("Required if no schema:choiceOther")
                       and not states_optional("Required if no schema:choiceOther")),
            # A name required by EVERY branch is required however the choice
            # resolves -- @type across a subclass union.
            ("schema:unionDiscriminator", "required in all branches => unconditional",
             lambda n: bool(required_scopes.get(n))),
            # A bare heading means the schema.org property. Resolving "name"
            # to cdif:name (alphabetically first) reported schema:name --
            # required in two scopes -- as never required.
            # union-across-branches wrongly read "@type OR (a AND b)" as
            # "at least one of @type, a, b" -- 12 confident false findings.
            ("schema:choiceMember", "multi-property branch is NOT a choice group",
             lambda n: not any("schema:multiA" in m
                               for _s, m in choice_groups.get("schema:multiA", set()))),
            ("schema:choiceMember", "@id escape hatch is NOT a choice group",
             lambda n: not choice_groups.get("schema:escapeHatch")),
            ("name", "bare heading resolves to schema:, not the first prefix",
             lambda n: resolve_bare(n, declared) == "schema:name"
                       and not (states_required(blocks[n]["fields"]["cardinality"])
                                and resolve_bare(n, declared) not in required_anywhere)),
        ]
        # Every reported line must land on the heading that names the property.
        # parse_blocks ignores headings inside code fences; a caller recovering
        # line numbers by re-scanning HEADING_RE does not, so a single `#`
        # comment in a fence shifts every later block onto the PREVIOUS heading
        # -- a wrong line that still looks like a heading, so the output gives
        # no sign of it. 23 blocks in CDIFDiscoveryImplementationGuide.md were
        # misreported this way, which misplaced three rounds of guide edits.
        guide_lines = SELF_TEST_GUIDE.splitlines()
        naive = sum(1 for l in guide_lines if clean_ig.HEADING_RE.match(l))
        real = sum(1 for b in clean_ig.parse_blocks(SELF_TEST_GUIDE)
                   if b["level"] != 0)
        if naive <= real:
            print("  FAIL  fixture has no fenced `#`, so the line-mapping case "
                  "asserts nothing")
            ok = False
        parsed = read_guide(gp)
        misplaced = []
        for b in parsed:
            m = (clean_ig.HEADING_RE.match(guide_lines[b["line"] - 1])
                 if 0 < b["line"] <= len(guide_lines) else None)
            if not m or prop_name(m.group(2)) != b["name"]:
                misplaced.append((b["name"], b["line"]))
        print(f"  {'ok  ' if not misplaced else 'FAIL'}  "
              f"{'line lands on its own heading':28s} {len(parsed)} blocks")
        for nm, ln in misplaced:
            print(f"        {nm} reported at line {ln}")
        ok = ok and not misplaced

        # The four cardinality phrasings the guides use, and what each must mean.
        # "Choice-at least one of a, b is required" contains "required" and tripped
        # states_required before states_choice existed -- so correcting a guide to
        # state the constraint properly swapped one finding for another instead of
        # clearing it. A regression here is invisible in the finding count.
        for text, want_req, want_opt in [
            ("Required", True, False),
            ("Optional", False, True),
            ("Optional, Repeatable", False, True),
            ("Required if no schema:choiceOther", False, False),
            ("Required if `@type` is `cdif:TextMapping`", False, False),
            ("Choice-at least one of schema:choiceMember, schema:choiceOther is required",
             False, False),
        ]:
            got = (states_required(text), states_optional(text))
            good = got == (want_req, want_opt)
            print(f"  {'ok  ' if good else 'FAIL'}  {'cardinality phrasing':28s} "
                  f"{text[:46]!r} -> {got}")
            ok = ok and good

        for name, label, pred in expectations:
            if name not in blocks:
                print(f"  FAIL  {label}: fixture block {name} not parsed"); ok = False; continue
            fired = pred(name)
            print(f"  {'ok  ' if fired else 'FAIL'}  {label:28s} {name}")
            ok = ok and fired
    ok = _graph_self_test() and ok
    ok = _composite_self_test() and ok
    ok = _divergence_self_test() and ok
    print("\nself-test PASSED" if ok else "\nself-test FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-c", "--check", action="append", choices=CHECKS,
                    help="run only this check (repeatable); default is all")
    ap.add_argument("-g", "--guide", help="limit to one release repo, e.g. profile-core")
    ap.add_argument("--strict", action="store_true", help="exit 1 if anything is found")
    ap.add_argument("--self-test", action="store_true",
                    help="prove each check still fires on a case it must reject")
    ap.add_argument("-o", "--out", help="write a grouped report to this path "
                                        "(.md for markdown, .json for JSON)")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    findings = audit(set(args.check or CHECKS), args.guide)
    if args.out:
        if args.out.endswith(".json"):
            write_json(findings, args.out)
        else:
            write_markdown(findings, args.out)
    else:
        report(findings)
    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
