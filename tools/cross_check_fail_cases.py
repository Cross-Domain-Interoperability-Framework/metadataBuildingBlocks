#!/usr/bin/env python3
"""Does SHACL also reject the JSON Schema negative cases?

Every `tests/*-fail.json` is a document the JSON Schema rejects for the reason
its filename names (`test_fail_cases.py --strict` proves that half). This runs
each one through its block's SHACL rule bundle -- the same merged, deduped
`$ref`-graph bundle `validate_shacl.py <block> --emit-shapes` writes, built by
the same functions -- with pyshacl `advanced=True`, and asks whether SHACL
flags the same defect.

A disagreement between the two layers is a finding (Wackerow's SHACL review,
recommendation 10), not automatically a defect: SHACL here is deliberately
looser than the schema in places, and many blocks have no rule for a given
constraint at all. This tool reports; it does not fail on a disagreement.

Verdicts, per case. "The property" is the last `-`-separated segment of the
filename stem (`prov-wasGeneratedBy-fail.json` -> wasGeneratedBy), matched to
an IRI's local name:

    agree        a Violation or Warning the block's valid examples do NOT raise,
                 whose result path is the property, or whose message or source
                 shape names it
    missed       a shape that constrains the property selects the node carrying
                 it (or a node above that one; any node, if the defect is the
                 property's absence), and nothing naming the property is
                 raised -- the rule is in reach, so an sh:or branch accepted
                 first, or the rule is of a different kind (presence, not type)
    untargeted   the bundle constrains the property, but no shape holding that
                 rule selects the node carrying it -- typically a standalone
                 item fragment whose shape targets it by position in a record
    no-rule      no sh:path in the bundle is the property
    no-shapes    the block's $ref graph holds no rules.shacl at all
    error        the case could not be expanded to RDF or validated

"New" is measured against the union of results over the block's own valid
examples (examples.yaml refs + example*.json glob, as everywhere else), keyed
on (severity, path, message, shape, constraint component), so a Warning the
base example already carries cannot pass for agreement. The component is in the
key because one sh:message often sits above both a minCount and a value rule:
`schema:description: 42` fails sh:datatype under the message "A description
... is recommended", identical to the minCount result an example lacking a
description raises, and without the component it was discarded as old news.
The evidence column names the component, so a value error reported under a
presence message can be read for what it is. Targeting is measured by probe shapes: one
per targeted shape, carrying its targets and a constraint every node fails, so
pyshacl's report lists exactly the nodes each shape selects.

A green-looking `missed` or `untargeted` is only trustworthy if the harness can
see a flag at all, so `--self-test` proves it on cdifCore: a case with
schema:name removed must come back `agree`, the unmodified example `missed`
(rule in reach, nothing new), and the same defect under an unrelated property
name must not come back `agree`.

    python tools/cross_check_fail_cases.py --self-test   # run FIRST
    python tools/cross_check_fail_cases.py               # every case
    python tools/cross_check_fail_cases.py -f odrl       # block/case substring
    python tools/cross_check_fail_cases.py -v            # list the new results

Requires pyshacl. Report-only: exits 0 whatever it finds (1 only if no case
matched or the self-test fails).
"""
import argparse
import copy
import json
import sys
import tempfile
from pathlib import Path

import validate_shacl as vs
from bb_examples import gather_examples

SOURCES = vs.SOURCES
REPO_ROOT = vs.REPO_ROOT
FLAGGING = {"Violation", "Warning"}
SH_NS = "http://www.w3.org/ns/shacl#"
VERDICTS = ("agree", "missed", "untargeted", "no-rule", "no-shapes", "error")


def _norm(s: str) -> str:
    return "".join(ch for ch in s.lower() if ch.isalnum())


def _local(iri: str) -> str:
    return iri.rsplit("#", 1)[-1].rsplit("/", 1)[-1]


def _is_property(iri: str, subject: str) -> bool:
    """Is `iri` the property `subject` (a filename stem) names?

    Exact on the local name, after dropping a `prefix-` the filename may carry:
    containment either way made `for` match has_ForeignKey and `valueName`
    match name.
    """
    return _norm(_local(iri)) == _norm(subject.split("-")[-1])


def _sh(term):
    import rdflib
    return rdflib.URIRef(SH_NS + term)


TARGET_PREDS = ("targetClass", "targetNode", "targetSubjectsOf", "targetObjectsOf", "target")


def _path_iris(graph, node):
    """Every non-SHACL IRI under a path node (an IRI, or a blank-node path)."""
    import rdflib
    if isinstance(node, rdflib.URIRef):
        return [str(node)]
    return [str(o) for _, _, o in graph.cbd(node)
            if isinstance(o, rdflib.URIRef) and not str(o).startswith(SH_NS)
            and o != rdflib.RDF.nil]


def _reachable_paths(graph, shape):
    """Every sh:path a targeted shape can apply, through sh:property, sh:or,
    sh:node, lists and nested shapes -- but not through another shape's target."""
    import rdflib
    skip = {_sh(t) for t in TARGET_PREDS}
    paths, seen, stack = set(), set(), [shape]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        for p, o in graph.predicate_objects(node):
            if p == _sh("path"):
                paths.update(_path_iris(graph, o))
            elif p not in skip and isinstance(o, (rdflib.BNode, rdflib.URIRef)) \
                    and (o, None, None) in graph:
                stack.append(o)
    return paths


class Bundle:
    """One block's shapes graph, its target probes, and the results its valid
    examples raise."""

    def __init__(self, block_dir: Path):
        import rdflib
        self.block_dir = block_dir
        schema_files = vs.gather_schema_files(block_dir / "schema.yaml")
        rule_files = vs.gather_rule_files(schema_files)
        rule_files += vs.gather_conformance_file(block_dir)
        self.n_rule_files = len(rule_files)
        self.graph = (vs.merge_shapes_dedup(rule_files, block_dir.name)
                      if rule_files else rdflib.Graph())
        self.paths = {str(o) for p in self.graph.objects(None, _sh("path"))
                      for o in _path_iris(self.graph, p)}
        targeted = sorted({s for t in TARGET_PREDS
                           for s in self.graph.subjects(_sh(t), None)}, key=str)
        self.reach = {s: _reachable_paths(self.graph, s) for s in targeted}
        # Probe shapes: each copies one shape's targets and requires a class no
        # node has, so every node it selects is reported, and nothing else is.
        self.probe = rdflib.Graph()
        self.probe += self.graph
        self.probe_of = {}
        for i, s in enumerate(targeted):
            p = rdflib.URIRef(f"urn:x-cross-check:probe:{i}")
            self.probe_of[p] = s
            self.probe.add((p, rdflib.RDF.type, _sh("NodeShape")))
            self.probe.add((p, _sh("class"), rdflib.URIRef("urn:x-cross-check:never")))
            for t in TARGET_PREDS:
                for o in self.graph.objects(s, _sh(t)):
                    self.probe.add((p, _sh(t), o))
        self.context = block_dir / "context.jsonld"
        self.baseline = set()
        for ex in gather_examples(block_dir):
            try:
                self.baseline |= {self.key(r) for r in self.validate(ex)}
            except Exception:
                pass  # a broken example is validate_examples.py's business

    @staticmethod
    def key(r):
        return (r["severity"], r["path"], r["message"], r["shape"], r["component"])

    def load(self, doc_path: Path):
        return vs.load_example_graph(doc_path, self.context)

    @staticmethod
    def _report(data, shapes):
        import pyshacl
        _, report, _ = pyshacl.validate(
            data, shacl_graph=shapes, advanced=True, inference="none",
            allow_warnings=True)
        return report

    def validate(self, doc_path: Path, data=None):
        data = self.load(doc_path) if data is None else data
        return results_with_path_iris(self._report(data, self.graph))

    def focus_nodes(self, data):
        """{targeted shape: the nodes it selects in this data graph}."""
        report = self._report(data, self.probe)
        out = {}
        for r in report.subjects(_sh("sourceConstraintComponent"),
                                 _sh("ClassConstraintComponent")):
            p = report.value(r, _sh("sourceShape"))
            if p in self.probe_of:
                out.setdefault(self.probe_of[p], set()).add(report.value(r, _sh("focusNode")))
        return out


def _below(data, start):
    """`start` and every node reachable from it along object links."""
    import rdflib
    seen, stack = set(), [start]
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        stack.extend(o for o in data.objects(n, None)
                     if isinstance(o, (rdflib.URIRef, rdflib.BNode)))
    return seen


def results_with_path_iris(report):
    """extract_results, with sh:resultPath flattened to the IRIs it mentions.

    A result path may be a blank node (sh:alternativePath, a sequence, an
    inverse path); str() of that names nothing, so collect every IRI under it.
    """
    import rdflib
    out = []
    for r in report.subjects(rdflib.RDF.type, _sh("ValidationResult")):
        sev = report.value(r, _sh("resultSeverity"))
        path = report.value(r, _sh("resultPath"))
        iris = _path_iris(report, path) if path is not None else []
        shape = report.value(r, _sh("sourceShape"))
        out.append({
            "severity": sev.split("#")[-1] if sev else "Violation",
            "path": " | ".join(sorted(set(iris))),
            "message": str(report.value(r, _sh("resultMessage")) or ""),
            "shape": str(shape) if isinstance(shape, rdflib.URIRef) else "",
            "focus": str(report.value(r, _sh("focusNode")) or ""),
            "component": _local(str(report.value(r, _sh("sourceConstraintComponent"))
                                    or "")).replace("ConstraintComponent", ""),
        })
    return out


def names_subject(r, subject: str):
    """Which part of a result names the property the filename names, if any."""
    if any(_is_property(i, subject) for i in filter(None, r["path"].split(" | "))):
        return "path"
    want = _norm(subject.split("-")[-1])
    if want and want in _norm(r["message"]):
        return "message"
    if r["shape"] and want in _norm(_local(r["shape"])):
        return "shape"
    return None


def judge(bundle: Bundle, case: Path, subject: str):
    """(verdict, evidence, new results) for one case."""
    if bundle.n_rule_files == 0:
        return "no-shapes", "", []
    try:
        data = bundle.load(case)
        results = bundle.validate(case, data)
        new = [r for r in results
               if r["severity"] in FLAGGING and Bundle.key(r) not in bundle.baseline]
        for r in new:
            how = names_subject(r, subject)
            if how:
                where = _local(r["path"]) if r["path"] else _local(r["shape"]) or "-"
                return ("agree", f"{r['severity']} {r['component']} by {how} ({where})",
                        new)
        others = f"; {len(new)} other new result(s)" if new else ""
        if not any(_is_property(p, subject) for p in bundle.paths):
            return "no-rule", others.lstrip("; "), new
        holders = {s for s, paths in bundle.reach.items()
                   if any(_is_property(p, subject) for p in paths)}
        # A holder is in reach only if it selects the node carrying the
        # property, or a node above it -- selecting a Person does not put a
        # DataDownload's schema:name in reach. Where the defect is the
        # property's ABSENCE nothing carries it, so any selected node counts.
        carriers = {s for s, p, _ in data if _is_property(str(p), subject)}
        in_reach = set()
        for s, nodes in bundle.focus_nodes(data).items():
            if s in holders and (not carriers or any(
                    carriers & _below(data, n) for n in nodes)):
                in_reach.add(s)
    except Exception as e:
        return "error", f"{type(e).__name__}: {str(e)[:80]}", []
    if not in_reach:
        names = ", ".join(sorted(_local(str(s)) for s in holders))[:60]
        return "untargeted", (f"held by {names or 'no targeted shape'}") + others, new
    names = ", ".join(sorted(_local(str(s)) for s in in_reach))[:60]
    return "missed", f"in reach via {names}" + others, new


def self_test() -> int:
    """Prove the harness can see a flag before trusting any other verdict."""
    block = SOURCES / "profiles" / "cdifProfile" / "cdifCore"
    bundle = Bundle(block)
    base = next(p for p in gather_examples(block)
                if "schema:name" in json.loads(p.read_text(encoding="utf-8")))
    doc = json.loads(base.read_text(encoding="utf-8"))
    broken = copy.deepcopy(doc)
    del broken["schema:name"]
    failures = []
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "name-fail.json"
        bad.write_text(json.dumps(broken), encoding="utf-8")
        same = Path(td) / "unmodified.json"
        same.write_text(json.dumps(doc), encoding="utf-8")
        for path, subject, ok in (
                (bad, "name", lambda v: v == "agree"),
                (same, "name", lambda v: v == "missed"),
                (bad, "license", lambda v: v != "agree")):
            got, why, _ = judge(bundle, path, subject)
            mark = "ok  " if ok(got) else "FAIL"
            what = "unmodified" if path is same else "name removed"
            print(f"{mark} {subject:<8} on {what:<13} -> {got}  {why}")
            if not ok(got):
                failures.append(subject)
    print(f"self-test against {base.relative_to(REPO_ROOT)}: "
          f"{'PASS' if not failures else 'FAIL'}")
    return 1 if failures else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-f", "--filter", help="only cases whose block/case path contains this")
    ap.add_argument("-v", "--verbose", action="store_true",
                    help="list the new results behind each non-agree verdict")
    ap.add_argument("--self-test", action="store_true",
                    help="prove the harness flags a known defect, then exit")
    args = ap.parse_args()
    try:
        import pyshacl  # noqa: F401
    except ImportError:
        sys.exit("pyshacl not installed. Run: pip install pyshacl")
    if args.self_test:
        return self_test()

    cases = sorted(SOURCES.glob("**/tests/*-fail.json"))
    if args.filter:
        cases = [c for c in cases if args.filter.lower() in
                 str(c.relative_to(SOURCES)).replace("\\", "/").lower()]
    if not cases:
        print("::error::no tests/*-fail.json matched -- nothing was checked.")
        return 1

    def label(c):
        return str(c.parent.parent.relative_to(SOURCES)).replace("\\", "/")
    wb = max(len(label(c)) for c in cases) + 2
    wc = max(len(c.name) for c in cases) + 2
    bundles, counts = {}, {}
    print(f"{'block':<{wb}}{'case':<{wc}}{'shacl':<12}evidence")
    print("-" * (wb + wc + 60))
    for c in cases:
        block = c.parent.parent
        if block not in bundles:
            bundles[block] = Bundle(block)
        subject = c.name[:-len("-fail.json")]
        verdict, why, new = judge(bundles[block], c, subject)
        counts[verdict] = counts.get(verdict, 0) + 1
        print(f"{label(c):<{wb}}{c.name:<{wc}}{verdict:<12}{why}")
        if args.verbose and verdict != "agree":
            for r in new:
                print(f"{'':<{wb + wc + 12}}[{r['severity']}] "
                      f"{_local(r['path']) or '(node)'}: {r['message'][:100]}")

    disagree = len(cases) - counts.get("agree", 0)
    print()
    print("  ".join(f"{k}: {counts.get(k, 0)}" for k in VERDICTS))
    print(f"{disagree} of {len(cases)} negative cases are not flagged by SHACL for the "
          f"reason they name (report-only; not a failure).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
