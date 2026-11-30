#!/usr/bin/env python3
"""Check the schemas' JSON-LD prefix pins against the normative CDIF context.

context/cdif-context-2.0.jsonld is the single statement of which IRI each shared
prefix stands for. The schemas enforce it with ``const`` pins on ``@context``,
written into each module's schema.yaml, because the resolver merges a module's
``@context`` into a composite only while it is a plain object of properties (a
``$ref`` there would be replaced, not merged, and the other modules' pins lost).
So the pins are repeated, and this tool keeps the repeats honest.

Checks:
  1. pin-value   every ``@context`` pin, in every schema.yaml under _sources, on a
                 prefix the table lists, equals the table's IRI.
  2. module-table every profile module (profiles/cdifProfile/*) pins every prefix in
                 the table, all optional; which ones a record must declare stays each
                 module's own `required`. A composite merges its modules' pins, so it
                 gets the whole table, and so does a module validated on its own.
  3. coverage    every profile's resolvedSchema.json pins, at its root ``@context``,
                 every prefix it uses in a property name or a const/enum value. A
                 prefix that is used and never pinned can be bound to anything, and
                 a wrong binding is invisible to SHACL, which sees only expanded IRIs.

Usage:
    python tools/check_context_pins.py              # report; exit 1 on any finding
    python tools/check_context_pins.py --self-test  # prove each check still fires
"""
import argparse
import fnmatch
import glob
import json
import os
import re
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTEXT_FILE = os.path.join(REPO, "context", "cdif-context-2.0.jsonld")
MODULE_GLOB = "_sources/profiles/cdifProfile/*/schema.yaml"
PROFILE_GLOB = os.path.join(REPO, "_sources", "profiles", "*", "*", "resolvedSchema.json")

# A compact IRI as a property name or a value: prefix, colon, a local part that does
# not start with "/" (which would make it a URL such as http://...).
CURIE = re.compile(r"^([A-Za-z][\w-]*):(?!/)[A-Za-z_][\w./#-]*$")
NOT_PREFIXES = {"http", "https", "urn", "mailto", "doi", "file"}


def load_table():
    with open(CONTEXT_FILE, encoding="utf-8") as f:
        ctx = json.load(f)["@context"]
    return {k: v for k, v in ctx.items() if isinstance(v, str)}


def context_nodes(node, out):
    """Every schema object found as the value of a '@context' property."""
    if isinstance(node, dict):
        props = node.get("properties")
        if isinstance(props, dict) and isinstance(props.get("@context"), dict):
            out.append(props["@context"])
        for v in node.values():
            context_nodes(v, out)
    elif isinstance(node, list):
        for v in node:
            context_nodes(v, out)
    return out


def pins_of(ctx_schema):
    """{prefix: const} declared by one @context schema object."""
    pins = {}
    for k, v in (ctx_schema.get("properties") or {}).items():
        if isinstance(v, dict) and isinstance(v.get("const"), str):
            pins[k] = v["const"]
    return pins


def used_prefixes(node, out):
    """Prefixes used in property names and in const/enum string values."""
    if isinstance(node, dict):
        props = node.get("properties")
        if isinstance(props, dict):
            for k in props:
                m = CURIE.match(k)
                if m:
                    out.add(m.group(1))
        for kw in ("const", "enum"):
            vals = node.get(kw)
            for v in (vals if isinstance(vals, list) else [vals]):
                if isinstance(v, str):
                    m = CURIE.match(v)
                    if m:
                        out.add(m.group(1))
        for v in node.values():
            used_prefixes(v, out)
    elif isinstance(node, list):
        for v in node:
            used_prefixes(v, out)
    out -= NOT_PREFIXES
    return out


def check_pin_values(table, sources):
    """Check 1. sources: {relpath: parsed schema}."""
    findings = []
    for rel, schema in sorted(sources.items()):
        for ctx in context_nodes(schema, []):
            for p, iri in pins_of(ctx).items():
                if p in table and iri != table[p]:
                    findings.append(f"pin-value  {rel}: {p} pinned to {iri}, table says {table[p]}")
    return findings


def check_module_table(table, modules):
    """Check 2. modules: {relpath: parsed schema.yaml} of the profile modules."""
    findings = []
    for rel, schema in sorted(modules.items()):
        ctx = (schema.get("properties") or {}).get("@context") or {}
        for p in sorted(set(table) - set(pins_of(ctx))):
            findings.append(f"module-table {rel}: does not pin {p}")
    return findings


def check_coverage(profiles):
    """Check 3. profiles: {name: parsed resolvedSchema}."""
    findings = []
    for name, schema in sorted(profiles.items()):
        root_ctx = (schema.get("properties") or {}).get("@context") or {}
        pinned = set(pins_of(root_ctx))
        unpinned = sorted(used_prefixes(schema, set()) - pinned)
        for p in unpinned:
            findings.append(f"coverage   {name}: uses {p}: but its @context does not pin it")
    return findings


def load_sources():
    out = {}
    for path in glob.glob(os.path.join(REPO, "_sources", "**", "schema.yaml"), recursive=True):
        with open(path, encoding="utf-8") as f:
            out[os.path.relpath(path, REPO).replace(os.sep, "/")] = yaml.safe_load(f)
    return out


def load_profiles():
    out = {}
    for path in glob.glob(PROFILE_GLOB):
        with open(path, encoding="utf-8") as f:
            out[os.path.basename(os.path.dirname(path))] = json.load(f)
    return out


def self_test():
    table = {"schema": "http://schema.org/", "cdif": "https://w3id.org/cdif/"}
    ctx = lambda pins: {"type": "object", "properties": {k: {"const": v} for k, v in pins.items()}}
    ok = True

    def expect(label, findings, n):
        nonlocal ok
        good = len(findings) == n
        ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} {label}: {len(findings)} finding(s), expected {n}")

    wrong = {"properties": {"@context": ctx({"cdif": "https://cdif.org/0.1/"})}}
    right = {"properties": {"@context": ctx(table)}}
    nested = {"$defs": {"x": {"properties": {"@context": ctx({"schema": "https://schema.org/"})}}}}
    expect("pin-value catches a wrong binding", check_pin_values(table, {"a": wrong}), 1)
    expect("pin-value catches a nested wrong binding", check_pin_values(table, {"a": nested}), 1)
    expect("pin-value passes the table's own bindings", check_pin_values(table, {"a": right}), 0)
    expect("module-table catches a missing pin",
           check_module_table(table, {"m": {"properties": {"@context": ctx({"schema": table["schema"]})}}}), 1)
    used = {"properties": {"@context": ctx({"schema": table["schema"]}),
                           "schema:name": {"type": "string"},
                           "@type": {"const": "skos:Concept"},
                           "schema:url": {"const": "https://example.org/x"}}}
    expect("coverage catches a used, unpinned prefix (skos, from a const)",
           check_coverage({"p": used}), 1)
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true", help="prove each check still fires")
    args = ap.parse_args()
    if args.self_test:
        ok = self_test()
        print("self-test passed" if ok else "self-test FAILED")
        return 0 if ok else 1

    table = load_table()
    sources = load_sources()
    findings = check_pin_values(table, sources)
    modules = {rel: sch for rel, sch in sources.items()
               if fnmatch.fnmatch(rel, MODULE_GLOB)}
    findings += check_module_table(table, modules)
    findings += check_coverage(load_profiles())
    for f in findings:
        print(f)
    print(f"{len(findings)} finding(s); {len(table)} prefixes in {os.path.relpath(CONTEXT_FILE, REPO)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
