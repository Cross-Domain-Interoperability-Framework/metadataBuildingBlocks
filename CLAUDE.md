# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Read first

**`agents.md` is the authoritative reference** — repository structure, every tool's
CLI, composition rules, namespace policy, conformance URIs, OGC-vs-this-repo deltas. Read the
relevant section before non-trivial work, and update it when you change a convention or a tool.
`README.md` documents the schema pipeline and the JSON Forms conversion.

This file covers only what those two don't: the commands you'll actually run, and the
project-specific traps that cost real time. The traps are in two sections — **Traps** is what bites
you inside this repo, **Traps — other CDIF repos** is what bites downstream when a change here
ships. Start with the first one.

## Commands

```bash
pip install -r requirements.txt          # jsonschema, PyYAML (+ optional pyshacl)
```

**Regeneration — run both, always, in the same commit as the source edit:**

```bash
python tools/resolve_schema.py --all      # -> resolvedSchema.json (85 blocks, ~5 s)
python tools/regenerate_schema_json.py    # -> *Schema.json (85 blocks, <1 s)
```

Locally, `--all` is the honest thing to run before a commit. To regenerate only what your
edit can reach — what CI does on a pull request — ask which blocks those are:

```bash
python tools/affected_blocks.py --base origin/main    # prints schema.yaml paths, or ALL
```

**Validation:**

```bash
python tools/validate_examples.py                        # JSON Schema gate, all examples (~12 s)
python tools/validate_examples.py -f spatialExtent       # single block / substring filter
python tools/validate_shacl.py <profile-name> --strict   # opt-in SHACL, one target
python tools/audit_building_blocks.py                    # files, freshness, examples, SHACL coverage
python tools/audit_building_blocks.py -c type-enum       # @type enum vs the SHACL list restating it
python tools/test_fail_cases.py --strict                 # negative tests fail for their NAMED reason
python tools/cross_check_fail_cases.py                   # ...and does SHACL flag them too? report-only
python tools/audit_cdif_vocabulary.py --self-test         # then -o to inventory every cdif: term
python tools/check_context_pins.py                       # @context pins vs context/cdif-context-2.0.jsonld
```

**`context/cdif-context-2.0.jsonld` is the normative prefix table, and records do not reference
it** -- they keep an inline `@context` object. Every module in `profiles/cdifProfile/` repeats the
whole table as optional `const` pins, because a `$ref`'d `@context` would be *replaced* by
`deep_merge` rather than merged. Add a prefix to the file and to all nine modules together;
`check_context_pins.py` (a gate in `check-examples.yml`) fails until both agree. Details and the
domain-prefix table are in `agents.md` under *Vocabulary Namespaces*.

**`cdif:` terms are minted and defined nowhere.** `https://w3id.org/cdif/`
returns 200 only because it redirects to the book, while a term IRI such as
`https://w3id.org/cdif/PrimaryKey` returns 404 — no `model` block, no `ontology.ttl`.
`audit_cdif_vocabulary.py` produces the annotatable inventory an ontology would be written from
(run it for the current term count),
and its outputs are gitignored like `ig_audit.*`. Authoring that ontology is **not scheduled work**.

**Implementation-guide consistency — the annotate / implement / re-run loop:**

```bash
python tools/audit_ig_consistency.py --self-test         # run FIRST: proves each check still fires
python tools/audit_ig_consistency.py -o ig_audit.json    # findings, each with an empty "fix" field
#   a reviewer writes into "fix" on the rows they have decided; implement those; then
python tools/audit_ig_consistency.py -o ig_audit.json    # re-run: annotations CARRY FORWARD
```

Fixes are matched on `(check, guide, property)`, never on `line` — line numbers move as soon as
anything above them is edited. The run prints how many carried and how many no longer have a
finding; the second number is the useful one.
`ig_audit.json`, `ig_audit.md` and `ig_audit.*.json` are gitignored.

A mismatch tells you the guide and the schema disagree, **not which is wrong.** The fix is
sometimes on the *schema* side.

**The authoritative check is the OGC postprocessor, not the local tools** — it runs JSON Schema,
then JSON-LD uplift, then SHACL. `validate_examples.py` covers only the first step, and
`validate_shacl.py` rebuilds the rule bundle from the `$ref` graph rather than the postprocessor's,
so it can disagree. Reproduce CI locally with Docker:

```bash
./build.sh                               # full validate + build, writes build/ and register.json
./view.sh                                # bblocks-viewer at http://localhost:9090
```

## Architecture

**One source of truth, two generated layers.** `schema.yaml` is authoritative. From it:
`resolvedSchema.json` (standalone, external `$ref`s resolved into `$defs` + internal refs, recursive
types left as cycles) and `<dirname>Schema.json` (a JSON mirror with `$ref` extensions rewritten).
CI then generates `build/` via the OGC postprocessor. Editing a `schema.yaml` without regenerating
leaves the change in the source and in nothing that validates against it — the
`check-schema-drift.yml` workflow fails on exactly that, on push to `main` as well as PRs.

**The drift check is incremental on a PR and exhaustive on `main`, and that split is the design.**
A pull request regenerates only the reverse-`$ref` closure of its change set
(`tools/affected_blocks.py`); a push to `main` regenerates everything. `--all` takes ~5 s here,
so incremental PR regeneration saves nothing worth having in this repo. Keep it anyway — it is
harmless, and the domain repos run the same workflow over corpora where `--all` takes minutes. It is
sound because a block's output depends only on its own `$ref` closure, which is a property of
`resolve_schema.py` that was measured rather than assumed, and could stop being true. **The
unconditional `--all` on push to `main` is what would catch that, so do not make `main`
incremental as well** — and note what a green incremental run does *not* claim: a stale artifact in
a block the change set cannot reach was never regenerated on that run. The saving also varies
hugely with position in the graph, so a hub edit
buys almost nothing. `regenerate_schema_json.py` stays full everywhere: it runs in under a second.

**Building block trees** under `_sources/`, 85 blocks: `schemaorgProperties/` (19),
`cdifDataType/` (21), `odrlProperties/` (8), `niaidProperties/` (6), `provProperties/` (3),
`skosProperties/` (3), `xasProperties/` (6), `bioschemasProperties/` (2), `qualityProperties/` (2),
`profiles/` (15). The
canonical DDI-CDI transcriptions are in `archive/ddiProperties/` -- reference-only,
`$ref`d by no active schema. Profiles are split in two: `profiles/cdifProfile/` holds the nine
**modules** (each adds one slice: `cdifCore`, `cdifDiscovery`, `cdifProvenance`,
`cdifDataDescription`, `cdifDataStructure`, `cdifManifest`, `cdifAccess`, plus the self-contained
`cdifCodelist` and `cdifConceptScheme`); `profiles/cdifCompositeProfile/` holds the six
**composites**, thin `allOf`s over modules (`CoreDiscovery`, `DiscoveryDataDescription`,
`DiscoveryDataDescriptionStructure`, `cdifComplete`, `cdifNIAID`, `xasDocument`). Re-count here
when you add a block, a module or a composite: tools have been written from a stale count.

**`odrlProperties/` and `cdifAccess` are the access slice** — ODRL 2.2 access/licence policy.
The eight blocks are `odrlPolicy`, `odrlOffer`, `odrlRule`,
`odrlAction`, `odrlAsset`, `odrlParty`, `odrlConstraint`, `odrlTerms`; `cdifAccess` is the module
that wires them to a Dataset, and it is **the only slice-adding module in no composite**
(no composite `$ref`s it), so there is no `cdifComplete`-style record that exercises it. It ships
to `profile-access`, published as
`profile-access-draft`, one of the 14 sync targets (count `REPOS`, not this sentence).

**Eight workflows, and three of them write to the repo.** `check-schema-drift.yml` (the
regeneration gate, below), `process-bblocks.yml` (the OGC postprocessor; auto-commits `build/` as
"Building blocks postprocessing"), `generate-jsonforms.yml` (auto-commits as "Generate JSON Forms
schemas"), `deploy-viewer.yml` (publishes the record viewer), `check-release-drift.yml` (this
repo's blocks vs the release repos' copies), `check-examples.yml`,
`check-jsonforms-reproducible.yml` (regenerates the form schemas three times under different
`PYTHONHASHSEED` values and compares), `pr-check.yml`. Count the directory rather
than trusting this sentence.

**The record viewer is a deployed Flask app living in this repo**, not a side script:
`tools/cdif_viewer_app.py` plus `tools/cdif_record_to_html.py`, `requirements-viewer.txt`,
`render.yaml` (Render service) and `htmlViews/`. `python tools/cdif_viewer_app.py` runs it locally;
`agents.md` documents both CLIs. Changing the record→HTML renderer changes a live service.

**Composition rules** (violating these is the usual cause of a confusing validation error):
- **Composites** (`profiles/cdifCompositeProfile/`) are pure `allOf` of module `$ref`s, with no
  inline properties: every one is `{type, allOf}`.
- **Modules** (`profiles/cdifProfile/`) are *not* — every one carries inline properties,
  and `cdifCodelist` and `cdifConceptScheme` stand alone: they do not compose `cdifCore`, and
  `$ref` only a few shared blocks (`objectReference`, `labeledLink`, `organization`, `person`).
  Those two are building blocks that happen to live under `profiles/`. "Profiles are pure `allOf`
  of BB `$ref`s" describes composites only; do not read it as a rule modules are breaking.
- A BB may therefore reference a module's schema, and one does: `cdifEnumerationDomain` →
  `cdifCodelist`. `cdifConceptOrTerm` references the canonical `skosProperties/skosConcept`,
  not a module.
- **Two link blocks, with a clean division.** `schemaorgProperties/labeledLink` is **a work at a
  URL** — a licence, a terms-of-service document, a manual; the value *is* the thing pointed at,
  and it optionally carries `dcat:hadRole`/`dcterms:relation`.
  `schemaorgProperties/linkRole` is **a typed relationship to a target** —
  `schema:linkRelationship` names the relation, `schema:target` is a `schema:EntryPoint`. The test
  is whether the relationship carries information: a licence needs no role, a related resource is
  meaningless without one. `archive/ddiProperties` keeps its own canonical
  `dt-Reference` and is not part of this.
- A BB schema is a single node, no `@graph` wrapper. Class targets default to
  `anyOf [inline class, {@id} reference]`, and a reference is **sealed**
  (`additionalProperties: false`, `required: ['@id']`).
- Item-level BBs (a provenance activity, an archive distribution item) need a **wrapper BB** to
  supply the root property — otherwise their constraints land on the root object.

**`cdi:` is for classes, `cdif:` for properties** — every CDIF property is `cdif:` and camelCase,
including those taken from DDI-CDI; class names such as `cdi:InstanceVariable` keep the DDI-CDI
prefix. `tools/rename_cdif_properties.py` converts records that use the old spellings
(`cdi:isStructuredBy`, `cdif:has_PrimaryKey`), and its table maps each to the current one.

**`schema` binds to `http://schema.org/`, not https** — `https://schema.org/Dataset` is a different
IRI that denotes nothing here.

**Domain repos** (`usgin/ddeBuildingBlocks`, `usgin/ecrrBuildingBlocks` and
`amds-ldeo/geochemBuildingBlocks`) reference this repo's blocks by absolute
`https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/...` URL,
and receive shared tools via `tools/sync_resolve_schema.py`. A rename here silently breaks them —
their refs are resolved over the network at their build time, not ours.

## Traps
- **Regeneration and validation are fast here; measure before you background anything.**
  `resolve_schema.py --all` takes about 5 s and `validate_examples.py` about 12 s, so both are
  foreground commands in this repo. `resolve_schema.py` is synced to the domain repos, where the same
  command takes minutes (geochem, 242 blocks: about 6 min) — so do not carry the 5 s figure into a
  domain repo.
- **An unresolvable `$ref` is fatal and nothing is written.** Use `--allow-unresolved` only to
  inspect damage in a repo whose refs are already broken.
- **Windows hides case bugs.** A `$ref` whose case doesn't match the file resolves here and 404s on
  Linux, and the generator will overwrite a differently-cased tracked file in place while reporting
  "unchanged". Test filename case against `git ls-files` (which stores exact case), and existence
  with an explicit case-sensitive check — `Path.exists()` will lie.
- **CI auto-commits `build/` after every push** ("Building blocks postprocessing", "Generate JSON
  Forms schemas"), so `origin/main` moves on its own. Always `git fetch` and rebase before a
  follow-up push.

  **Two merges inside ~3 minutes make the postprocessor go red without anything being wrong, and
  the red reads as a validation failure.** The first merge's run tries to push its `build/`
  auto-commit after the second merge has moved `main`, and the push is rejected as
  non-fast-forward. **Read the step list before the diff:** if `OGC BB postprocess` -- the
  authoritative JSON Schema + uplift + SHACL pass -- is `success` and only `Add & Commit` failed,
  with every publish step after it skipped, nothing is wrong. The `concurrency` group on
  `process-bblocks.yml` cannot prevent this: it serializes that workflow against itself, and the
  racer is a *merge*, not another run. **It self-heals** -- the second merge's own run regenerates
  `build/` from the newer tree, so nothing needs re-running. The cheapest avoidance is to wait for
  the postprocessor to go green before merging the next PR. The step itself belongs to
  `opengeospatial/bblocks-postprocess/.github/workflows/validate-and-process.yml@master`, so a
  retry cannot be added here without replacing that call -- the fix belongs upstream, as
  `git pull --rebase` plus a retry around its push. The structural option is to stop pushing
  `build/` to `main` at all (upstream supports `deploy.mode` `artifact` or `branch`), which is the
  same move `skip-pages: true` makes against the Pages double-deploy race -- but it relocates
  `build/`, which the release sync, the viewer deploy and anything reading `build/` from `main`
  depend on, so it is not a casual change.

- **A generated bundle is emitted from your WORKING TREE, so a stale branch publishes a stale
  version pin — and the dry run cannot tell you which side is stale.**
  `validate_shacl.py --emit-shapes` bakes in whatever conformance URIs your tree holds, so a branch
  cut from an unfetched local `main` emits old pins into a release bundle.
  `sync_release_repos.py`'s dry run prints `WOULD COPY` for "the release repo differs from your
  tree", which reads as *the release repo has drifted* and is equally true when your tree is the
  stale one; copying then downgrades a published artifact.
  So: **`git fetch` and merge `origin/main` before emitting anything you intend to push
  downstream**, and when a sync reports drift, check `git log <your-base>..origin/main` before
  deciding which direction is wrong. `git status` saying "clean" means your tree matches your
  branch, not that your branch matches the remote — and in this repo, where CI moves `main` on its
  own several times a day, those are different claims. A version pin is the tell: if a diff changes
  a `w3id.org/cdif/<profile>/<version>` value, stop and work out which value is current before
  pushing.
- **Stage explicit paths, not `-A`.** Tracked-but-transient files at the root (`redirectTest.txt`,
  `output.json`, `expanded.ttl`) show as modified constantly; `audit_full.txt`, `audit_check.txt`
  and `resolve_run.log` are untracked tool output. None of them should ride along in a commit.
- **Commit regenerated artifacts separately** from unrelated changes. When a regeneration sweeps up
  pre-existing drift, split it: revert your source edit, regenerate, commit the catch-up alone, then
  restore and commit your actual change.
- **The JSON Schema gate is clean: `validate_examples.py` reports 0 failed, 0 errors.**
  A failure means you broke something. **Watch all three numbers.** An unreadable or unparseable
  file is an *error*, not a *failure*, so it slips past "0 failed" entirely. The total tracks the
  corpus (168 examples), so treat the gate as "0 failed, 0 errors" rather than a fixed number.
- **An `example*.json` must be referenced from its block's `examples.yaml`**, as
  `snippets: [{language: json, ref: <file>}]` — that is what the OGC postprocessor publishes and
  validates. An unreferenced file still passes locally, because the local tools also glob
  `example*.json`, while being invisible to CI and to the published block. The one-liner that finds
  one:

  ```bash
  for f in $(find _sources -name 'example*.json'); do d=$(dirname "$f"); \
    grep -q "$(basename "$f")" "$d/examples.yaml" || echo "UNREFERENCED: $f"; done
  ```

  **The inverse is a file that IS referenced but is not named `example*.json`.** The postprocessor
  publishes and validates whatever `examples.yaml` names, so local discovery must do the same. All
  three local tools share one discovery helper, `tools/bb_examples.py`: `examples.yaml` refs union
  the glob, and the glob is only a fallback for the blocks that have no `examples.yaml`.

  **`bb_examples.py` is in `sync_resolve_schema.py`'s TOOLS**, because
  `validate_examples.py` imports it at module level and that tool is synced to
  the three domain repos -- a target receiving one without the other fails at
  import. The import is module-level deliberately: a lazy import falling back to
  the glob would restore the blind spot silently. **A new tool that discovers examples by
  globbing `example*.json` reintroduces it.**
- **Profile conformance is a Violation in both layers.** A record that omits a profile's
  `dcterms:conformsTo` URI fails SHACL as it fails the JSON Schema. Whether a declaration is
  *correct* is checked by `detect_conformance`, not by these shapes.
- **A JSON Forms `defaults.json` is the only source of its records' conformance, and nothing
  checks it.** `convert_for_jsonforms.py` copies `defaults.json` and `uischema.json` into `build/`
  verbatim — no generator. Most of a defaults file exists to give form controls a shape to bind to
  (`"schema:name": ""`, empty arrays), so it is deliberately not a valid record. But neither
  uischema exposes `schema:subjectOf`'s `dcterms:conformsTo` or its `schema:additionalType`, so an
  author can never reach them, and the generated form schema drops the `contains` constraint (JSON
  Forms does not support it). Whatever the file says ships unedited and unflagged. It must carry
  `schema:additionalType: dcat:CatalogRecord` — without it `ConformanceValidate.extract_conforms_to`
  skips the node and reads the record as declaring nothing — and both files default to `core/2.0`,
  the one profile `cdifCore` requires by a hard `contains` and the most a blank record can honestly
  claim.

- **`conformance.shacl` is collected from the target block only, and the postprocessor does not
  publish it.** `rules.shacl` travels with the `$ref` graph, which is right for structural shapes —
  a codelist's required properties apply wherever a codelist appears. It is wrong for "your catalog
  record should declare *this* profile", which is true of one profile only: `cdifEnumerationDomain`
  references `cdifCodelist`, so a codelist advisory in `rules.shacl` would land in the
  `data_description` and `data_structure` bundles. `validate_shacl.py` therefore collects
  `conformance.shacl` **from the target block only**, never through the graph
  (`gather_conformance_file`); `cdifCodelist`, `cdifConceptScheme` and `cdifAccess` use it. The
  cost: `conformance.shacl` does not appear in `build/register.json`, so those advisories are
  enforced by `validate_shacl.py` alone, and moving a pin there deletes it from the authoritative
  bundle. The other modules keep their `ConformsToShape` in `rules.shacl`, each targeted at a
  dataset that uses the profile.

- **`ddiProperties` (now `archive/ddiProperties/`) examples use the canonical DDI-CDI datatypes, not CDIF's simplifications** —
  `cdi:name` is an `ObjectName` (`{@type, cdi:name}`), `cdi:definition` an `InternationalString`
  wrapping a `LanguageString`, `cdi:encoding`/`cdi:physicalDataType` a `ControlledVocabularyEntry`.
  Arity is per-block, not per-property: `cdi:name` is an array on most blocks but a single object on
  `TabularTextDataSet`. Union blocks pick a branch by `@type` and the branches differ in more than
  the type — `cdi:isStructuredBy` is on `WideDataSet` while a `TabularTextDataSet` uses
  `cdi:correspondsTo`, and an abstract type such as `cdi:DataStructureComponent` is never a valid
  choice. Check the target `$defs` rather than copying a sibling example.

- **A negative test that fails for the wrong reason asserts nothing.** The OGC layout puts
  `tests/*-fail.json` beside each block, meaning "this must NOT validate". `tools/test_fail_cases.py`
  checks *why* each one fails, not just that it does: every case (256 of 256) fails on the
  constraint its filename names, and none is a byte-identical copy of a case in another block.
  **That must stay so** — `--strict` is a hard gate in `check-examples.yml`. Five blocks have no
  `tests/`, and none can have one: `cdifConceptOrTerm`, `cdifConceptOrTermOrString`,
  `cdifStructuredDataSet` and `provProperties/derivedFrom` are pure unions (a mutation fails every
  branch and names no property), and `odrlTerms` is a `$defs`-only type library whose root accepts
  any document -- its terms are exercised through `odrlAction`'s `rdf-value-fail.json`. Run it with
  `--strict` to fail on a case that asserts nothing, `--coverage` to list untested blocks. Note the
  matcher's own limits: an error on `@type` and an `anyOf` *message* (which prints the whole
  instance, so every token "matches") are both discounted, while the error *path* counts as strong
  evidence. `all_errors` descends into `error.context`, so an anyOf case's branch errors supply
  real paths.
  **Do not "wire" a fail case into `examples.yaml`.** No `examples.yaml` names one, and that is
  correct. The postprocessor discovers `tests/*-fail*` on its own and marks each `requireFail`;
  an `examples.yaml` entry would publish it as an example that must *pass*. The postprocessor
  accepts **any** error as a pass, JSON Schema or SHACL, so a green `report.json` says nothing
  about whether a case fails for its own reason. `test_fail_cases.py --strict` is what checks that.
  `cross_check_fail_cases.py` asks the SHACL question and is report-only. The authoring rules are
  in `agents.md` under *Building Block Structure*.

- **A rule that stops working looks exactly like a rule that passes.** `sh:targetObjectsOf` on a
  property that has been renamed matches nothing and reports zero violations. A SPARQL target
  selecting `schema:additionalType "dcat:CatalogRecord"` as a **string literal** matches nothing,
  because records carry `{"@id": …}`. An `if: required: [...]` guard on a property the schema
  requires unconditionally is *always* true, so a "conditional" pin is mandatory for every record.
  A frame sub-frame that names an inner property is a **match filter**, so a node lacking it is
  discarded with no warning. A regression gate that reports "N examples ok" when *no* example
  passes under either side can prove nothing. When you change a property name, a marker's
  serialization, or a frame, grep for every rule that mentions it and prove the rule still fires on
  a case it should reject — a green result from an unfired rule is the default, not the exception.

- **A `const` on a compact IRI only works if the *output context* declares that prefix.** The
  schema and the context are different artifacts and nothing checks them against each other.
  `xasInstrument` pins `{"@id": {"const": "wd:Q3099911"}}`, and the profiles validate the **framed**
  document, so the xasDocument frame has to declare `wd`: without it framing expands the value to
  `https://www.wikidata.org/entity/Q3099911` and cannot compact it back, and every document fails
  once per instrument on a value it carries correctly. Prefer matching the full IRI when writing a
  new one.

- **`validate_examples.py` checks the raw example; `FrameAndValidate` checks the framed tree.**
  The collapse happens in between, so this repo can report a clean run while every downstream
  release example is broken. `ARRAY_PROPERTIES` in `validation/tools/FrameAndValidate.py` exists to
  restore what compaction flattens. A property that is an array in the schema and a scalar after
  framing belongs in that list — but it is keyed on name alone, so a property that is an array in
  one place and a scalar in another (`schema:identifier` on an instrument vs on a Person) has to be
  keyed on `parent_key` or `type_list` instead.
  **The list is hand-maintained.** A missing entry surfaces only when some example happens to
  carry exactly one value, and then reads as a content error rather than a framing bug;
  `tools/audit_array_properties.py` compares the schemas' array-typed properties against it.
  `cdif:hasForeignKey` is `type: array` at every site and belongs in the list;
  `cdif:hasPrimaryKey` must stay out: it is a `$ref` to a single object, so wrapping it would
  break it. The two look symmetrical and are not.

- **A union failure names nothing at the top level.** `jsonschema`
  reports an `anyOf`/`oneOf` failure as ONE error whose message interpolates the entire instance
  and names no property; the real errors are in `error.context`. Most class targets here are
  `anyOf [inline class, {@id} reference]` and every union branches on `@type`, so this is the
  default shape of a failure, not an edge case. `FrameAndValidate.explain_error`
  flattens that tree, dedupes (sibling branches differ only in their `@type` pin, so one defect is
  reported once per branch) and ranks by path depth,
  demoting `const`/`enum`/`contains` on `@type` as branch selection. **Do not treat the first line
  as authoritative:** a `required` raised by a *declining* branch is not demoted and can still
  outrank the real error on depth.

- **Deleting a block from a `schema.yaml` by cutting to end-of-file will take `$defs` with it.**
  `$defs` is conventionally last. `resolve_schema.py` refuses to write anything when a `$ref` goes
  unresolved, so the damage surfaces immediately rather than shipping — but a verification that
  only checks for what you meant to remove will not notice what else went. Cut by explicit line
  boundaries and diff the top-level keys before and after.

- **A key names variables by reference only, and there is one key class.**
  `cdif:indexes` is an `objectReference` (sealed `{@id}`) at all three CDIF sites -- `cdifKey`, and
  `ForeignKey` / `PrimaryKey` in `cdifDataStructure` -- because a key's variables are declared once
  in `schema:variableMeasured` and referenced from each `cdi:ComponentPosition`. An inline variable
  there would be a second copy of an existing node, which framing's embedded copy cannot be told
  apart from. That uniformity is what makes the property safe in
  `FrameAndValidate.REFERENCE_ONLY_KEYS`, which matches on **property name alone**. Narrow any new
  definition of it the same way or that collapse starts destroying data.
  `$defs/PrimaryKey` in `cdifDataStructure` is a `$ref` to `cdifKey`, and **the one key class is
  `cdif:PrimaryKey`**, so a dataset-level and a structure-level key can be one node referenced
  twice. It is not `cdif:Key`, because DDI-CDI's `Key` means something else (data instances, not
  the components that identify them). The block keeps the
  name `cdifKey`: `cdifDataDescription` uses it too, and a `$ref` from there into
  `cdifDataStructure` would pull that module's SHACL, conformance advisory included, into the data
  description bundle.
  `cdif:ForeignKey` stays separate: `cdif:references` is a real difference, and it is
  required, as are `cdif:indexes` and `cdif:value` on its position wrappers. `cdif:value` is
  `minimum: 1, default: 1` everywhere.
  The properties are `cdif:hasPrimaryKey` / `cdif:hasForeignKey`, **not** `cdi:`, by the
  namespace rule at the top of this file -- their values diverge from the DDI-CDI XMI.

- **A guide is checked against its COMPOSITE, not its module — and `contains` is walked**
  (`audit_ig_consistency.py`). A release guide describes a conforming
  record, so `profile-datastructure` legitimately documents the catalog record even though
  `schema:about`, `schema:sdDatePublished` and `schema:encodingFormat` come from `cdifCore` and
  `dataDownload`: a record whose catalog record omits
  `schema:about` **fails the composite and passes the module.** Each module resolves against the
  narrowest composite containing it, derived from the composites' own `allOf`.
  `contains` appears in most schema files — every `@type` token check is one — and anything
  reachable only through it drops out of the index if the walker skips it. If you add an
  applicator keyword to a schema here, check the walker handles it;
  `contains` is the only one this register uses beyond `allOf`/`anyOf`/`oneOf`/`if`/`items`.

- **A shape nothing references is dead even though it loads.** A `sh:PropertyShape` with no target
  and no referrer never runs. The temporal rules show the pattern:
  `cdifd:temporalExtentProperty` is reached by `cdifd:temporalCoverageNode`
  (`sh:targetClass schema:Dataset`, and not every subject of `schema:temporalCoverage`, which would
  also judge NIAID samples, whose values are `nde:TemporalInterval`) at **`sh:Warning`**. The
  contact-point e-mail pattern is anchored, with `sh:flags "i"`.
  **Do not delete the `schema:name "example ..."` branches in the item-level SPARQL targets** --
  they look like test fixtures leaking into production, but they are the only
  reason `additionalProperty`, `definedTerm`, `identifier` and `variableMeasured` select any node
  in their own standalone examples, so removing them leaves those examples validating nothing.
  **Temporal coverage, schema and SHACL.** `cdifd:timeIntervalNode` needs any ONE of the four
  bounds, as the JSON Schema accepts a named-era interval and either bound alone. `@type` is
  required in the schema on the calendar, named-era and numeric interval objects and on the
  numeric form's two instants, and SHACL follows:
  a non-literal `temporalCoverage` value must be a `time:ProperInterval`
  (`cdifd:temporalCoverageObjectProperty`, Violation), and each bound must be a typed
  `time:Instant` with either a `time:inTimePosition` that is a `time:TimePosition` or a
  `time:inXSDDate` matching the schema's date pattern.
  The named-era form declares `time:hasBeginning` and `time:hasEnd` too (either instant
  form, `$defs/instant_type`): a form in an `anyOf` has to
  declare every property it means to constrain, because one matching form is enough.
  **Still different:** SHACL is looser on one calendar bound mixed with one numeric bound; it
  only warns on a free-text string (schema accepts any string) or a number (schema rejects it).
  **Use `sh:or` over named shapes, not `sh:node`, when a failure should read as one finding:**
  `sh:node` adds nested `sh:detail` results, and `validate_shacl.py` and `validate_examples.py`
  both count every `sh:ValidationResult` node.

- **`cdi:DataStructure` is abstract: no record types a structure with it.**
  A record states `cdi:DimensionalDataStructure`, `cdi:LongDataStructure` or
  `cdi:WideDataStructure`, and not the superclass beside it. Each layout carries `not: contains`
  on `@type`, and SHACL rejects the stated type and holds
  each layout to its component kinds (Long: exactly one identifier, descriptor and value).
  **One consequence:** a structure that is only keys cannot be written (every
  layout requires components). A Dimensional structure **requires a dimension component** (or an
  undescribed `@id` reference).
  **In SHACL the counts are `sh:Warning`:** a Long structure's exactly-one identifier, descriptor
  and value, and a Dimensional structure's required dimension. The
  rules that a structure carry components at all, and that a layout exclude the wrong kinds, are
  Violations.
  Downstream, geochem's base and product examples have Dimensional structures with only measures.
  Geochem pins a snapshot tag, so they meet these rules only when the pin moves.

- **An empty branch in an `anyOf` switches its siblings off.** `anyOf: [A, B, {}]` accepts
  everything, so neither A's nor B's rules ever run. `cdifManifest` selects the rules for an
  archive part with `if`/`then` on the part's `@type` instead. SHACL's tabular shape uses
  `sh:xone` to match the schema's "exactly one of delimited or fixed width"; it
  has no datatype checks on tabular properties, so a numeric delimiter fails only the schema.
- **`schema:variableMeasured: []` in a data description record is deliberate**: the
  property is required but may be empty, and only a non-empty one pins `data_description`
  conformance, so a record can compose the profile and describe no variables. Adding
  `minItems: 1` would break the ADA records this exists for.

- **A value rule inside an `sh:or` of alternatives checks only the branch that decided it.**
  `organization`, `person`,
  `definedTermSet`, `monetaryGrant`, `definedTerm` and `identifier` express "name OR identifier
  OR an IRI @id" as a node-level `sh:or`, with `sh:datatype xsd:string` on the name *inside* its
  branch. SHACL stops at the first branch that conforms, so an organization with an IRI would pass
  with `schema:name: 42` -- the datatype runs only on nodes whose name is their sole
  identification. Each therefore carries the value check a second time OUTSIDE the `sh:or`, with no
  `minCount` (presence stays the or's business), so it checks a value that is there and says
  nothing about one that is not. Do not "simplify" by deleting the in-branch datatype: it is what
  stops a name of `42` from counting as the identification. The same split applies to any rule
  that mixes presence and value. The DefinedTerm copies in `agentInRole` and `spatialExtent` follow
  the same pattern and are declared byte-identically, so a bundle carrying both reports each
  finding once.

- **A SHACL target selected by the property under test cannot fail.** `xasFacility`'s shape
  targets Places *by* their `schema:additionalType`, so a constraint on that property there could
  never fail: a facility with `schema:additionalType` removed entirely is simply never selected.
  The requirement is enforced by a second shape whose target establishes context *without reading
  the property under test* — `cdifd:xasAnalysisLocationClassified` selects Places reached as the
  `schema:location` of an activity classified `xas:analysisevent`. When you write a shape, ask
  what instance it is supposed to reject and check that it does; a target that names the
  constraint's own property makes the rule decorative.

- **A SHACL target that selects a schema.org TYPE claims far more than the building block does,
  and the bill arrives in someone else's repo.** The mirror image of the trap above. The `action`
  block is a **web service operation** — `description.md` says "invoked via HTTP", and its only
  consumer here is `webAPI`'s `schema:potentialAction`. `geochemBuildingBlocks` types each
  analytical workflow step as a `schema:Action` (a step is a `schema:HowToStep`), so a rule that
  requires `schema:target` of every Action-typed node demands a URL from a sample-preparation
  step. A type list can never enumerate everyone else's modelling.
  **This repo's corpus cannot catch that**, which is the part worth remembering: a rule can be
  wrong in a way your own examples are structurally incapable of showing, and the domain repos are
  where that surfaces.
  `action/rules.shacl` splits presence from content, each selected by what makes it true: presence
  is contextual (`sh:targetObjectsOf schema:potentialAction` — context that does not read
  `schema:target`), content applies wherever an Action does carry a target (SPARQL, scoped to
  Action types, because `linkRole`'s `schema:target` is also an `EntryPoint` and legitimately
  carries `schema:url` instead of a template). Content must stay position-independent or it stops
  firing on this block's own two standalone examples, which are root nodes rather than
  `potentialAction` objects.
  **The JSON Schema still requires `schema:target`.** JSON Schema binds the block's users, SHACL
  binds every node in the graph — that asymmetry is the thing to check before you write a
  type-selected target.
  **A "needs a sync" line in this file goes stale the moment the sync runs**, and nothing updates
  it; check the release repo's own log for a re-emit commit rather than trusting a paragraph here.

- **The four retired XAS terms accept BOTH spellings, on purpose.** `xas:beamline`,
  `xas:xraysourcetype`, `xas:probe` and `xas:temperature` are retired onto NeXus base classes
  (`nxs:` = `https://manual.nexusformat.org/classes/`), and each constraint site is
  an `enum` of the NeXus form plus the old one. A hard swap would break `cdifnexmetadata` —
  including `emit.py` and the concept maps of a package on PyPI — and `XAS-CDIF`, while
  `cdifnexmetadata`'s own tests would stay green because they assert the old tokens.
  The `xas:` alternatives can only come out once those two emit the NeXus form. **`xas:facility`
  is deliberately NOT retired**: it covers a synchrotron, an XFEL *or a laboratory* facility,
  while `NXsource` is the storage ring — the narrower `xas:synchrotonfacility` is what corresponds
  to `NXsource`, and the glossary records it as `skos:narrower`. Do not "finish the job" by
  mapping `xas:facility` onto `NXsource`.

- **`resolve_schema.py` is the same file here and in the domain repos, so the blind-copy sync is
  safe in both directions.** Two of its behaviours matter here.

  **`_has_structure_outside_defs` exempts a defs-only schema from `inline_low_use_defs`**, alongside
  the `isTypeLibrary` flag — so exemption is detected from content, not only from a
  hand-set `bblock.json` field. Without it a type-library module loses every def and publishes a
  `resolvedSchema.json` holding nothing but `$schema`, title and description. `$ref` and inlined
  content are equivalent in JSON Schema, so a large diff in a resolved artifact
  does not imply a behaviour change — check verdicts, not bytes.

  **`vendor/remote/` is a committed path, not a tempdir.** `_URL_CACHE_DIR` is
  `REPO_ROOT / "vendor" / "remote"` with a `vendor/remote-lock.json`
  and fetching gated behind `--refresh-remote` (`_ALLOW_FETCH = False` by default). The mechanism
  stays **inert while no source declares a URL `$ref`**, and `check-schema-drift.yml` depends on
  that: its claim that both tools "run entirely offline and the result depends only on the
  checked-out tree" holds only because there is nothing to fetch. The first
  source to gain a URL `$ref` changes the drift check's character — the resolved output would then
  depend on `vendor/remote/` contents and on when they were last refreshed, not on the tree alone.
  If that day comes, the lock file is the thing that keeps the build reproducible, and it has to be
  committed and checked, not just present.

- **Before syncing any other tool downstream, diff for content unique to the TARGET.**
  `sync_resolve_schema.py`'s dry run reports `DIFF <repo>` whichever side is ahead, and `--apply`
  deletes whatever the target has that our copy lacks without failing anything.
  **The procedure that catches this is symbol-level, not line-level.** Compare the two files'
  top-level `def`/assignment sets with `ast`, port what only the target has, then re-diff --
  a second difference can stay invisible until the first is ported and the residue is small
  enough to read.
  Two features of `validate_examples.py` exist for the domain repos and look marginal here.
  `_SCHEMA_CACHE` is a memo in `load_schema` on the loaded schema, keyed `(path, live)`:
  `resolve_file()` re-expands every external file from scratch, with no memo, so `--live` cost
  grows combinatorially with the graph's breadth. Here it saves seconds; in geochem it is the
  difference between finishing and not, so do not read a modest
  local number as the feature being marginal. Sharing one dict is safe only because
  nothing mutates a loaded schema; a caller that starts mutating one must copy, and the symptom
  would be a verdict that depends on validation ORDER, which no gate here would catch.
  `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` in `main()` is the **output
  half of the cp1252 trap** below: two `niaidDataset` examples carry characters cp1252 cannot
  encode, so without it a failure message quoting one would raise `UnicodeEncodeError` and the
  gate would die with a traceback -- which reads as a broken tool, not a bad example.

- **`generate_shacl_shapes.py` is not in this repo's `tools/`** — it is
  `CDIF/validation/ShaclValidation/generate_shacl_shapes.py` (note: not `validation/tools/`, where
  everything else lives) and it reads the `rules.shacl` files here. Its output must not depend on
  your checkout's line endings: a Windows working copy can have CRLF in `rules.shacl` files
  (`core.autocrlf=true` overriding the repo's own `* text=auto eol=lf`), which puts CR *inside* the
  SPARQL string literals of `sh:select`, and rdflib keeps those CRs in the literal **value**
  and re-emits them escaped. The tool normalizes CR on read and writes LF. In a diff such a
  difference looks like line-ending noise; `cat -A` is what distinguishes a real CR (`^M`) from the
  two-character escape rdflib writes. Every committed `rules.shacl` blob is pure LF. Before
  trusting a regenerated bundle, check the per-file diff is single digits, not three.

- **A `rules.shacl` travels the `$ref` graph, so a rule's HOME decides which bundles can enforce
  it, and a rule in the wrong home reports nothing while looking healthy.**
  `cdifManifest` refs `cdifTabularData` while `cdifDataDescription` refs `cdifTabularTextDataSet`,
  so a rule in `cdifTabularData/rules.shacl` never enters a data-description bundle. The presence
  constraint on `cdif:hasPhysicalMapping` therefore lives in `cdifPhysicalMapping/rules.shacl`, the
  one `rules.shacl` both paths reach, and the delimited-xor-fixed-width rule (`tabularDataShape`)
  in `cdifTabularTextDataSet`, which `cdifTabularData` composes. One copy of each, not two:
  `cdifComplete` composes both modules, so with a duplicate one node would report the same
  violation twice.

- **A length floor is not a vocabulary check, and one `sh:message` cannot serve two constraints.**
  Several rules follow from this, all about names, labels and vocabulary values.

  **Floors.** `sh:minLength` on a name, label or vocabulary string is 1 everywhere (1 still
  rejects `""`). Canonical values are short: `Ka` IS the name of the K-alpha line, `pH` and `He`
  are complete names, `Li` and `Ng` are surnames, `DOI` and `ARK` are scheme names. A higher floor
  is a SHACL-only invention the JSON Schema does not share, and a vocabulary constraint belongs in
  an `sh:in`. **This repo's corpus cannot catch a floor that is too high** — its examples carry no
  such short values — so the domain repos are where it surfaces. `cdifd:name3Property` is the
  deliberate exception: `sh:Warning`, asking *"is this name useful?"*, advisory by design -- leave
  it.

  **Messages.** Treat one `sh:message` above both a `minCount` and a value constraint as a defect
  on sight: the message can only describe one of them, and it will describe the wrong one for
  every record that trips the other (a value that IS provided reports as a missing property).
  Presence and value are separate property shapes. Inside a NODE-level `sh:or` the split is not
  available: SHACL reports the node shape's own message for an `sh:or` failure, with an empty
  `sh:resultPath` and `sh:value` equal to the focus node, whatever the branches say. So the
  message there has to be TRUE of every way the `or` can fail — it names the non-empty
  requirement, not only the missing property. Restructuring such a NodeShape is the only way to
  get `sh:resultPath` populated.

  **Shared shape URIs.** A shape URI declared in more than one `rules.shacl` with DIFFERING
  definitions is a defect. SHACL has no override: the published bundle is a naive union, so the
  one URI carries every file's constraints and targets — a CONJUNCTION, stricter than any file
  intended — while `validate_shacl.py`'s `merge_shapes_dedup` instead picks ONE definition by
  precedence. Byte-identical copies are harmless, and a few are deliberate (`cdifd:termLabelProperty`,
  `cdifd:metadataProfileProperty` in `cdifCore` and `cdifCatalogRecord`, the checksum shapes in
  `dataDownload` and `cdifManifest`, the DefinedTerm value shapes in `agentInRole` and
  `spatialExtent`): change every copy together or rename one.
  **`validate_examples.py` parses each `rules.shacl` into its OWN graph**, so a cross-file URI
  collision is structurally invisible to the local gate and visible only in an emitted bundle --
  which is what a consumer actually gets.

  **Three DefinedTerm shapes, on purpose.** `cdifd:CDIFDefinedTermShape` (`definedTerm`) has a
  scoped `sh:SPARQLTarget` and a 3-branch `sh:or` that includes `schema:termCode`;
  `cdifd:agentInRoleDefinedTermShape` and `cdifd:spatialExtentDefinedTermShape` use
  `sh:targetClass schema:DefinedTerm` and a 2-branch `sh:or`. **Do not consolidate onto
  `definedTerm`'s copy**: its SPARQL VALUES list does not include `schema:roleName`, where
  `agentInRole`'s DefinedTerms sit, nor `schema:alternateName`, where `spatialExtent`'s do, and
  widening that list to cover every consumer is the same unmaintainable move as a type-list
  target. The name shapes are likewise three: `cdifd:nameProperty` (`cdifCore`),
  `cdifd:organizationNameProperty` and `cdifd:personNameProperty`.

  **A composite does not restate the profile pins.** Every URI a composite's records must declare
  is pinned by the composed module's own `cdifd:CDIF<Profile>ConformsToShape`, which lives in that
  module's `rules.shacl` and so travels with the `$ref` graph, plus `core` from the generic
  `cdifd:metadataProfileProperty`. `xasDocument` gets its whole set purely by composition, which
  is the mechanism working as intended and worth copying rather than re-pinning.

  **Two loader details.** `gather_rule_files` gates on the literal string `"sh:NodeShape"`, so a
  `rules.shacl` holding property shapes and no node shape is never loaded. And **`sh:severity`
  inside an `sh:sparql` constraint is not a SHACL term and is ignored** -- put it on the node
  shape, or the result reports as a Violation whatever it says.

  **Testing a shape change.** A harness that builds a node the shape cannot select reports clean
  on BOTH sides and reads as a passing rule. Include an `absent` case: where the property shape
  carries `sh:minCount 1`, absent MUST be flagged, so a clean `absent` means the target never
  matched and every other verdict in that row is void. Build both sides from one emitted bundle,
  editing the RDF for the "before" side, so that a second shape on the same path is not moved by a
  textual substitution. `cdi:` is
  `http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/`, not a `w3id.org` namespace — a guessed
  IRI is the usual reason a test node goes unselected. `generatedBy`'s `prov:used` shape has **no
  `sh:minCount`**: it is advisory about the value's KIND and says nothing about presence.

- **Count the corpus before concluding the records are wrong.** A rule satisfied by a small
  minority of instances is not catching a widespread defect, it is describing a convention nobody
  adopted. An instrument's classification is accepted in `schema:additionalType` or in
  `schema:category`, and the schema declares both: `cdifd:instrumentClassified` is a second
  NodeShape over the same target with an `sh:or` across the two paths -- separate rather than a
  node-level `sh:or` on `cdifd:instrumentNode`, because the `sh:severity` that would need would
  also demote that shape's `sh:Violation` name rule.

- **A type-selected shape over-reaches downward too: `schema:Dataset` catches the files inside a
  zip.** The mirror of the `schema:Action` case above. `cdifd:CDIFDatasetMandatoryShape` selects
  every `schema:Dataset` minus catalog records and minus provenance references. A zip distribution
  may list its components as `schema:hasPart`, each typed `schema:Dataset`, and they are not
  individually accessible, so an identifier, a licence, a `dateModified` and a landing page cannot
  be demanded of them. They are excluded, and the exclusion is scoped to parts of a
  **distribution** rather than to every object of `schema:hasPart`: `hasPart` carries several
  meanings here, and a member dataset of a collection IS an independently documented resource.
  The test that distinguishes narrowing from disabling is the same bare node in two positions --
  as `hasPart` of the collection it must still raise, as `hasPart` of the distribution it must
  not.
  **"Inside a bundle" is not one step.** The test is `?bundle schema:hasPart+ ?this` with
  `?bundle` a `schema:distribution` value or a `schema:DataDownload`, in the eight targets that
  select datasets or parts: cdifCore, cdifManifest (3), cdifComplete, cdifProvenance,
  CoreDiscovery and cdifAccess. A one-step test reads a Dataset-typed file in an archive *inside*
  the archive as a collection member or a documented dataset, which the JSON Schema does not.
  **Collection members are a different case and are checked at every depth on purpose**, by the
  Manifest schema (`resourcePartItem` recurses) and by `CDIFCollectionMemberShape` alike.

  **`schema:hasPart` is cdifManifest's alone.** cdifCore neither
  declares nor checks it, on the dataset or on a download, and a record that carries one without
  using the Manifest profile is not invalid: the property is ignored. So the requirement that a
  download typed `schema:Collection` list its files sits on cdifManifest's `$defs/DataDownload`
  (not in `dataDownload/schema.yaml`, which cdifCore `$ref`s), and
  `CDIFCollectionDownloadHasPartShape` and `CDIFCollectionMemberShape` are in
  `cdifManifest/rules.shacl`. The member shape's property shapes are written out inline,
  because cdifManifest does not compose cdifCore and a
  `rules.shacl` may not name a shape another file defines; the inline copy has no creator
  *value* checks, since the Manifest schema does not declare `schema:creator`
  on a part. **What cdifCore keeps are the exclusions**, and they are what "ignored" means in
  SHACL: `CDIFDatasetMandatoryShape` still has to say that a member, or a file in a bundle, is not
  the documented dataset, or its type-selected target claims them. Do not delete those filters as
  leftovers. Also in cdifCore: a download typed `schema:Collection` may omit `schema:contentUrl`,
  and the dataset then owes a `schema:url`. That is the bundle marker, not its contents.
  **A record that carries `schema:hasPart` is to be tested against cdifManifest by the
  conformance test, whatever it declares.** Here that is the presence rule in
  `cdifManifest/conformance.json` plus `CDIFManifestConformsToShape`. `ConformanceValidate` in
  `CDIF/validation` validates declared profiles only; check that repo's log for whether it tests a
  detected-but-undeclared manifest rather than trusting this sentence.

- **`deep_merge` decides what a composite enforces.** `_deep_merge_inner`, with
  `in_properties=True`, **replaces** the base property definition outright whenever the overlay
  "looks complete" (carries `type`, `oneOf`, `anyOf`, `allOf` or `$ref`). Replacing is right when
  the two state different *shapes* -- `cdifCore`'s `schema:distribution` is an `anyOf` and a
  domain profile's is a `oneOf`, and combining those produces a schema nothing satisfies. It is
  wrong when they state the same shape from different angles, so two rules sit beside it.
  **Plain object schemas merge instead of choosing** (`_is_plain_object_schema`: `type: object`
  with `properties` and no `oneOf`/`anyOf`/`allOf`/`$ref`/`not`/`if`/`then`/`else`); `required` is
  a union in every merge. And **a `contains` survives a replacement** (`_contains_entries`),
  because it is a separate constraint rather than part of the shape. These are what carry every
  module's `@context` pins — including the `schema` = `http://schema.org/` pin — and each
  module's catalog-record `contains` into a composite, which would otherwise keep only the last
  module merged.
  **A block added in parallel keeps the old output until someone regenerates it, and only
  `main` checks.** A pull request regenerates only the reverse-`$ref` closure of its own change
  set, so a block that landed from another branch is not regenerated by a PR that changes the
  resolver. The unconditional `--all` on push to `main` is what catches this. After merging
  anything that changes the resolver, run `--all` against `main` itself rather than trusting the
  PR.
  **The check for any of this is a wrong-value instance, not a grep.** Validate
  `{"@context": {"<pfx>": "urn:wrong"}}` and look for a `const` error whose path ends
  `@context/<pfx>`, descending into `error.context` -- most class targets here are `anyOf`, so the
  real error is never the top-level one. A constraint that does not survive the merge reports
  nothing and reads exactly like a constraint that passes.

- **The viewer's gallery rots silently, and a declared profile can be attributed to the wrong
  module.** `SAMPLES` in `tools/cdif_viewer_app.py` points some entries at files in other
  repositories (the converters are in `Cross-Domain-Interoperability-Framework/converters`), and a
  remote sample is deliberately not fetched at boot, so a moved file says nothing until someone
  clicks it. `load_modules` maps a conformance URI to the first module the sorted directory scan
  reaches that pins it, and `cdifDataStructure/schema.yaml` pins the `manifest` URI as well as
  `data_structure`, so check which module a `manifest` record is rendered and validated as before
  trusting the label. Validation results render in two places: `render_violations` at the top of
  the page and `render_advisories` at the foot, so that a finding that needs acting on is not
  buried among recommendations.

- **A tool nobody runs in CI rots in platform-specific ways, and a summary line can hide it.**
  Read files with an explicit `encoding="utf-8"`. A bare `open()` uses the platform default:
  cp1252 on Windows, which has no mapping for `0x81` or `0x9d`, and two
  `niaidProperties/niaidDataset` examples carry those bytes. `validate_examples.py` counts a read
  failure as an **error**, not a **failure**, so **read the error count, not just the failure
  count.** Linux CI defaults to UTF-8, so this can only surface locally -- the
  inverse of the filename-case trap above: a green CI run does not speak for a contributor's local
  gate.

- **`generate_property_tree2.py` writes the `*_properties.xlsx` workbooks, one per profile block,
  and nothing in CI covers it.**

  **Targets.** They are discovered by scanning both profile families for `resolvedSchema.json`,
  and the workbook by globbing `*_properties.xlsx` -- **never** `<dirname>_properties.xlsx`,
  because the names in the tree do not follow that pattern (`CDIFDiscovery_properties.xlsx` and
  `CDIFDataDescriptionProfile_properties.xlsx` under `cdifCompositeProfile`), and a name-derived
  path misses both and creates a duplicate beside them. Do not reinstate a hardcoded table. The
  glob raises rather than guess if a directory holds two matches, and it spares any
  hand-maintained sibling whose name does not end `_properties.xlsx`. Count the workbooks in the
  tree rather than reading a number here.

  **The walker.** `resolve_schema.py` resolves EXTERNAL refs into `$defs` and leaves the internal
  ones, so the walker has to do more than read `type`: `deref()` follows internal `$ref`s;
  `expand_union()` splices a nested `anyOf` and deduplicates the members; `merge_allof()` is a
  **display-only** shallow merge that takes the first member to supply a keyword and never
  intersects two unions (`resolve_schema.py` owns real `allOf` composition). `resolve_node` treats
  a node with `properties` and no `type` as an object, which a refinement module such as
  `cdifAccess` needs. `collect_root_properties` walks every root applicator (`ROOT_APPLICATORS`),
  with a depth budget of its own (`APPLICATOR_DEPTH`): a module can declare its properties outside
  `properties` -- `cdifDataStructure` declares only `@context` there, and everything else under
  its root `if`/`then`/`else` or in `$defs` -- and in a composite `deep_merge` lands a module's
  slice inside the root `allOf`. A refinement is distributed into every arm of a union, because
  `emit_property` reads `anyOf`/`oneOf` in preference to `properties`, so a refinement merged only
  into `properties` renders nowhere (`cdif:isStructuredBy` is a refinement of a
  `schema:distribution` that `cdifCore` already put at the root). `contains_pin` reads the
  **sealed-reference** shape (`contains.properties.@id.const`) as well as a direct const, which is
  how the catalog record's `dcat:CatalogRecord` marker is shown. A typed object's `@type` is never
  emitted as a property row -- the pin goes in the parent row's options column -- so
  `type_option_label` names the other permitted `@type` tokens there.

  **The recursion guard keys on the SHAPE.** One accumulating `ExpandedShapes` set is shared per
  root property, so a shared shape is expanded once and later sites emit `(see <type> above)`
  (`elision_row`) — a silent return would make an elision indistinguishable from an absence. The
  key is `(type token, sha1 of the properties that would be emitted below it)`, not the `@type`
  token alone: `schema:temporalCoverage` is a union of three arms that all pin
  `time:ProperInterval` and carry different properties, and a token key elides two of them behind
  a pointer to an arm that does not contain their content. Sharing across the whole sheet instead
  of per root property makes the output depend on property order. Depth truncation is strictly
  worse than sharing: more rows and fewer distinct ones. Pointers always resolve upward, and a
  shape is claimed only where children are really emitted, so a depth-truncated site cannot claim
  one.

  **Checking the output.** A thin sheet reads as a small block rather than a broken walker, and a
  row count reads as success. The checks that mean something: no `unknown` cells; a label-level
  comparison against earlier output -- is any label present before now absent from the sheet
  entirely? -- with each unmatched label checked against the schema before it is written off as
  stale; and the blocks a change should NOT touch staying byte-identical. Attribute a row count to
  a property before naming a cause for it.

  **The round trip loses non-cell content.** `add_sheet_to_existing` loads from an in-memory copy
  (a temp file cannot be removed on Windows while openpyxl holds the archive open) and round-trips
  the **whole** workbook through openpyxl. Cell content is unaffected. But the tool's
  delete-then-recreate of a sheet **deletes that sheet's drawing outright** (and the recreated
  sheet moves to the end of the sheet order), while a drawing on an **untouched** sheet can
  survive with **only its first text run** -- a truncated legend reads as an intact one. So the
  legend ships as cells on the `notes` sheet. The hand-made per-type sheets inside some workbooks
  are left alone, and the `notes` sheet lists them as unverified. Before pointing this tool at a
  workbook someone has formatted, check `xl/drawings/`, `xl/media/` and `xl/charts/` in the zip --
  `openpyxl.load_workbook` will not tell you, and a diff of cell values will not either.

  **The `notes` sheet churns by design, so a regeneration diff is not evidence of a schema
  change.** `propertyTree_2` is byte-stable across `PYTHONHASHSEED` values; on the `notes` sheet
  `Generated (UTC)` moves on every run, and `Repository HEAD at generation` and `Generator commit`
  move across commits. So re-running the tool always produces a diff in every workbook even when
  no schema changed. **Do not regenerate to "check for drift"** -- that is what re-reading the
  `notes` sheet is for.

- **The JSON Forms schema hoists shared shapes into `$defs`; it does not have to be
  self-contained.** `inline_refs_and_merge_allof` resolves every `$ref`, which
  gives one copy per **use site**, so a shared shape is re-emitted everywhere it appears —
  `xasDocument` is about 60 MB that way, nearly all of it under `schema:distribution`, whose
  `items` carry `cdif:isStructuredBy` at three positions. `hoist_shared_subtrees` puts each
  repeated shape in `$defs` once (about 0.3 MB). The renderers resolve internal `$ref`s, and the
  converter keeps recursive `$defs` as named `$refs` anyway, because inlining them cannot
  terminate.
  **The check that hoisting is lossless is re-expansion, not a size number** — expand the hoisted
  refs and compare to the pre-hoist tree. A size win plus a green gate
  proves nothing here, because `validate_examples.py` never reads the form schema.

- **A uischema scope that does not resolve from the schema root is almost certainly fine — do not
  "fix" it.** Every such scope sits inside an `options.detail`. A detail renderer resolves its
  inner scopes against the ARRAY ITEM, so `#/properties/schema:affiliation/properties/schema:name`
  inside the creator array's detail means `creator/items/properties/schema:affiliation/...`, which
  exists. Deleting them would remove working controls (the affiliation and role fields, the bounding
  box, `schema:contentUrl` / `schema:encodingFormat` / `dcterms:conformsTo` on the distribution
  detail). **That re-basing is also the subtle half of the hoisting above.** Protecting the literal
  scope path is not enough: the `items` beneath a detail-bearing array must stay inline too, or a
  detail renderer has to resolve a `$ref` there. A root-only scope check cannot see that.

- **`convert_for_jsonforms.py` output must be reproducible.** `check-jsonforms-reproducible.yml`
  regenerates the form schemas three times under different `PYTHONHASHSEED` values and compares.
  Iterating a `set` directly (`_recursive_def_names` returns one) orders output by set-iteration
  order, which varies between processes under hash randomization, so sort it. Nondeterminism
  presents as *drift* — regenerating against an unchanged tree moves thousands of lines — and the
  tell is that insertions equal deletions.
  **Run the generator twice and compare before concluding a diff means anything.**

- **A `Building blocks postprocessing` commit rewrites on the order of 190k lines per push and
  about 97% of it is reordering. Do not read one as a change.** The shape is always the same:
  500-1100 files, insertions within a hundred of deletions, and it happens even when no file under
  `_sources` changed.
  **Semantically the output is equivalent apart from build provenance**, and establishing that
  takes three passes, because the obvious test fails for an uninteresting reason. `build/bblocks.ttl`
  is **not** `rdflib.compare.isomorphic` across two runs: the per-block `modified` dates and
  `hasVersion git:<sha>` differ, and after dropping those predicates a `prov:Activity` for the
  build run remains, carrying `startedAtTime`, `endedAtTime` and `used`, whose subject is hashed
  per run, so the differing subjects are URIs that isomorphism cannot reconcile. Only after
  excluding those is the rest identical. The remainder of the diff is blank-node serialization
  order -- the same values under `schema1:additionalProperty` emitted in a different sequence,
  which also propagates into the generated `index.md` files that embed Turtle and into
  `build/tests/report.json` and `report.html`.
  **The fix is not available here.** The ordering comes from rdflib's Turtle serializer inside
  `opengeospatial/bblocks-postprocess`, which this repo calls as
  `validate-and-process.yml@master` -- the same position as the `Add & Commit` race above,
  and the same conclusion: it belongs upstream. The structural option is the one named for
  that race, stopping the push of `build/` to `main` (`deploy.mode` `artifact` or `branch`) -- but
  it relocates `build/`, which the release sync and the viewer deploy read from `main`.
  **Two things this makes harder.** A real change to
  `build/tests/` is unreadable inside the noise. And `build/register.json`
  oscillates by one line per block on every push -- the postprocessor regenerates it without the
  `resolvedSchema` URLs and `augment_register.py` re-injects them -- which is by design and
  documented in `agents.md`, so that net line count on a postprocessing commit is normal and
  not a sign of anything.

- **`cdi:` is bound to DDI-CDI 1.1, and that namespace does not resolve.**
  `http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/` returns 404 (the DDI site
  publishes the 1.0 RDF files only), so an IRI check or a fetch of it is not a defect here. The
  binding is 1.1 because the Data Structure profile uses 1.1 changes. Three things stay on
  1.0 deliberately: `archive/ddiProperties` (reference-only transcriptions), the `bblock.json` `link`s to the
  1.0 specification page, and `tools/rename_cdif_properties.py`, which must keep recognising the 1.0 IRIs
  that old records spell out in full. The binding lives in `context/cdif-context-2.0.jsonld`, the nine
  module pins, each block's `context.jsonld`, `rules.shacl` and examples; `check_context_pins.py` guards
  the table.

## Traps — other CDIF repos

These cost real time too, but none of them is actionable from this working directory. They are the
ones that bite when a change here reaches `CDIF/validation`, the `profile-*` / `doc-*` release
repos, `w3id.org`, `cdifbook`, `cdifnexmetadata` or the `cdif-umlmodel` mirror.

- **Whether a `conformsTo` is *correct* is checked in `CDIF/validation`, not here.**
  `detect_conformance` derives conformance from content; `ConformanceValidate` and
  `FrameAndValidate -v` compare it against what the record declares and **fail an
  over-claim**. Only the six detectable profiles are compared, and both halves are read
  from the source document — framing drops evidence below `schema:distribution`.
- **A name is `schema:name`, one plain string, and every emitter of it is downstream.** It
  applies to RepresentedVariable, UnitType, DescriptorVariable, MeasureComponent and
  DimensionGroup; `agents.md` (*Names, labels and vocabulary values*) has the rule. A record that
  still carries `cdif:name` does not fail loudly: the classes are open, so `cdif:name` on a
  RepresentedVariable passes the schema and only draws a SHACL Warning that `schema:name` is
  absent. Only a DescriptorVariable, where the name is required, fails. The emitters and framers to
  check: `FrameAndValidate.py` in `CDIF/validation` (`ARRAY_PROPERTIES` and
  `STRUCTURE_ARRAY_KEYS`), `cdifnexmetadata/emit.py`,
  `converters/DDI-CDI/extract_represented_variables.py`,
  `converters/croissant/ConvertToCroissant.py`, the release repos' examples and `XAS-CDIF`.

  **Several vocabulary properties and two others are array-only, and that does fail loudly.** `schema:serviceType` (webAPI and cdifOpenApi), `oa:motivatedBy`, `schema:statType`, `schema:alternateName` on a Person or Organization, `schema:encodingFormat` on a `linkRole` target and an OpenAPI media type, and `schema:license` / `schema:conditionsOfAccess` on a codelist or concept scheme reject a bare value; `schema:unitCode` rejects an `@id` reference. `dqv:isMeasurementOf` is not one of them: a quality measurement reports one measure, paired with its one `dqv:value`, so it takes a single value. **JSON-LD compaction turns a one-item array back into a scalar**, so each of these names needs an entry in `ARRAY_PROPERTIES` in `CDIF/validation`'s `FrameAndValidate.py` or every framed record with one value fails a schema it satisfies. The list is in `agents.md` under *Names, labels and vocabulary values*.
- **Renaming a property breaks emitters, not just schemas.** A rename reaches the release SHACL
  the day it ships, and a downstream writer that still emits the old key then fails a rule that
  did not exist that morning — while its own test suite stays green if a test asserts the old
  key. Downstream *writers* are as exposed
  as downstream *readers*; check `CDIF/cdifnexmetadata` and the converters (the `converters`
  repo) alongside the profile repos.

- **Release repos: `main` is the current release, and it is protected.** Each
  `profile-*` / `doc-*` repo serves GitHub Pages from `main`, work happens on an `updates`
  branch, and `main` only advances by pull request (PR required, `enforce_admins: true` — with
  admins excluded the protection is decorative, since an admin just pushes past it). So the
  **merge is the release**: Pages republishes at merge time, before the tag exists. Local clones
  are on `updates`, and `tools/sync_release_repos.py --apply` writes into whichever branch is
  checked out — check first.
  There are **14 sync targets** -- count `REPOS` in `sync_release_repos.py`
  rather than trusting a number here. They are 13 `profile-*` / `doc-*`
  clones **plus `XAS-CDIF/release`**, which is easy to miss because it is not named like the others,
  lives in a subdirectory, and sits in a different GitHub org (`CDIF-4-XAS/XAS-CDIF`, not
  `Cross-Domain-Interoperability-Framework`). Its `origin` also carries **two pushurls** -- the
  `smrgeoinfo` fork and upstream -- so one `git push origin updates` lands in both, by design.
  Three are exceptions:
  - **`profile-access`** is a draft, published as `profile-access-draft` while the local clone is
    `profile-access`, so the name is load-bearing and `sync_release_repos.py` says so in a comment.
  - **`profile-provenance` is ALSO published under a `-draft` name** --
    `profile-provenance-draft`. It is in review and untagged, and Pages publishes from its `main`,
    which makes a push there release-affecting even though the repo is unreleased.
  - **`profile-niaid`**: work belongs on `updates` like the rest, whichever branch the clone has
    checked out.
  A clone's local `main` is routinely stale, which a fetch makes visible and which is **not**
  drift. Check `rev-list --count` both ways, and `merge-base --is-ancestor`, before concluding
  anything diverged.

- **A versioned conformance URI points at Pages only while that version is current.** Pages
  serves `main`, and `main` is always the newest release — so when a newer minor version ships,
  the outgoing version's `w3id` rules must be repointed to its release tag. Miss it and
  the old version's schema URI silently serves the new one: no build fails, because the newer
  schema is a perfectly valid schema. `raw.githubusercontent.com` serves `text/plain`, which is
  harmless for every consumer CDIF has (the JSON Schema and SHACL loaders name the format rather
  than sniffing, and records carry an inline `@context`) — so **do not "fix" a tag-pointing rule
  back to Pages**.
  Rules live in a fork of `perma-id/w3id.org` and reach production by PR on that project's
  schedule. **Upstream keeps every rule directory under `ids/`**, so a PR must
  target `ids/cdif/`; a fork that has not synced still shows a top-level `cdif/`, and a
  PR against that path re-creates a directory upstream deleted while leaving the live rules
  untouched. The checklist is in `w3id.org/ids/cdif/CLAUDE.md` and the guard is
  `validation/tools/check_w3id_redirects.py` (weekly workflow). Two details that are easy to
  get wrong: repoint to the **last** patch tag of the outgoing series (`v1.1.1`, not `v1.1.0`
  — the first one archives a spec nobody shipped), and a *patch* release requires no
  `.htaccess` edit at all, because every release-repo rule targets a Pages base and Pages
  serves `main`.

- **The CDIF book pins its artifact links to release tags, so every patch release leaves them a
  version behind.** Pinning is deliberate — a reader gets the spec the prose was written
  against — and it is why the pins need a guard: a stale tag does not 404, it serves a
  correct-looking page for a superseded release, and the book's own build cannot notice
  because every link still resolves. `check_w3id_redirects.py` also scans cdifbook's source
  tarball (every tracked file, so a link in a new chapter is covered the day it lands) and
  reports `STALE`, or `MIXED` when a sweep was only partly applied.

- **An `@id` that is not a usable IRI silently deletes the triple, and the JSON Schema gate
  cannot see it.** Galaxy writes RO-Crate `@id`s
  containing spaces and pipes (`#input-Sn Foil`, `output-plot_collection|0_flat`); a JSON-LD
  parser cannot resolve those, so it drops the node **and the incoming triple with it**, and an
  activity that does name its inputs looks like one naming none. The loss happens *after* the JSON
  Schema gate, during RDF expansion, so a corpus can pass the schema and fail conformance --
  the same split as `validate_examples.py` vs `FrameAndValidate`, one layer down. Percent-encode,
  and encode definitions and references alike: doing one side breaks the join instead. The check
  that catches it is graph-level -- parse the example and compare the triple count for a property
  against the number of keys in the JSON; equal counts are the invariant.

- **An over-claimed profile is not always a wrong declaration.** `detect_conformance` declares a
  class iff presence AND its content SHACL raises no Violation, so a *content* defect reports as
  `DECLARED BUT NOT DETECTED: <profile>` -- the identical message a genuinely false claim gives.
  Run the detection with `verbose=True` and read which half failed before
  touching a `conformsTo` -- `presence False` is a declaration problem, `presence True` then
  `-> N SHACL violation(s)` is a content problem, and "fixing" the declaration there deletes a
  true claim to silence a real defect. In the Galaxy converters the activity that generated a
  dataset is the crate's `CreateAction` (the root's `mentions` names it), not the `OrganizeAction`
  ("Run of Galaxy workflow engine"). **Do not satisfy the `prov:used` rule by giving the engine
  run a `prov:used`**; it has no `object` and no `result` to map, so the only available value is
  its own `schema:instrument` restated as an input.

- **`raw.githubusercontent.com` is Fastly-cached, so a consumer's drift check can fail on content
  that is already correct.** The `check-frameandvalidate` workflow in each release repo curls the
  normative `FrameAndValidate.py` from `validation/main` over raw, and a stale POP can serve the
  superseded blob for minutes after a push. **Push `validation` BEFORE the repos that are synced
  from it**, or every consumer goes red for a cache window; and when it does go red, diff the
  bodies before touching anything, because the error message names hand-editing as the cause.

- **`cdif-umlmodel/tools/` is a MIRROR, and it pulls itself.** The directory is not a release
  repo: it holds a copy of the `CDIF/validation` instance-validation tools, owned by
  `validation/tools/sync_mirror_tools.sh`, which copies `FrameAndValidate.py` **verbatim** along
  with the three framed-tree schemas, the frame, the context, `ConformanceValidate`,
  `detect_conformance`, the local conformance map and the SHACL shape sets.
  Both repos are public, so `cdif-umlmodel/.github/workflows/sync-tools-from-validation.yml` checks
  `validation` out unauthenticated and pushes to its own repo with the built-in `GITHUB_TOKEN`
  (`permissions: contents: write`). **Do not reinstate a push-based workflow in `validation`**:
  that direction needs a PAT, and a workflow whose guard finds the secret unset skips every later
  step and concludes `success`, so an unmaintained mirror says nothing.
  `tools/sync_mirror_tools.sh` owns the file list, lives beside the files it
  mirrors, and is runnable by hand
  (`bash tools/sync_mirror_tools.sh . ../cdif-umlmodel/tools`) when you do not want to wait for
  the daily schedule; `workflow_dispatch` does the same from the Actions tab.
  **A no-op run cannot distinguish a working push from a broken one.** To verify the sync, delete
  a mirrored file and check that the next run restores it, names it in the log and pushes.

- **`sync_frameandvalidate.py` must not claim the mirror.** It discovers any repo with a copy of
  `FrameAndValidate.py` one level down **that carries the GENERATED banner**
  (`_is_generated_copy`). The mirror's verbatim copy carries the NORMATIVE banner, so
  `discover_targets` does not find that repo at all. `DEFAULT_SKIP` in
  `sync_frameandvalidate.py` is kept as belt-and-braces, because the structural exclusion only
  holds while the mirror is current — a mirror still carrying an old GENERATED banner gets claimed
  back on the next run.

- **A mirror holds several schemas, so the schema is chosen by declared conformance.** A release
  repo ships one schema so `FrameAndValidate._auto_default` resolves it; a mirror ships three
  (discovery, data_description, complete) and `_auto_default` correctly refuses to guess.
  `conformance-schema-map.json` states which schema serves which profile, and declared
  conformance selects one, most-inclusive first
  (`complete` > `data_description` > `discovery`) — a complete record checked against the discovery
  schema **passes while validating a fraction of itself**. Two details: the map's own
  filename matches the `*schema*.json` glob, so `NOT_A_SCHEMA` excludes it; and records
  declare the **composite** BB URI, never a `complete/<version>` URI, so the map carries that URI.

- **The release repos' CI workflow is a deployed copy of a template, and the template is not where
  you would look.** `check-frameandvalidate.yml` lives in each release repo under
  `.github/workflows/`, but its source is `validation/tools/templates/check-frameandvalidate.yml`
  -- under `tools/`, not a top-level `templates/` -- and `sync_frameandvalidate.py --with-ci`
  redeploys it. **Editing the deployed copies without the template gets silently reverted
  by the next `--with-ci`.** **The CI-template set and the sync-target set are different sizes**
  -- `profile-access`, `profile-niaid` and `XAS-CDIF` do not carry the workflow -- so neither
  count substitutes for the other, and both are worth counting rather than reading off this file.
  After any such edit, check the copies
  are still byte-identical to the template (`diff` each). Two other things:
  `validation/node_modules/` has its own vendored workflows
  (gitignored -- leave them), and a workflow edited into invalid YAML does not fail, it silently
  stops running, so re-parse every file you touch.

- **`gh workflow run` dispatches against the DEFAULT branch, and the release repos work on
  `updates`.** So a bare `gh workflow run check-frameandvalidate.yml` in a `profile-*` / `doc-*`
  repo checks `main` -- the *previous* release -- against the current normative source, and
  correctly reports drift that does not exist on the branch you are working on. Pass
  `--ref updates`. The check cannot go red on
  its own there, because it only triggers on a push touching `FrameAndValidate.py` and `main` only
  receives one at release time -- but a manual dispatch without `--ref` will mislead you into
  "fixing" a branch that is already correct.

- **A README that names a workflow which no longer exists is worse than one that names none**: it
  tells a reader something is handled when it is not. When you delete or move a workflow, grep
  the `*.md` in that repo for its filename.
