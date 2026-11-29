#!/usr/bin/env python3
"""Sync mBB-generated artifacts into the release repos' working clones.

Writes into whichever branch each clone has checked out -- since the 2026-09-10
release that is `updates`, not `main` (main is the current release and is
protected; changes reach it by pull request). Check the checked-out branch before
running with --apply, or a sync lands somewhere unintended.

For each (release_repo, mbb_source) pair:
  - Copy mbb_source/resolvedSchema.json -> release_repo/<StructuredSchema>,
    adding a root "$id" for repos listed in SCHEMA_IDS
  - Run validate_shacl --emit-shapes mbb_source -> release_repo/<Rules.shacl>
  - For each mbb_source/example*.json, copy -> release_repo/examples/<name>

Does NOT touch: implementation guides, frame.jsonld, FrameAndValidate.py,
README, LICENSE, AGENTS.md, or release-only examples.

Usage:
    python tools/sync_release_repos.py                # dry-run (default)
    python tools/sync_release_repos.py --apply        # actually copy
    python tools/sync_release_repos.py --apply --repo profile-core   # one repo
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

MBB_ROOT = Path(__file__).resolve().parent.parent
CDIF_ROOT = MBB_ROOT.parent

# (release_repo_name, mbb_source_relpath, structured_schema_filename, shacl_filename)
REPOS = [
    ("doc-corediscovery", "_sources/profiles/cdifCompositeProfile/CoreDiscovery",
     "CDIFDiscoveryDocStructuredSchema.json", "discoveryDocRules.shacl"),
    ("doc-discoverydatadescription", "_sources/profiles/cdifCompositeProfile/DiscoveryDataDescription",
     "CDIFDataDescriptionProfileStructuredSchema.json", "dataDescriptionRules.shacl"),
    ("doc-discoverydatadescriptionstructure", "_sources/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure",
     "CDIFDiscoveryDataDescriptionStructureProfileStructuredSchema.json",
     "discoveryDataDescriptionStructureRules.shacl"),
    ("profile-codelist", "_sources/profiles/cdifProfile/cdifCodelist",
     "CDIFCodelistProfileStructuredSchema.json", "rules.shacl"),
    ("profile-conceptscheme", "_sources/profiles/cdifProfile/cdifConceptScheme",
     "cdifConceptSchemeStructuredSchema.json", "conceptSchemeRules.shacl"),
    ("profile-core", "_sources/profiles/cdifProfile/cdifCore",
     "cdifCoreStructuredSchema.json", "coreRules.shacl"),
    ("profile-datadescription", "_sources/profiles/cdifProfile/cdifDataDescription",
     "cdifDataDescriptionStructuredSchema.json", "dataDescriptionRules.shacl"),
    ("profile-discovery", "_sources/profiles/cdifProfile/cdifDiscovery",
     "cdifDiscoveryStructuredSchema.json", "discoveryRules.shacl"),
    # Newly-populated repos (had no schema/SHACL/examples before 2026-05-30):
    ("profile-datastructure", "_sources/profiles/cdifProfile/cdifDataStructure",
     "cdifDataStructureStructuredSchema.json", "dataStructureRules.shacl"),
    ("profile-manifest", "_sources/profiles/cdifProfile/cdifManifest",
     "cdifManifestStructuredSchema.json", "manifestRules.shacl"),
    ("profile-provenance", "_sources/profiles/cdifProfile/cdifProvenance",
     "cdifProvenanceStructuredSchema.json", "provenanceRules.shacl"),
    # Draft, published as profile-access-draft; the local clone is profile-access.
    ("profile-access", "_sources/profiles/cdifProfile/cdifAccess",
     "cdifAccessStructuredSchema.json", "accessRules.shacl"),
    # Domain composite: cdifCore plus the NIAID Data Discovery Portal blocks.
    # Published 2026-11-09 for https://w3id.org/cdif/niaid/1.0.
    ("profile-niaid", "_sources/profiles/cdifCompositeProfile/cdifNIAID",
     "cdifNIAIDStructuredSchema.json", "niaidRules.shacl"),
    # Publishable artifacts live under release/, not at the repo root. The first
    # field is joined onto CDIF_ROOT, so naming the subdirectory here is all the
    # path handling needed. Until 2026-09-08 this repo was simply absent, so
    # nothing synced it and no --check covered it -- the same orphan the
    # FrameAndValidate sync had.
    ("XAS-CDIF/release", "_sources/profiles/cdifCompositeProfile/xasDocument",
     "cdifXASDocumentResolvedSchema.json", "xasDocumentRules.shacl"),
]

# Release repos that publish an mBB example under a different filename.
# XAS-CDIF names its examples .jsonld for readers (its archive README records the
# convention: "renamed to match user-facing name") and
# CDIFXASDocumentImplementationGuide.md cites example_dds_framed.jsonld as the
# profile-canonical reference, so the name is load-bearing and cannot be normalised
# away. exampleCDIFxas.json keeps its .json name there, so this is per-file rather
# than a blanket extension rule.
EXAMPLE_RENAMES = {
    "XAS-CDIF/release": {"example_dds_framed.json": "example_dds_framed.jsonld"},
}

# The JSON Schema $id stamped on each published StructuredSchema (Wackerow's schema
# review J2). An entry belongs here only when that w3id URL redirects to THIS repo's
# published file, so the $id is both the schema's identifier and where it can be
# fetched; the version in it is the profile version records claim in their catalog
# record conformsTo. Checked 2026-11-29: each /2.0/schema rule 303s to the repo's
# `updates` copy, niaid/1.0/schema to the profile-niaid Pages copy. Left out on
# purpose: the doc-* composites (no conformance URI of their own), profile-provenance
# and profile-access (no /2.0/schema rule yet: 404), and XAS-CDIF (xasCore/1.2/schema
# resolves to the xasCore source in mBB, a different file). When a profile version
# changes, change its entry here and its w3id rule together.
# mBB's resolvedSchema.json carries no $id: the $id is added only to the published copy.
# Safe because no resolved schema has a $ref outside its own document, so the base URI
# an $id sets changes how nothing resolves.
SCHEMA_IDS = {
    "profile-core": "https://w3id.org/cdif/core/2.0/schema",
    "profile-discovery": "https://w3id.org/cdif/discovery/2.0/schema",
    "profile-manifest": "https://w3id.org/cdif/manifest/2.0/schema",
    "profile-datadescription": "https://w3id.org/cdif/data_description/2.0/schema",
    "profile-datastructure": "https://w3id.org/cdif/data_structure/2.0/schema",
    "profile-codelist": "https://w3id.org/cdif/codelist/2.0/schema",
    "profile-conceptscheme": "https://w3id.org/cdif/conceptscheme/2.0/schema",
    "profile-niaid": "https://w3id.org/cdif/niaid/1.0/schema",
}


def published_schema_text(mbb_schema: Path, repo: str) -> str:
    """The StructuredSchema text a release repo should hold: mBB's resolvedSchema.json,
    with `"$id"` inserted after `"$schema"` when the repo has an entry in SCHEMA_IDS.

    The line is inserted into the text rather than by re-serializing the JSON, so the
    published copy keeps the resolver's exact formatting and differs from mBB's by one
    line, which keeps a sync diff readable.
    """
    text = mbb_schema.read_bytes().decode("utf-8").replace("\r\n", "\n")
    sid = SCHEMA_IDS.get(repo)
    if not sid:
        return text
    lines = text.split("\n")
    if not lines[1].lstrip().startswith('"$schema"'):
        raise ValueError(f"{mbb_schema}: expected \"$schema\" on line 2 to place $id after it")
    if '"$id"' in lines[2]:
        raise ValueError(f"{mbb_schema}: already has a root $id")
    indent = lines[1][: len(lines[1]) - len(lines[1].lstrip())]
    lines.insert(2, f'{indent}"$id": "{sid}",')
    out = "\n".join(lines)
    json.loads(out)  # still valid JSON
    return out


def text_differs(text: str, dst: Path) -> bool:
    """True if dst's content differs from `text`, ignoring line endings (see file_differs)."""
    if not dst.exists():
        return True
    try:
        return dst.read_bytes().decode("utf-8").replace("\r\n", "\n") != text
    except UnicodeDecodeError:
        return True


def file_differs(src: Path, dst: Path) -> bool:
    """True if the two files differ in content, ignoring line endings.

    A raw byte comparison reported six repos as drifted on 2026-09-10 when
    nothing had changed: git's autocrlf rewrote the release clones' line endings
    on a branch switch, so mBB's LF-only copy and the release repo's CRLF copy
    were byte-different and semantically identical -- same 354 lines, same JSON.
    Acting on that would have rewritten every file in six repos to "fix" nothing.

    Text is compared with CRLF normalized to LF. Anything that will not decode as
    UTF-8 is compared byte-for-byte, so a genuinely binary artifact is never
    silently treated as unchanged.
    """
    if not dst.exists():
        return True
    a, b = src.read_bytes(), dst.read_bytes()
    if a == b:
        return False
    try:
        norm = lambda x: x.decode("utf-8").replace("\r\n", "\n")
        return norm(a) != norm(b)
    except UnicodeDecodeError:
        return True


def sync_repo(repo: str, src_rel: str, schema_name: str, shacl_name: str, apply: bool) -> dict:
    src = MBB_ROOT / src_rel
    release = CDIF_ROOT / repo
    examples_dir = release / "examples"

    result = {"repo": repo, "schema": "—", "shacl": "—", "examples": []}

    # A release repo that is not checked out is not "no drift". Report it and
    # carry on: one absent repo used to raise FileNotFoundError from the
    # examples mkdir below and abort the whole comparison, so the eleven repos
    # that WERE present went unreported -- a missing checkout looked like a
    # crash rather than the coverage gap it is.
    if not release.is_dir():
        result["schema"] = result["shacl"] = "MISSING: repo not checked out"
        return result

    # 1. Schema
    mbb_schema = src / "resolvedSchema.json"
    rel_schema = release / schema_name
    if not mbb_schema.exists():
        result["schema"] = f"SKIP: {mbb_schema} not found"
    elif text_differs(published := published_schema_text(mbb_schema, repo), rel_schema):
        if apply:
            rel_schema.write_bytes(published.encode("utf-8"))
        result["schema"] = "WOULD COPY" if not apply else "copied"
    else:
        result["schema"] = "identical"

    # 2. SHACL via validate_shacl --emit-shapes
    tmp_shacl = release / (shacl_name + ".tmp")
    rel_shacl = release / shacl_name
    cmd = [sys.executable, str(MBB_ROOT / "tools" / "validate_shacl.py"),
           str(src), "--emit-shapes", str(tmp_shacl)]
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=MBB_ROOT)
    if proc.returncode != 0 or not tmp_shacl.exists():
        result["shacl"] = f"FAIL: {proc.stderr.strip()[:120]}"
    else:
        if file_differs(tmp_shacl, rel_shacl):
            if apply:
                shutil.move(str(tmp_shacl), str(rel_shacl))
                result["shacl"] = "emitted+copied"
            else:
                result["shacl"] = "WOULD COPY"
                tmp_shacl.unlink()
        else:
            result["shacl"] = "identical"
            tmp_shacl.unlink()

    # 3. Examples (mBB example*.json -> release/examples/)
    # Only create it when actually syncing: a dry run must not write.
    if apply:
        examples_dir.mkdir(parents=True, exist_ok=True)
    elif not examples_dir.is_dir():
        result["examples"] = []
    renames = EXAMPLE_RENAMES.get(repo, {})
    for ex in sorted(src.glob("example*.json")):
        target = examples_dir / renames.get(ex.name, ex.name)
        if file_differs(ex, target):
            action = "new" if not target.exists() else "overwrite"
            if apply:
                shutil.copy2(ex, target)
            shown = ex.name if target.name == ex.name else f"{ex.name} -> {target.name}"
            result["examples"].append(f"{shown} ({action}{' WOULD' if not apply else ''})")

    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="Actually copy files (default: dry-run)")
    ap.add_argument("--repo", help="Only process this one release repo")
    ap.add_argument("--check", action="store_true",
                    help="Dry-run, and exit 1 if any release repo has drifted. "
                         "For CI: nothing runs this sync automatically, so drift "
                         "is invisible until someone thinks to compare.")
    args = ap.parse_args()
    if args.check and args.apply:
        ap.error("--check and --apply are mutually exclusive")

    repos = REPOS if not args.repo else [r for r in REPOS if r[0] == args.repo]
    if args.repo and not repos:
        print(f"Unknown repo: {args.repo}", file=sys.stderr)
        sys.exit(1)

    print(f"Mode: {'APPLY' if args.apply else 'CHECK' if args.check else 'DRY-RUN'}")
    print()
    drifted = []
    missing = []
    for repo, src_rel, schema, shacl in repos:
        r = sync_repo(repo, src_rel, schema, shacl, args.apply)
        if str(r["schema"]).startswith("MISSING"):
            missing.append(r)
        elif r["schema"] != "identical" or r["shacl"] != "identical" or r["examples"]:
            drifted.append(r)
        print(f"=== {r['repo']} ===")
        print(f"  schema:   {r['schema']}")
        print(f"  shacl:    {r['shacl']}")
        if r["examples"]:
            print(f"  examples: {len(r['examples'])}")
            for ex in r["examples"]:
                print(f"    - {ex}")
        else:
            print(f"  examples: all identical or none in mBB source")
        print()

    if args.check:
        if missing:
            print(f"::error::{len(missing)} release repo(s) were not checked out, "
                  f"so nothing was compared for them.")
            for r in missing:
                print(f"    {r['repo']}")
            print("Add a checkout step for each in "
                  ".github/workflows/check-release-drift.yml.")
            print()
        if not drifted and not missing:
            print(f"All {len(repos)} release repos match metadataBuildingBlocks.")
            return
        if not drifted:
            sys.exit(1)
        print(f"::error::{len(drifted)} release repo(s) have drifted from "
              f"metadataBuildingBlocks.")
        for r in drifted:
            bits = []
            if r["schema"] != "identical":  bits.append("schema")
            if r["shacl"] != "identical":   bits.append("shacl")
            if r["examples"]:               bits.append(f"{len(r['examples'])} example(s)")
            print(f"    {r['repo']}: {', '.join(bits)}")
        print()
        print("To fix, from the metadataBuildingBlocks repo root:")
        print("    python tools/sync_release_repos.py --apply")
        print("then review, commit and push each release repo. Re-validate the")
        print("examples afterwards -- the schema and SHACL both move.")
        sys.exit(1)


if __name__ == "__main__":
    main()
