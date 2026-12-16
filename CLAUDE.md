# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Read first

**`agents.md` (~1700 lines) is the authoritative reference** — repository structure, every tool's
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
python tools/resolve_schema.py --all      # -> resolvedSchema.json (78 blocks, ~5 s)
python tools/regenerate_schema_json.py    # -> *Schema.json (78 blocks, <1 s)
```

Locally, `--all` is still the honest thing to run before a commit. To regenerate only what your
edit can reach — what CI now does on a pull request — ask which blocks those are:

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

**`cdif:` terms are minted and defined nowhere.** Measured 2026-09-28: `https://w3id.org/cdif/`
returns 200 only because it redirects to the book, while `https://w3id.org/cdif/Key` returns 404 —
no `model` block, no `ontology.ttl`. The inventory stood at 47 terms (8 classes, 39 properties)
that day and at **59 (8 classes, 51 properties) on 2026-10-28**, 15 of them with no definition from
any source — the ODRL/access work is most of the growth.
`audit_cdif_vocabulary.py` produces the annotatable inventory an ontology would be written from,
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
finding; the second number is the useful one. It was driven to **0 findings on 2026-09-27** (from
108) and has drifted back to **9 on 2026-10-28** — 8 `cardinality`, 1 `divergence`. Four are one
`schema:email` choice-cardinality phrasing repeated across `doc-corediscovery`,
`doc-discoverydatadescription`, `doc-discoverydatadescriptionstructure` and `profile-core`; four
are new in the draft `profile-access` guide; the last is a `schema:conditionsOfAccess` description
that is 405 chars in `profile-access` and 111 in `profile-codelist`. None is a schema defect.
`ig_audit.json`, `ig_audit.md` and `ig_audit.*.json` are gitignored.

A mismatch tells you the guide and the schema disagree, **not which is wrong.** Three of the
cardinality findings settled in that pass were fixed on the *schema* side.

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
Since 2026-09-28 a pull request regenerates only the reverse-`$ref` closure of its change set
(`tools/affected_blocks.py`) — 4 blocks and 4.5 s for a `xasFacility` edit, against what was then
~11 min. **That cost rationale has since collapsed and the split survives on a different one:** two
2026-10-06 fixes (the `$defs` cycle graph, #46, and the parse cache, #47) took `--all` here to ~5 s,
so incremental PR regeneration now saves nothing worth having. Keep it anyway — it is harmless, and
the domain repos run the same workflow over corpora where `--all` is still minutes. It is
sound because a block's output depends only on its own `$ref` closure, which is a property of
`resolve_schema.py` that was measured rather than assumed, and could stop being true. **The
unconditional `--all` on push to `main` is what would catch that, so do not make `main`
incremental as well** — and note what a green incremental run does *not* claim: a stale artifact in
a block the change set cannot reach was never regenerated on that run. The saving also varies
hugely with position in the graph (`xasFacility` 4% of `--all`, `skosConcept` 65%), so a hub edit
buys almost nothing. `regenerate_schema_json.py` stays full everywhere: 78 blocks in under a second.

**Building block trees** under `_sources/`, 78 blocks as of 2026-10-28: `schemaorgProperties/` (19),
`cdifDataType/` (22), `odrlProperties/` (8), `provProperties/` (3), `skosProperties/` (3),
`xasProperties/` (6), `bioschemasProperties/` (1), `qualityProperties/` (2), `profiles/` (14). The
canonical DDI-CDI transcriptions moved to `archive/ddiProperties/` on 2026-10-05 -- reference-only,
`$ref`d by no active schema. Profiles are split in two: `profiles/cdifProfile/` holds the nine
**modules** (each adds one slice: `cdifCore`, `cdifDiscovery`, `cdifProvenance`,
`cdifDataDescription`, `cdifDataStructure`, `cdifManifest`, `cdifAccess`, plus the self-contained
`cdifCodelist` and `cdifConceptScheme`); `profiles/cdifCompositeProfile/` holds the six
**composites**, thin `allOf`s over modules (`CoreDiscovery`, `DiscoveryDataDescription`,
`DiscoveryDataDescriptionStructure`, `cdifComplete`, `cdifNIAID`, `xasDocument`). It said
**five** until 2026-11-12, having missed `cdifNIAID`; that stale count is what sent a tool
hunting for composites that no longer existed, so re-count here when you add one.

**`odrlProperties/` and `cdifAccess` are the newest slice** — ODRL 2.2 access/licence policy, added
in #54 and given SHACL in #56. The eight blocks are `odrlPolicy`, `odrlOffer`, `odrlRule`,
`odrlAction`, `odrlAsset`, `odrlParty`, `odrlConstraint`, `odrlTerms`; `cdifAccess` is the module
that wires them to a Dataset, and it is **the only slice-adding module in no composite** (measured
2026-10-28, re-measured across all six on 2026-11-12 -- no composite `$ref`s it), so there is no `cdifComplete`-style record that exercises it. It ships to `profile-access`, published as
`profile-access-draft`, one of the 14 sync targets (count `REPOS`, not this sentence). Four of the
eight ODRL blocks and `cdifAccess` itself still have no `tests/`.

**Eight workflows, and three of them write to the repo.** `check-schema-drift.yml` (the
regeneration gate, below), `process-bblocks.yml` (the OGC postprocessor; auto-commits `build/` as
"Building blocks postprocessing"), `generate-jsonforms.yml` (auto-commits as "Generate JSON Forms
schemas"), `deploy-viewer.yml` (publishes the record viewer), `check-release-drift.yml` (this
repo's blocks vs the release repos' copies), `check-examples.yml`,
`check-jsonforms-reproducible.yml` (regenerates the form schemas three times under different
`PYTHONHASHSEED` values and compares; added 2026-11-23), `pr-check.yml`. This said **six** and
listed six until that date, having omitted `check-examples.yml` — so count the directory rather
than trusting the sentence.

**The record viewer is a deployed Flask app living in this repo**, not a side script:
`tools/cdif_viewer_app.py` plus `tools/cdif_record_to_html.py`, `requirements-viewer.txt`,
`render.yaml` (Render service) and `htmlViews/`. `python tools/cdif_viewer_app.py` runs it locally;
`agents.md` documents both CLIs. Changing the record→HTML renderer changes a live service.

**Composition rules** (violating these is the usual cause of a confusing validation error):
- **Composites** (`profiles/cdifCompositeProfile/`) are pure `allOf` of module `$ref`s, with no
  inline properties. Measured 2026-09-11 across five, re-measured 2026-11-12 across all six:
  every one is `{type, allOf}` with 0 inline properties, `cdifNIAID` included.
- **Modules** (`profiles/cdifProfile/`) are *not* — every one carries inline properties
  (`cdifCore` 27, `cdifDiscovery` 7), and `cdifCodelist` and `cdifConceptScheme` are fully
  self-contained, with no external `$ref` at all. Those two are building blocks that happen to
  live under `profiles/`. The older blanket claim that "profiles are pure `allOf` of BB `$ref`s"
  describes composites only; do not read it as a rule modules are breaking.
- A BB may therefore reference a module's schema, and two do: `cdifEnumerationDomain` →
  `cdifCodelist`, and (until 2026-09-11) `cdifConceptOrTerm` → `cdifConceptScheme`, now repointed
  at the canonical `skosProperties/skosConcept`. Note that swap **tightened** validation —
  `skosConcept`'s `Concept` requires `skos:definition` and `skos:inScheme`, the profile's
  `cdifConcept` required neither.
- **Two link blocks, with a clean division.** `schemaorgProperties/labeledLink` is **a work at a
  URL** — a licence, a terms-of-service document, a manual; the value *is* the thing pointed at,
  and it optionally carries `dcat:hadRole`/`dcterms:relation`.
  `schemaorgProperties/linkRole` is **a typed relationship to a target** —
  `schema:linkRelationship` names the relation, `schema:target` is a `schema:EntryPoint`. The test
  is whether the relationship carries information: a licence needs no role, a related resource is
  meaningless without one. `cdifDataType/cdifReference` was folded into `labeledLink` on
  2026-09-23 (it added two optional properties and nothing else) and is in `archive/`; `linkRole`
  was inline in `cdifCore` until the same date, which is why `instrument` had defined
  `schema:relatedLink` with a different shape. `ddiProperties` keeps its own canonical
  `dt-Reference` and is not part of this.
- A BB schema is a single node, no `@graph` wrapper. Class targets default to
  `anyOf [inline class, {@id} reference]`, and a reference is **sealed**
  (`additionalProperties: false`, `required: ['@id']`).
- Item-level BBs (a provenance activity, an archive distribution item) need a **wrapper BB** to
  supply the root property — otherwise their constraints land on the root object.

**`cdi:` is for classes, `cdif:` for properties** — every CDIF property is `cdif:` and camelCase,
including those taken from DDI-CDI (D29, D41); class names such as `cdi:InstanceVariable` are
unchanged. `tools/rename_cdif_properties.py` converts old records. **Entries below that were
written before the rename use the old spellings** (`cdi:isStructuredBy`, `cdif:has_PrimaryKey`,
`cdif:isDefinedBy_Variable`); the table in that tool gives the current ones.

**`schema` binds to `http://schema.org/`, not https** — `https://schema.org/Dataset` is a different
IRI that denotes nothing here.

**Domain repos** (`usgin/{dde,ecrr,geochem}BuildingBlocks`) reference this repo's blocks by absolute
`https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/...` URL,
and receive shared tools via `tools/sync_resolve_schema.py`. A rename here silently breaks them —
their refs are resolved over the network at their build time, not ours.

## Traps
- **Nothing here is slow any more, and the advice has flipped twice — measure before you background
  anything.** `resolve_schema.py --all` was ~11 min until 2026-10-06 and is **5.4 s** since #46 and
  #47; `validate_examples.py` was described as ~10 min and ran its 139 examples in **11.6 s** on
  2026-10-28. Both are foreground commands in this repo. The geochem figures are the ones that still
  justify the background habit (242 blocks: ~62 min before those fixes, 5 min 49 s after), and
  `resolve_schema.py` is synced there — so do not carry the 5 s figure into a domain repo.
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
  the red reads as a validation failure.** Measured 2026-11-14. #93 merged at 15:00:18Z and its
  run started 15:00:21; #95 merged at 15:02:38, 2m17s in; at 15:03:03 the run's auto-commit push
  was rejected `! refs/heads/main:refs/heads/main [rejected] (non-fast-forward)`. **Read the step
  list before the diff:** `OGC BB postprocess` -- the authoritative JSON Schema + uplift + SHACL
  pass -- was `success`, and only `Add & Commit` failed, with every publish step after it skipped.
  The `concurrency` group on `process-bblocks.yml` cannot prevent this: it serializes that workflow
  against itself, and the racer is a *merge*, not another run. **It self-heals** -- the second
  merge's own run regenerates `build/` from the newer tree (here `4bf679ebf7`, and `b7244228df` is
  an ancestor of it), so nothing needs re-running; 2 failures in 25 runs, one of them this.
  Nothing is implemented against it, and the options are not equal: the cheapest is to wait for
  the postprocessor to go green before merging the next PR. The step itself belongs to
  `opengeospatial/bblocks-postprocess/.github/workflows/validate-and-process.yml@master`, so a
  retry cannot be added here without replacing that call -- the fix belongs upstream, as
  `git pull --rebase` plus a retry around its push. The structural option is to stop pushing
  `build/` to `main` at all (upstream supports `deploy.mode` `artifact` or `branch`), which is the
  same move `skip-pages: true` already made against the Pages double-deploy race -- but it
  relocates `build/`, which the release sync, the viewer deploy and anything reading `build/` from
  `main` depend on, so it is not a casual change.

- **A generated bundle is emitted from your WORKING TREE, so a stale branch publishes a stale
  version pin — and the dry run blames the release repo.** Measured 2026-10-28, at the cost of a
  pushed regression. Local `main` was at `54b7deaa58` (2026-10-27 00:06) and had not been fetched;
  `origin/main` was 9 commits ahead at `0b02916c5e` (23:27), and one of those 9 was `1dc8ceb`, which
  moved the XAS conformance URIs to `/1.1`. A branch cut from the unfetched local `main` therefore
  held `xasCore/1.0`, `validate_shacl.py --emit-shapes` baked that into
  `XAS-CDIF/release/xasDocumentRules.shacl`, and `XasCoreConformsToShape` went back to demanding
  `xasCore/1.0` of records that all declare 1.1. Pushed to two remotes before it was caught.
  **`sync_release_repos.py`'s dry run cannot tell you which side is stale.** It prints `WOULD COPY`
  for "the release repo differs from your tree", which reads as *the release repo has drifted* and
  is equally true when your tree is the stale one. Here it flagged XAS-CDIF's schema and two
  examples, all three of which were correct and newer; copying them would have downgraded a
  published artifact and overwritten real contact addresses with `missing@email.org`. The
  conclusion that mBB had fallen behind its own release — recorded in a commit message and a PR
  description before it was corrected — was pure artifact of the unfetched branch.
  So: **`git fetch` and merge `origin/main` before emitting anything you intend to push
  downstream**, and when a sync reports drift, check `git log <your-base>..origin/main` before
  deciding which direction is wrong. `git status` saying "clean" means your tree matches your
  branch, not that your branch matches the remote — and in this repo, where CI moves `main` on its
  own several times a day, those are different claims. A version pin is the tell: if a diff changes
  a `w3id.org/cdif/<profile>/1.x` value, stop and work out which value is current before pushing.
- **Stage explicit paths, not `-A`.** Tracked-but-transient files at the root (`redirectTest.txt`,
  `output.json`, `expanded.ttl`) show as modified constantly; `audit_full.txt`, `audit_check.txt`
  and `resolve_run.log` are untracked tool output. None of them should ride along in a commit.
- **Commit regenerated artifacts separately** from unrelated changes. When a regeneration sweeps up
  pre-existing drift, split it: revert your source edit, regenerate, commit the catch-up alone, then
  restore and commit your actual change.
- **The JSON Schema gate is now clean: `validate_examples.py` should report 161 passed, 0 failed, 0 errors.**
  A failure means you broke something — this is no longer a run with expected noise to squint past.
  **Watch all three numbers.** An unreadable or unparseable file is an *error*, not a *failure*, so
  it slips past "0 failed" entirely; that is how two `niaidDataset` examples dropped out of the gate
  until 2026-11-12 while it reported `159 passed, 0 failed` (see the platform-encoding trap below).
  The count tracks the corpus, so treat it as "0 failed, 0 errors" rather than a fixed number: it was 152 before 2026-09-05, 150 after, 152 again as of 2026-09-25, 154 by 2026-10-02, 130 once the 24 `ddiProperties` blocks were archived on 2026-10-05, 139 on 2026-10-28 with the ODRL blocks wired, 141 on 2026-11-06 with the two wide-form `DiscoveryDataDescription` examples, and 161 of 161 on 2026-11-12. `cdifDataType/cdifLongData` was retired on 2026-09-05, taking its two examples with it: nothing referenced it and its `cdif:isStructuredBy` was drift for `cdi:isStructuredBy`. The five long-failing `ddicdi*` examples were retired to `archive/` on 2026-09-02 (synthetic
  fixtures never referenced by their own `examples.yaml`, so nothing was validating them into
  conformance), and `ddicdiDataStructure` / `ddicdiRepresentedVariable` got fresh, validating
  replacements.
- **An `example*.json` must be referenced from its block's `examples.yaml`**, as
  `snippets: [{language: json, ref: <file>}]` — that is what the OGC postprocessor publishes and
  validates. `validate_examples.py` finds examples by globbing `example*.json`, so an unreferenced
  file still passes locally while being invisible to CI and to the published block. **No
  `TODO: replace with a JSON-LD example` placeholder remains, but the wiring half of that claim went
  stale and nothing caught it:** on 2026-10-28 `DiscoveryDataDescription` had two tracked,
  validating examples — `exampleCDIFDataDescriptionComplete.json` and
  `exampleCDIFDataDescriptionMinimal.json` — that no `examples.yaml` named, so they had been
  publishing to nobody for however long. Now wired. The one-liner that finds the next one:

  ```bash
  for f in $(find _sources -name 'example*.json'); do d=$(dirname "$f"); \
    grep -q "$(basename "$f")" "$d/examples.yaml" || echo "UNREFERENCED: $f"; done
  ```

  **The inverse is worse, and the one-liner above cannot see it: a file that IS
  referenced but is not named `example*.json`.** Both local tools used to find
  examples by globbing `example*.json`, while the postprocessor publishes and
  validates whatever `examples.yaml` names -- so such a file was validated by CI
  and by neither tool here. `xasDocument/CDIF-XAS-Full.json` is what that cost.
  Measured 2026-11-07: it bound `cdif` to `https://cdif.org/profiles/` while all
  95 other declarations in the repo use `https://w3id.org/cdif/`, so its 31
  `cdif:` predicates expanded to IRIs nothing else uses, and the shapes requiring
  the properties it did carry reported them missing -- 2 Violations and 6
  Warnings that vanished on fixing the prefix, with the triple count unchanged at
  509.

  **All three tools now share one discovery helper, `tools/bb_examples.py`, and
  the glob is only a fallback.** `examples.yaml` refs union the glob, which
  survives for the 12 of 86 blocks that have no `examples.yaml`. It had been
  three copies -- `find_example_schema_pairs` here, `gather_examples` in
  `validate_shacl.py`, three inline globs in `audit_building_blocks.py` -- and
  two had already drifted: `validate_examples.py` read `examples.yaml` and saw
  all 168 examples, the other two globbed and missed two. Closing it surfaced a
  **second** instance nobody had recorded,
  `xasInstrument/alt_exampleXasInstrument.json`, which unlike the first was
  clean: 0 violations and 0 schema errors either way, so the gap had cost
  nothing there.

  **`bb_examples.py` is in `sync_resolve_schema.py`'s TOOLS**, because
  `validate_examples.py` imports it at module level and that tool is synced to
  the three domain repos -- a target receiving one without the other fails at
  import. The import is module-level deliberately: a lazy import falling back to
  the glob would restore the blind spot silently, which is the whole defect.

  Measured rather than assumed, and the useful numbers are the ones that did
  **not** move. Across all 86 blocks the new discovery against the old glob
  gives 2 blocks gaining an example, **0 losing one**, 84 unchanged; the
  `(example, schema)` pair set here is identical at 168 either side; and a full
  audit run changes exactly 2 blocks, each by one `info` line for the
  newly-visible example, with **total issues unchanged at 3**. The audit's
  coverage check saw 8 of 19 property paths for `xasInstrument` and 138 of 143
  for `xasDocument`, but reported no false "not exercised" -- its matcher is a
  permissive `leaf in ep` substring test, so that site was masked by a second
  weakness rather than being correct. Tighten that matcher and the gap would
  have surfaced as spurious findings. **A new tool that discovers examples by
  globbing `example*.json` reintroduces all of this silently**, which is how it
  went unnoticed twice.
- **Profile conformance is a Violation in both layers** (toolkit decision C13, 2026-12-07; it
  was `sh:Warning` from 2026-09-03). A record that omits a profile's `dcterms:conformsTo` URI
  now fails SHACL as it fails the JSON Schema. Whether a declaration is *correct* is still
  checked by `detect_conformance`, not by these shapes.
- **A JSON Forms `defaults.json` is the only source of its records' conformance, and nothing
  checks it.** `convert_for_jsonforms.py` copies `defaults.json` and `uischema.json` into `build/`
  verbatim — no generator. Most of a defaults file exists to give form controls a shape to bind to
  (`"schema:name": ""`, empty arrays), so it is deliberately not a valid record. But neither
  uischema exposes `schema:subjectOf`'s `dcterms:conformsTo` or its `schema:additionalType`, so an
  author can never reach them, and the generated form schema drops the `contains` constraint (JSON
  Forms does not support it). Whatever the file says ships unedited and unflagged. Both files were
  wrong until 2026-09-04: three different stale URI forms between them, one referencing a `cdif:`
  prefix its own `@context` never declared, and neither carrying
  `schema:additionalType: dcat:CatalogRecord` — without which `ConformanceValidate.extract_conforms_to`
  skips the node and reads the record as declaring nothing. Both now default to `core/1.1`, the one
  profile `cdifCore` requires by a hard `contains` and the most a blank record can honestly claim.

- **A profile-conformance advisory belongs in `conformance.shacl`, not `rules.shacl`.**
  `rules.shacl` travels with the `$ref` graph, which is right for structural shapes — a
  codelist's required properties apply wherever a codelist appears. It is wrong for "your
  catalog record should declare *this* profile", which is true of one profile only.
  `cdifEnumerationDomain` references `cdifCodelist`, so `CDIFCodelistConformsToShape` was landing
  in the `data_description` and `data_structure` bundles, advising records about a profile they
  were not using. `validate_shacl.py` now also collects `conformance.shacl` **from the target
  block only**, never through the graph (`gather_conformance_file`). `cdifCodelist` and
  `cdifConceptScheme` use it. The equivalents in `cdifCore`, `cdifManifest`, `cdifProvenance` and
  `cdifDataDescription` have not been migrated — `cdifCore`'s in particular cannot simply move,
  because `metadataProfileProperty` is referenced by a NodeShape in the same file and splitting it
  would leave a dangling reference in every consumer's bundle.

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
  (added 2026-09-11) checks *why* each one fails, not just that it does. **This has since been
  fixed and must stay fixed: as of 2026-11-29 it reports 162 of 162 cases failing on the
  constraint their filename names, 0 asserting nothing, 0 byte-identical copies** (111 of 111 on
  2026-10-28, 103 of 103 on 2026-10-05, before the ODRL blocks). It was far
  worse when the tool was written -- 34 cases of which only 5 asserted their own constraint, 20
  byte-identical copies (`affiliation-fail.json` appeared verbatim in eight blocks, including
  `spatialExtent` and `xasDocument`, where affiliation means nothing), and 70 of 93 blocks with no
  `tests/` at all. **5 of 86 blocks still have none** (2026-11-29), and none can have one:
  `cdifConceptOrTerm`, `cdifConceptOrTermOrString`, `cdifStructuredDataSet` and
  `provProperties/derivedFrom` are pure unions (a mutation fails every branch and names no
  property), and `odrlTerms` is a `$defs`-only type library whose root accepts any document --
  its terms are exercised through `odrlAction`'s `rdf-value-fail.json`. Run it with `--strict` to fail on a case
  that asserts nothing, `--coverage` to list untested blocks. Note the matcher's own limits: an error on `@type` and an
  `anyOf` *message* (which prints the whole instance, so every token "matches") are both
  discounted, while the error *path* counts as strong evidence. Since 2026-10-01 `all_errors`
  descends into `error.context`, so an anyOf case's branch errors supply real paths instead of
  leaving it judged on the one error that says nothing — measured as **0 of 125 verdicts changed**,
  because every current case already had top-level evidence. It is hardening for the next such
  case, not a correction; do not read the unchanged count as the change having failed.
  **Do not "wire" a fail case into `examples.yaml`.** No `examples.yaml` names one, and that is
  correct. The postprocessor discovers `tests/*-fail*` on its own and marks each `requireFail`;
  an `examples.yaml` entry would publish it as an example that must *pass*. The postprocessor
  accepts **any** error as a pass, JSON Schema or SHACL. On 2026-11-30 all 162 passed there, 99
  on JSON Schema alone. So a green `report.json` says nothing about whether a case fails for its
  own reason. `test_fail_cases.py --strict` is what checks that, and it has been a hard gate in
  `check-examples.yml` since 2026-11-29 (#138). `cross_check_fail_cases.py` asks the SHACL
  question and is report-only. The authoring rules are in `agents.md` under *Building Block
  Structure*.

- **A rule that stops working looks exactly like a rule that passes.** This is the failure mode
  that cost the most time on 2026-09-08, in five different disguises. `sh:targetObjectsOf` on a
  property that was renamed matches nothing and reports zero violations. A SPARQL target selecting
  `schema:additionalType "dcat:CatalogRecord"` as a **string literal** stopped matching the moment
  records switched to `{"@id": …}`, silently retiring the advisory that used it. An `if:
  required: [schema:variableMeasured]` guard is *always* true, because `cdifDataDescription`
  requires that property unconditionally — so a "conditional" pin was mandatory for every record.
  A frame sub-frame that names an inner property is a **match filter**, so a component lacking it
  was discarded and three data-structure components became one, with no warning. And
  `sync_frameandvalidate.py`'s regression gate reported "N examples ok" when *no* example passed
  under either side, so nothing could regress. When you change a property name, a marker's
  serialization, or a frame, grep for every rule that mentions it and prove the rule still fires on
  a case it should reject — a green result from an unfired rule is the default, not the exception.

- **A `const` on a compact IRI only works if the *output context* declares that prefix.** The
  schema and the context are different artifacts and nothing checks them against each other.
  `xasInstrument` pins `{"@id": {"const": "wd:Q3099911"}}`, and the profiles validate the **framed**
  document; the xasDocument frame did not declare `wd`, so framing expanded the value to
  `https://www.wikidata.org/entity/Q3099911` and could not compact it back. Every emitted document
  failed once per instrument on a value it carried correctly. Fixed by declaring `wd` in the frame,
  but prefer matching the full IRI when writing a new one.

- **`validate_examples.py` checks the raw example; `FrameAndValidate` checks the framed tree.**
  The collapse happens in between, so this repo can report a clean 150/150 while every downstream
  release example is broken. `ARRAY_PROPERTIES` in `validation/tools/FrameAndValidate.py` exists to
  restore what compaction flattens; `cdif:name`, `schema:instrument`, an instrument's
  `schema:identifier` and a DefinedTerm's `schema:about` were all added there on 2026-09-08 after
  documents failed schemas they actually satisfied. A property that is an array in the schema and a
  scalar after framing belongs in that list — but it is keyed on name alone, so a property that is
  an array in one place and a scalar in another (`schema:identifier` on an instrument vs on a
  Person) has to be keyed on `parent_key` or `type_list` instead.
  **The list is hand-maintained and was missing an entry until 2026-10-01**: `cdif:has_ForeignKey`
  is `type: array` at all three of its sites in `cdifDataStructure`, so the one example carrying
  exactly ONE foreign key framed to a bare object and failed its own schema. `cdif:isComposedOf`
  was already listed, which is why the inner `ComponentPosition` array survived and only the outer
  key collapsed — that split is what makes a framing bug read as a content error, and it had the
  example written off as unfinished work rather than investigated. `cdif:has_PrimaryKey` must stay
  out: it is a `$ref` to a single object, so wrapping it would break the case this fixes. The two
  look symmetrical and are not. **A sweep of array-typed properties against this list is worth
  doing** — nothing generates or checks it, so a missing entry surfaces only when some example
  happens to carry exactly one value.

- **A union failure used to name nothing, and that is why the above went unfound.** `jsonschema`
  reports an `anyOf`/`oneOf` failure as ONE error whose message interpolates the entire instance
  and names no property; the real errors are in `error.context`. Most class targets here are
  `anyOf [inline class, {@id} reference]` and every union branches on `@type`, so this is the
  default shape of a failure, not an edge case. `FrameAndValidate.explain_error` (2026-10-01)
  flattens that tree, dedupes (sibling branches differ only in their `@type` pin, so one defect is
  reported once per branch — 15 leaves collapsing to 7 is typical) and ranks by path depth,
  demoting `const`/`enum`/`contains` on `@type` as branch selection. **Do not treat the first line
  as authoritative:** a `required` raised by a *declining* branch is not demoted and can still
  outrank the real error on depth — of the three surfaced for the foreign-key case, two were
  branches refusing the node and only the third was the defect.

- **Deleting a block from a `schema.yaml` by cutting to end-of-file will take `$defs` with it.**
  `$defs` is conventionally last. `resolve_schema.py` refuses to write anything when a `$ref` goes
  unresolved, so the damage surfaces immediately rather than shipping — but a verification that
  only checks for what you meant to remove will not notice what else went. Cut by explicit line
  boundaries and diff the top-level keys before and after.

- **A key names variables by reference only, and there is one key class.** Settled 2026-09-25.
  `cdi:indexes` is an `objectReference` (sealed `{@id}`) at all three CDIF sites -- `cdifKey`, and
  `ForeignKey` / `PrimaryKey` in `cdifDataStructure` -- because a key's variables are declared once
  in `schema:variableMeasured` and referenced from each `cdi:ComponentPosition`. An inline variable
  there was a second copy of an existing node, and framing's embedded copy could not be told apart
  from authored content. That uniformity is what makes `cdi:indexes` safe in
  `FrameAndValidate.REFERENCE_ONLY_KEYS`, which matches on **property name alone**: all 14
  definitions of the name now permit a bare reference (the eleven canonical `ddiProperties` ones
  via `ddicdiDataTypes#/$defs/id-reference`, which is exactly `{@id}`). Narrow any new
  `cdi:indexes` the same way or that collapse starts destroying data.
  `$defs/PrimaryKey` in `cdifDataStructure` is a `$ref` to `cdifKey`, and **the one key class is
  `cdif:PrimaryKey`**, so a dataset-level and a structure-level key can be one node referenced
  twice. It was typed `cdif:Key` from 2026-09-25 to 2026-12-07 and renamed because DDI-CDI's `Key`
  means something else (data instances, not the components that identify them). The block keeps the
  name `cdifKey`: `cdifDataDescription` uses it too, and a `$ref` from there into
  `cdifDataStructure` would pull that module's SHACL, conformance advisory included, into the data
  description bundle.
  `cdif:ForeignKey` stays separate: `cdif:references` is a real difference, and it is now
  required, as are `cdi:indexes` and `cdi:value` on its wrappers (until 2026-09-25 only `@type`
  was, so a wrapper naming no variable and no position validated). `cdi:value` is `minimum: 1,
  default: 1` everywhere; the "0- or 1-based" latitude `cdifKey` used to document was never
  accepted by either structure-level definition.
  The properties are `cdif:has_PrimaryKey` / `cdif:has_ForeignKey`, **not** `cdi:`, by the
  namespace rule at the top of this file -- their values diverge from the DDI-CDI XMI. The
  canonical `cdi:has_*` in `ddiProperties` are correct as they stand.

- **A guide is checked against its COMPOSITE, not its module — and `contains` is walked.** Both
  landed in `audit_ig_consistency.py` on 2026-09-26. A release guide describes a conforming
  record, so `profile-datastructure` legitimately documents the catalog record even though
  `schema:about`, `schema:sdDatePublished` and `schema:encodingFormat` come from `cdifCore` and
  `dataDownload`; judging it against `cdifDataStructure` alone reported three phantom
  "undeclared" and one phantom "never requires it". Measured: a record whose catalog record omits
  `schema:about` **fails the composite and passes the module.** Each module resolves against the
  narrowest composite containing it, derived from the composites' own `allOf`.
  That change then exposed an older hole: **`contains` was never walked**, though it appears in
  76 schema files — every `@type` token check is one. It hid because a *root* schema's `$defs` are
  enumerated directly, so anything reachable only through `contains` was indexed anyway while
  that file was the root, and vanished the moment it became a `$ref` target. Adding composite
  resolution alone made `cdi:isStructuredBy` look *not* required — inverting the finding it was
  meant to clear. If you add an applicator keyword to a schema here, check the walker handles it;
  `contains` is the only one this register uses beyond `allOf`/`anyOf`/`oneOf`/`if`/`items`.

- **A shape nothing references is dead even though it loads, and a review of the 1.1 release
  artifacts is not a review of `main`.** Settled 2026-11-27, working Achim's 1.1 SHACL report.
  `cdifd:temporalExtentProperty` was a `sh:PropertyShape` with no target and no referrer, so a
  `temporalCoverage` of `"garbage"` conformed. It is now reached by `cdifd:temporalCoverageNode`
  (`sh:targetClass schema:Dataset` since 2026-12-14; it was `sh:targetSubjectsOf
  schema:temporalCoverage`, which also judged NIAID samples, whose `schema:temporalCoverage`
  values are `nde:TemporalInterval`, and reported each as not a `time:ProperInterval`: 37
  Violations over four records, none of them on a dataset) at **`sh:Warning`**, chosen so activating a
  never-run rule cannot fail a record that passed before; its interval regex was also regrouped
  (`2020/2021junk` and `anything..` matched) and year-only dates admitted, since the message
  promised `YYYY`. The contact-point e-mail pattern was case-sensitive and unanchored (it flagged
  `John.Doe@Example.org` and accepted `junk a@b.co`); it is anchored with `sh:flags "i"`.
  `sh:filterShape` in `derivedFrom` is not a SHACL Core term, validators ignored it, and removing
  it changes no verdict. **Two of the report's findings were not live:** the namespace-sniffing
  shapes were retargeted in `243576f21f` (all three fire), and **do not delete the
  `schema:name "example ..."` branches in the item-level SPARQL targets** -- they look like test
  fixtures leaking into production, but measured across the block examples they are the only
  reason `additionalProperty`, `definedTerm`, `identifier` and `variableMeasured` select any node
  in their own standalone examples, so removing them leaves those examples validating nothing.
  **The `ProperInterval` contradiction is fixed too (2026-11-27).** `cdifd:timeIntervalNode`
  required both `time:hasBeginning` and `time:hasEnd` at `sh:Violation`, while the JSON Schema
  accepts a named-era interval and either bound alone. It now needs any ONE of the four bounds. The
  same pass made `@type` **required in the schema** on the named-era and numeric interval objects and
  on the numeric form's two instants (the calendar form already required it), and SHACL follows:
  a non-literal `temporalCoverage` value must be a `time:ProperInterval`
  (`cdifd:temporalCoverageObjectProperty`, Violation), and each bound must be a typed
  `time:Instant` with either a `time:inTimePosition` that is a `time:TimePosition` or a
  `time:inXSDDate` matching the schema's date pattern. Before the change, no record under mBB, the
  release clones checked, or gBB lacked those types. Differential test (the same JSON-LD instance
  against the JSON Schema and the shapes): **0 disagreements across 42 cases**.
  **The named-era form now declares `time:hasBeginning` and `time:hasEnd` too** (either instant
  form, `$defs/instant_type`). It is open, so until then `time:hasEnd: "present"` beside a named
  start was never inspected and the schema accepted what SHACL rejected; a form in an `anyOf` has to
  declare every property it means to constrain, because one matching form is enough. The numeric
  form's two inline instants became `$defs/numericInstant_type`. Compared before and after on 53
  cases, only those four named-era-plus-bad-bound cases changed verdict, and all 34 existing
  `temporalCoverage` values (mBB, release clones, gBB; NIAID `nde:` intervals excluded) pass.
  **Still different:** SHACL is looser on one calendar bound mixed with one numeric bound and on a
  `TimePosition` missing `time:numericPosition` or `time:hasTRS` (the schema requires both); it
  only warns on a free-text string (schema accepts any string) or a number (schema rejects it).
  **Use `sh:or` over named shapes, not `sh:node`, when a failure should read as one finding:**
  `sh:node` adds nested `sh:detail` results, and `validate_shacl.py` and `validate_examples.py`
  both count every `sh:ValidationResult` node, so one bad bound reported three times.

- **`cdi:DataStructure` is abstract: no record types a structure with it** (the user's decision,
  2026-11-27). A record states `cdi:DimensionalDataStructure`, `cdi:LongDataStructure` or
  `cdi:WideDataStructure`, and not the superclass beside it. The generic `$defs/DataStructure` is
  gone, each layout carries `not: contains` on `@type`, and SHACL rejects the stated type and holds
  each layout to its component kinds (Long: exactly one identifier, descriptor and value). Until
  then, adding the superclass to a Long structure let it pass on the generic rules alone. No record
  in mBB, the release clones, `geochemBuildingBlocks`, XAS-CDIF or `cdifnexmetadata` used the
  generic type. **One consequence:** a structure that is only keys can no longer be written (every
  layout requires components). A Dimensional structure **requires a dimension component** (or an
  undescribed `@id` reference; the user's decision, 2026-11-27, replacing an earlier
  dimension-or-measure rule). Whether it should also exclude identifier components is still open.
  **On 2026-12-10 the user rolled the SHACL severity of those counts back to `sh:Warning` (review
  C17, R-DS-07):** a Long structure's exactly-one identifier, descriptor and value, and a Dimensional
  structure's required dimension. The JSON Schema still rejects them, so only SHACL changed; the
  rules that a structure carry components at all, and that a layout exclude the wrong kinds, stay
  Violations.
  The converters were brought into line the same week, and checked against these rules on
  2026-11-28 with 0 structure findings: the Croissant importer emits a `cdi:WideDataStructure` per
  table for keys and references (`converters#61`), and `cdifnexmetadata` marks `NXdata` axes as
  dimensions and falls back to Wide when there is none (`cdifnexmetadata#3`; its 63 sample records
  with a structure and the 14 XAS-CDIF release examples on `updates` all pass, while the three
  samples as they were before that merge still fail, so the check does fire). **Still failing, not
  rechecked since 2026-11-27:** geochem's base and product examples, whose Dimensional structures
  have only measures. Geochem pins a snapshot tag, so they break only when the pin moves.

- **An empty branch in an `anyOf` switches its siblings off.** `cdifManifest` held archive parts to
  `anyOf: [cdifDataCube, cdifTabularData, {}]`, so neither block's rules ever ran on a file in an
  archive. It is now `if`/`then` on the part's `@type` (2026-11-27). SHACL's tabular shape moved
  from `sh:or` to `sh:xone` to match the schema's "exactly one of delimited or fixed width"; it
  still has no datatype checks on tabular properties, so a numeric delimiter fails only the schema.
- **`schema:variableMeasured: []` in a data description record is deliberate** (`ce49f83baa`): the
  property is required but may be empty, and only a non-empty one pins `data_description`
  conformance, so a record can compose the profile and describe no variables. A 2026-11 review
  reports it as a hole; adding `minItems: 1` would break the ADA records that commit was made for.

- **A value rule inside an `sh:or` of alternatives checks only the branch that decided it.**
  Found 2026-11-29 by `tools/cross_check_fail_cases.py`. `organization`, `person`,
  `definedTermSet`, `monetaryGrant`, `definedTerm` and `identifier` express "name OR identifier
  OR an IRI @id" as a node-level `sh:or`, with `sh:datatype xsd:string` on the name *inside* its
  branch. SHACL stops at the first branch that conforms, so an organization with an IRI passed
  with `schema:name: 42` -- the datatype ran only on nodes whose name was their sole
  identification. Each now carries the value check a second time OUTSIDE the `sh:or`, with no
  `minCount` (presence stays the or's business), so it checks a value that is there and says
  nothing about one that is not. Do not "simplify" by deleting the in-branch datatype: it is what
  stops a name of `42` from counting as the identification. The same split applies to any rule
  that mixes presence and value -- `variableMeasured`'s description shape held `minCount`, a
  10-character floor and the datatype under one Info message, and is now an Info advisory plus a
  Warning value check (once also in `cdifInstanceVariable`; that copy went on 2026-12-01).
  The same pass added the missing value checks behind presence-only rules (`creator` must be an
  agent, directly or as `@list` members; `skos:prefLabel` a string or langString; a `LinkRole`'s
  `schema:target` a `schema:EntryPoint`), a `niaid/1.0` conformance advisory in `niaidDataset`,
  and raised five Info value checks to Warning where the JSON Schema rejects outright
  (`actionStatus`, `oa:hasTarget`, `termCode`, instrument and variable descriptions).
  Cross-check over `main`'s 138 cases: agree 54 -> 68, 0 regressions; the corpus diff is in the
  commit message. The `agentInRole` and `spatialExtent` DefinedTerm copies still have the old
  pattern -- `spatialExtent`'s selects every DefinedTerm by class, so a fix there reports one bad
  name once per copy.

- **A SHACL target selected by the property under test cannot fail.** `xasFacility`'s shape
  targeted Places *by* their `schema:additionalType`, then asserted that same property — so every
  node reaching the constraint already satisfied it. Measured 2026-09-27: a facility with
  `schema:additionalType` removed entirely conformed with **zero violations**, because it was
  never selected. The fix is a second shape whose target establishes context *without reading the
  property under test* — `cdifd:xasAnalysisLocationClassified` selects Places reached as the
  `schema:location` of an activity classified `xas:analysisevent`. When you write a shape, ask
  what instance it is supposed to reject and check that it does; a target that names the
  constraint's own property makes the rule decorative.

- **A SHACL target that selects a schema.org TYPE claims far more than the building block does,
  and the bill arrives in someone else's repo.** The mirror image of the trap above, settled
  2026-10-28. `action/rules.shacl` selected every node typed `schema:Action` or one of twelve
  subtypes and required `schema:target` → `EntryPoint` → `urlTemplate` of all of them. But this
  block is a **web service operation** — `description.md` says "invoked via HTTP", and its only
  consumer here is `webAPI`'s `schema:potentialAction`. `geochemBuildingBlocks` types each
  analytical workflow step as a `schema:Action` (a step is a `schema:HowToStep`), so the rule
  demanded a URL from a sample-preparation step: **744 violations, not one of them a defect.** The
  `FILTER NOT EXISTS { ?this a prov:Activity }` in the old target was an earlier patch for the same
  over-reach, and it covered only the one consumer that had complained — a type list can never
  enumerate everyone else's modelling.
  **This repo's corpus could not have caught it**, which is the part worth remembering: of 22
  Action-typed nodes, every one with a target sits under `schema:potentialAction` and every one
  without is `prov:Activity` co-typed and so excluded. A rule can be wrong in a way your own
  examples are structurally incapable of showing, and the domain repos are where that surfaces.
  The fix splits presence from content, each selected by what makes it true: presence is contextual
  (`sh:targetObjectsOf schema:potentialAction` — context that does not read `schema:target`),
  content applies wherever an Action does carry a target (SPARQL, still scoped to Action types,
  because `linkRole`'s `schema:target` is also an `EntryPoint` and legitimately carries
  `schema:url` instead of a template). Content must stay position-independent or it stops firing on
  this block's own two standalone examples, which are root nodes rather than `potentialAction`
  objects — presence-only targeting would have left them green and unchecked.
  **Remember the JSON Schema still requires `schema:target`.** Relaxing the shape loses nothing
  where the block is actually used; it only stops the rule from legislating for graphs that merely
  reuse a schema.org type. That asymmetry — JSON Schema binds the block's users, SHACL binds every
  node in the graph — is the thing to check before you write a type-selected target.
  Reproduced before and after with five cases (the gBB step pattern, a `potentialAction` with no
  target, a target with no `urlTemplate`, a target that is not an `EntryPoint`, and a
  `prov:Activity`) run against `validate_shacl.py action --emit-shapes`, and the eight profiles
  bundling these rules still report 0 violations. **This reached the release repos before
  2026-11-06; `profile-core` carries the re-emit as `bb680ea`.** The note that stood here --
  that four named bundles still held the old shape and needed `--emit-shapes` plus a sync --
  was already spent when it was read and acted on, and it had cost a wasted search by then. A
  "needs a sync" line in this file goes stale the moment the sync runs, and nothing updates
  it; check the release repo's own log for a re-emit commit rather than trusting a paragraph
  here.

- **The four retired XAS terms accept BOTH spellings, on purpose.** `xas:beamline`,
  `xas:xraysourcetype`, `xas:probe` and `xas:temperature` were retired onto NeXus base classes on
  2026-09-27 (`nxs:` = `https://manual.nexusformat.org/classes/`), and seven constraint sites are
  an `enum` of the NeXus form plus the old one. A hard swap would have broken 73 files in
  `cdifnexmetadata` — including `emit.py` and the concept maps of a package on PyPI — and 68 in
  `XAS-CDIF`, while `cdifnexmetadata`'s own tests stayed green because they assert the old tokens.
  The `xas:` alternatives can only come out once those two emit the NeXus form. **`xas:facility`
  was deliberately NOT retired**: it covers a synchrotron, an XFEL *or a laboratory* facility,
  while `NXsource` is the storage ring — the narrower `xas:synchrotonfacility` is what corresponds
  to `NXsource`, and the glossary now records it as `skos:narrower`. Do not "finish the job" by
  mapping `xas:facility` onto `NXsource`.

- **`resolve_schema.py` is now the geochem superset, taken wholesale on 2026-10-02 (#39), so the
  blind-copy sync is safe in both directions.** Until then the two had diverged each way and the
  rule was cherry-pick per feature — `prune_noop_allof` came across that way on 2026-09-27 and is
  worth **36 bytes** in this register, one husk in `xasGeneratedBy/resolvedSchema.json` out of
  8.7 MB, because its motivating case `adaProduct` is a geochem block. That history matters only
  for reading old commits now; do not re-apply the cherry-pick advice.

  Two things the superset brought that behave differently here:

  **`_has_structure_outside_defs` exempts a defs-only schema from `inline_low_use_defs`**, alongside
  the existing `isTypeLibrary` flag — so exemption is now detected from content, not only from a
  hand-set `bblock.json` field. It fixed modules that were "losing every def and publishing a
  resolvedSchema.json holding nothing but `$schema`, title and description". It also moved **17
  artifacts** on merge, and in both directions: `ddicdiPresentationalVariable` 43 → 41 `$defs` and
  +34 KB, `cdifDataStructure` 22 → 25 `$defs` and −21 KB. Nine of the thirteen `ddiProperties`
  artifacts were **pure key reordering** (`ddicdiCodeList` identical content at 98579 bytes, just
  rearranged) and **no ddi source was touched**. Measured before merging: the 11 records belonging
  to the four blocks that changed representation give **0 differing verdicts** under old and new
  artifacts, because `$ref` and inlined content are equivalent in JSON Schema. So a large diff here
  does not imply a behaviour change — check verdicts, not bytes.

  **`vendor/remote/` is no longer a tempdir.** `_URL_CACHE_DIR` was
  `tempfile.mkdtemp()`; it is now `REPO_ROOT / "vendor" / "remote"` with a `vendor/remote-lock.json`
  and fetching gated behind `--refresh-remote` (`_ALLOW_FETCH = False` by default). The mechanism
  stays **inert while no source declares a URL `$ref`**, and `check-schema-drift.yml` depends on
  that: its claim that both tools "run entirely offline and the result depends only on the
  checked-out tree" holds only because there is nothing to fetch. The difference from before is that
  the cache is now a committed path in this repo rather than a directory that vanishes, so the first
  source to gain a URL `$ref` changes the drift check's character — the resolved output would then
  depend on `vendor/remote/` contents and on when they were last refreshed, not on the tree alone.
  If that day comes, the lock file is the thing that keeps the build reproducible, and it has to be
  committed and checked, not just present.

- **"The blind-copy sync is safe in both directions" is true of `resolve_schema.py` and was FALSE
  of `validate_examples.py` -- so diff for content unique to the TARGET before syncing a tool
  downstream.** Settled 2026-11-21. `sync_resolve_schema.py`'s dry run reported `DIFF
  geochemBuildingBlocks`, and our copy genuinely was newer and larger on every axis that showed
  up in a line count: 426 lines geochem lacked against 58 it had, with the whole SHACL layer,
  `UnresolvedRefs`, `load_schema` and the vendored shapes among them. `--apply` would still have
  **deleted two features geochem had and we did not**, and neither would have failed anything --
  one is a performance property and the other needs a failing example to surface.
  `_RESOLVED_CACHE`, a memo on the resolved schema keyed `(path, prefer_resolved)`. Its own
  docstring records why: `resolve_file()` re-expands every external file from scratch, twice per
  `$def`, with no memo, so `--live` cost grows combinatorially with the graph's breadth, and three
  geochem runs were killed after 3, 8 and 9 hours at 100% CPU. **The saving does not transfer, and
  that is the point** -- ported here it takes `--live` from ~10 s to ~5 s (168 examples, 82
  distinct schemas, 51% of calls), while in geochem it is 658 examples over 202 schemas, **456
  redundant resolves, 69%**, and the difference between finishing and not. Do not read a modest
  local number as the feature being marginal; it is the same mistake as carrying the 5 s
  `--all` figure into a domain repo.
  Ported onto `load_schema` rather than `resolve_for_validation`, because this repo's copy split
  geochem's one function in two and `load_schema` owns both branches -- so the memo also covers
  the snapshot `json.loads`, which is the common path. Sharing one dict is safe only because
  nothing mutates a loaded schema (the single `schema.pop` precedes the memo write, and
  `validate_example` only reads it); a caller that starts mutating one must copy, and the symptom
  would be a verdict that depends on validation ORDER, which no gate here would catch.
  `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` in `main()`. This is the **output
  half of the cp1252 trap** recorded above, whose input half -- the bare `open()` --
  was fixed on 2026-11-12 while this side stayed live. The same two `niaidDataset` examples are
  the reachable case: `exampleDryadP79tm37.json` carries `U+0141` in an author name and
  `exampleVdjPrjna272713.json` a `U+223C` tilde operator, so if either ever failed, the message
  quoting its content would raise `UnicodeEncodeError` and the gate would die with a traceback --
  which reads as a broken tool, not a bad example. Demonstrated by accident while measuring it:
  a one-line probe printing those characters raised exactly this.
  **The procedure that catches this is symbol-level, not line-level.** Compare the two files'
  top-level `def`/assignment sets with `ast`, port what only the target has, then re-diff --
  because the second feature was invisible until the first was ported and the residue got small
  enough to read. Fixing one and declaring done is the live risk: the cache was the one named in
  the review, and the stdout guard was found only on the re-check.

- **`generate_shacl_shapes.py` output depends on your checkout's line endings, and the symptom
  points at the wrong culprit.** The tool is **not in this repo's `tools/`** — it is
  `CDIF/validation/ShaclValidation/generate_shacl_shapes.py` (note: not `validation/tools/`, where
  everything else lives) and it reads the `rules.shacl` files here. A Windows working copy has CRLF in 39 of 81 `rules.shacl` files
  (`core.autocrlf=true` overriding the repo's own `* text=auto eol=lf`), which puts CR *inside* the
  SPARQL string literals of `sh:select`. rdflib keeps those CRs in the literal **value** and
  re-emits them escaped, so a regenerated bundle differed from the committed one by 120-162 lines
  per file with no semantic change. In a diff those look like line-ending noise, and "fixing" the
  output encoding changes nothing -- `cat -A` is what distinguishes a real CR (`^M`) from the
  two-character escape rdflib writes. Every committed `rules.shacl` blob is pure LF; only working
  copies differ. Fixed 2026-09-25 by normalizing CR on read, so output no longer depends on the
  consumer's git config; the same commit stopped the header stamping `--bb-dir` verbatim (it could
  bake a local absolute path into a committed artifact) and pinned the output to LF. Before
  trusting a regenerated bundle, check the per-file diff is single digits, not three.

- **A `rules.shacl` travels the `$ref` graph, so a rule's HOME decides which bundles can enforce
  it, and a rule in the wrong home reports nothing while looking healthy.** Settled 2026-11-06.
  `cdifd:tabularDataShape` required `cdif:hasPhysicalMapping` of every `cdi:TabularTextDataSet` at
  **`sh:Violation`**, with a message asserting it was "required by the JSON Schema". True on one
  path only: `cdifManifest` refs `cdifTabularData`, whose schema does require it, while
  `cdifDataDescription` refs `cdifTabularTextDataSet`, which required nothing and has no
  `rules.shacl` at all. Measured: the shape was in the `cdifManifest` and `cdifComplete` bundles
  and in none of `cdifDataDescription`, `DiscoveryDataDescription`,
  `DiscoveryDataDescriptionStructure` or `xasDocument`, so a distribution could omit its mappings
  and hear nothing from either layer. Fixed by giving `cdifTabularTextDataSet` the `required`
  (`@type` stays out -- it is an attribute mixin and the type token is carried by the distribution)
  and **moving** the presence constraint into `cdifPhysicalMapping/rules.shacl`, the one
  `rules.shacl` both paths reach. Duplicating it into `cdifTabularTextDataSet` was the obvious fix
  and the wrong one: `cdifComplete` composes both modules, so one node would report the same
  violation twice. Only presence moved -- `tabularDataShape` keeps its `sh:or` on
  `cdi:isDelimited` / `cdi:isFixedWidth`, which mirrors `cdifTabularData`'s own `oneOf` and has no
  counterpart in `cdifTabularTextDataSet`. **`cdifTabularData` and `cdifTabularTextDataSet` are
  near-duplicates** -- the same `cdi:` layout properties, one refd only by `cdifManifest` and the
  other only by `cdifDataDescription` -- and that duplication is what let the two paths disagree.
  It will let them disagree again. **Since 2026-12-02 they no longer can on layout:** `cdifTabularData`
  composes `cdifTabularTextDataSet` (K1), so the delimited-xor-fixed-width `oneOf` and
  `tabularDataShape` both moved into `cdifTabularTextDataSet`, the one place both paths reach
  (review SH-2.4-ttds).

- **A length floor is not a vocabulary check, and one `sh:message` cannot serve two constraints.**
  `cdifInstanceVariable`'s `cdif:physicalDataType` `sh:or` had `sh:datatype xsd:string` with
  `sh:minLength 5` as its string branch, so the legitimate four-character token `"date"` took no
  branch at all. Worse, `sh:minCount 1` and the `sh:or` shared one message, so a value that WAS
  provided reported as a missing property and sent every reader looking for an absent key. The
  schema types this property as `cdifConceptOrTermOrString`, whose string branch carries no length
  constraint, so 5 was a SHACL-only invention; the floor is 1 since 2026-11-06, and presence and
  value are separate property shapes. A vocabulary constraint belongs in an `sh:in`. The second
  `sh:minLength 5`, inside the `DefinedTerm` branch on `schema:identifier`, was a different claim
  and was left alone; that whole branch went on 2026-12-02 (review SH-1.7-pdt), and the `sh:or`
  now accepts any `schema:DefinedTerm`, as `cdifConceptOrTermOrString` does.
  **The same shape of defect turned up again the same day in `schema:propertyID`**, which carried
  `sh:minCount 1` and an `sh:or` under one message describing the value's FORMAT -- so a variable
  with no `propertyID` at all was told *"a propertID must be a uri reference, a name string, or a
  schema:DefinedTerm"*. It accounted for 32 of the 52 warnings across the viewer's local gallery
  records. Split the same way on 2026-11-06. Treat one `sh:message` above both a `minCount` and a
  value constraint as a defect on sight: the message can only describe one of them, and it will
  describe the wrong one for every record that trips the other.
  That rule was **declared identically in two blocks** -- `schemaorgProperties/variableMeasured`
  and `cdifDataType/cdifInstanceVariable` -- so every finding was raised twice. **Deduplicated on
  2026-12-01 (review SH-3.4):** `cdifInstanceVariable`'s shape is gone and
  `cdifd:CDIFVariableMeasuredShape`'s target also selects nodes typed `cdi:InstanceVariable`.
  Safe because `cdifInstanceVariable/schema.yaml` `$ref`s `variableMeasured`, so every bundle
  that reaches the one carries the other. Measured over all 85 bundles: 56 results removed,
  every one the second copy of a pair, none lost outright.
  **A third instance of the same class, found from geochem on 2026-11-24 and fixed the same day:**
  `cdifd:termLabelProperty` carried `sh:minLength 3` on a DefinedTerm's `schema:name`, so `He`,
  `O2`, `Ka`, `Kb`, `La`, `Lb` and `No` were rejected -- 18 such labels in gBB's
  `_sources/registry/vocab/`, **every one the canonical form**. `Ka` IS the name of the K-alpha
  line; padding it to clear a length check falsifies the vocabulary, and element symbols would hit
  it the moment a target species is emitted as a DefinedTerm. Lowered to 1 (not dropped -- 1 still
  rejects `""`, as with `cdif:physicalDataType`), in all three copies, with the message corrected
  since it recited the number. **This repo's corpus is structurally incapable of catching it:
  0 of 258 DefinedTerm nodes in mBB examples have a name under three characters**, so the
  `schema:Action` lesson repeats -- the domain repos are where it surfaces.
  The message half bit too, exactly as this trap predicts. The floor sits inside a NODE-level
  `sh:or`, so a failure reports the node shape's own message with an empty `sh:resultPath` and
  `sh:value` equal to the focus node. It used to read *"A Term must have a name (label) or an
  identifier. It should have both!."*, which sent the reader hunting for an unnamed term that did
  not exist. **The message cannot be split the way `physicalDataType` was** -- the `sh:or` is what
  makes "name OR identifier" work, and SHACL reports the node-level message for an `sh:or` failure
  whatever the branches say -- so the fix was to make it TRUE instead: it now names the non-empty
  requirement, so a reader whose term has a present-but-empty name is pointed at the right thing.
  Restructuring the NodeShape to report a precise path is still open, and still the only way to
  get `sh:resultPath` populated.
  **The three copies no longer share a URI** (fixed 2026-11-24, same pass). They had all been
  `cdifd:CDIFDefinedTermShape` while being three different shapes: `agentInRole` and
  `spatialExtent` with `sh:targetClass schema:DefinedTerm` and a 2-branch `sh:or`, `definedTerm`
  with a scoped `sh:SPARQLTarget` (DefinedTerms under `schema:linkRelationship`,
  `measurementTechnique`, `keywords`, `name`) and a 3-branch `sh:or` adding `schema:termCode`.
  Measured in a merged graph of the three: **one URI carrying 3 `sh:or` lists and 3 targets**, so a
  bundle pulling in two files enforced the CONJUNCTION -- stricter than any file intended, silently.
  Now `cdifd:agentInRoleDefinedTermShape` and `cdifd:spatialExtentDefinedTermShape`, with
  `definedTerm` keeping the canonical name; the merged graph gives 3 shapes at 1 or-list each and
  per-file verdicts are unchanged across four cases.
  **`cdifd:nameProperty` was the same defect again, in THREE files, and is fixed (2026-11-24).**
  `cdifCore`, `schemaorgProperties/organization` and `schemaorgProperties/person` all declared that
  URI, identical but for the message ("for the dataset", "for the Organization", "for the person"),
  each with `sh:minLength 3` on `schema:name`. Now `cdifd:nameProperty` (cdifCore, the canonical
  keeper), `cdifd:organizationNameProperty` and `cdifd:personNameProperty`, all three floors at 1 --
  matching the house style already in `roleNameProperty`, `grantNameProperty` and
  `additionalPropertyNameProperty`.
  **The merge was repo-wide, not a cdifCore curiosity: 26 of 76 bundles collapsed two or three
  definitions into one** -- 7 at three (`cdifCore`, `cdifComplete`, `CoreDiscovery`,
  `DiscoveryDataDescription`, `DiscoveryDataDescriptionStructure`, `cdifNIAID`, `xasDocument`) and
  19 at two, among them `agentInRole`, `monetaryGrant`, `dataDownload` and `person` itself, which
  reach organization and person but not cdifCore -- so in those the survivor was arbitrary between
  the two. The emitted `cdifCore` bundle went **927 -> 939 triples** on the fix, +12 with nothing
  added to the sources: exactly two property shapes' worth of definition that had been discarded.
  **The reason this survived is that `validate_examples.py` parses each `rules.shacl` into its OWN
  graph.** A cross-file URI collision is structurally invisible to the local gate and visible only
  in an emitted bundle -- which is what a consumer actually gets. 168 passed / 0 failed / 0 errors
  and 0 violations / 187 warnings / 200 info either side of this change, so the gate said nothing
  while a third of the register was collapsing shapes.
  **What a short name reported before the fix was NOT the dataset message** -- an earlier note here
  said a Person with a two-character name was told *"a name for the dataset must be provided"*, and
  that was wrong. cdifCore's use is a direct `sh:property` on the Dataset shape, but organization's
  and person's sit inside an `sh:or` branch, and SHACL reports the NODE-level message for an `sh:or`
  failure. So `Li` got *"A person must have a name or an identifier provided"* and `BP` got
  *"Organization must have an @id IRI, a name or an identifier that is a string"* -- both denying
  the existence of a name that was right there, the same message defect as `termLabelProperty` and
  fixed the same way, by making the message name the non-empty requirement rather than by splitting
  it. Measured with a case harness against the emitted bundle: `Li`, `BP` and `ab` flip from
  Violation to clean; empty `""` and absent stay Violation in all three. **De-colliding alone would
  have made things worse** -- it brings person's floor of 3 to life with its own message, and `Li`,
  `Ng` and `Wu` are surnames -- so the de-collision and the floors had to land together.
  Nothing downstream constrained it: every `name-fail.json` asserts `schema:name = 42`, a type
  failure rather than a length one, so `test_fail_cases.py --strict` holds at 133 of 133, and no
  `geochemBuildingBlocks` baseline keys on any of the three messages. Seven release bundles still
  carry the old text (`profile-core`, `profile-access`, `profile-niaid`, `profile-provenance`,
  `doc-corediscovery`, `doc-discoverydatadescription`, `doc-discoverydatadescriptionstructure`) --
  check their logs for a re-emit rather than trusting this sentence.
  **Every `sh:minLength 3` on `schema:name` is gone as of 2026-11-24 -- eight more sites, all at
  1.** `definedTermSet`, `instrument`, `cdifd:grantNameProperty` (monetaryGrant),
  `statisticalVariable`, `xasFacility`, `xasInstrument`, `xasSample` and `provActivity` (the last
  at `sh:Warning`, the other seven at Violation). Each already carried `sh:minCount 1`, so 1 still
  rejects `""`; every message that recited the number was corrected, `definedTermSet`'s excepted
  because it never named one. Verified with a 24-case harness built by substituting
  `sh:minLength 1 -> 3` back into each EMITTED bundle, so both sides come from one emit and no git
  operation is involved: 8 of 8 short names (`Ka`) flip Violation -> clean, and all 16 empty and
  absent cases stay flagged on **both** sides, which is the check that no rule went silent.
  `cdifd:name3Property` remains the deliberate exception: `sh:Warning`, asking *"is this name
  useful?"*, advisory by design -- leave it. (`cdifd:name2Property`, its copy in
  `cdifInstanceVariable`, went with that block's duplicate variable shape on 2026-12-01.)
  **The six union-branch floors are fixed too (2026-11-24), and five of the six were
  PROPHYLACTIC -- that is the part to remember.** Each was the string branch of a value union --
  `sh:or ( [sh:nodeKind sh:IRI] [sh:datatype xsd:string ; sh:minLength 3] ... )` -- on
  `cdif:physicalDataType` (`cdifDataDescription`), `prov:used` (`provActivity`, `generatedBy`),
  `oa:hasBody` (`qualityAnnotation`), `dqv:isMeasurementOf` (`qualityMeasure`) and
  `schema:serviceType` (`webAPI`), all now at 1. Unlike the name floors, which were rejecting 18
  canonical labels in gBB, **these rejected nothing anywhere**: measured across both corpora, the
  shortest value is `cdif:physicalDataType` 4 / 6 (mBB / gBB), `prov:used` 16 / none,
  `oa:hasBody` 6 / none, `dqv:isMeasurementOf` 12 / 13, `schema:serviceType` 7 / none, and 0 of
  the 5 properties carries a value under 3 characters in either repo. So this pass changed no
  verdict, and nothing downstream constrained it either -- no `*-fail.json` asserts a short value
  for any of the five (shortest is `Date` at 4, which cleared a floor of 3 anyway).
  **Only `cdif:physicalDataType` had an independent reason**, and it is the one worth the entry:
  the 2026-11-06 fix went into `cdifInstanceVariable` and missed the second declaration of the
  same constraint in `cdifDataDescription`, so one constraint on one property, both shapes
  targeting `cdi:InstanceVariable`, was live at 1 in one file and 3 in the other. Of the rest,
  `dqv:isMeasurementOf` is the only one with a plausible short canonical value (`pH`, `Eh`), and
  `schema:serviceType` -- the one this file said to think hardest about -- turns out to be the
  weakest case *for* 3: `WMS`, `WFS`, `WCS`, `CSW`, `SOS` and `API` all clear it, so it had never
  rejected a real value, and what it did have was the **one-character margin** that is exactly the
  condition which made the gBB `Ka` case bite.
  **A harness that builds a node the shape cannot select reports clean on BOTH sides and reads as
  a passing rule.** The first run of this one printed 0 before / 0 after for all three
  `cdifDataDescription` cases, which looks like "the floor was never doing anything"; the cause was
  the TEST, which typed its node with a guessed `cdi:` IRI -- `cdi:` is
  `http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/`, not a `w3id.org` namespace. **The
  `absent` case is what catches it:** where the property shape carries `sh:minCount 1`, absent MUST
  be flagged, so a clean `absent` means the target never matched and every other verdict in that
  row is void. Verified 18 of 18 after the fix: 6 of 6 short values flip Violation/Warning ->
  clean, and all 11 empty-and-absent cases that should stay flagged stay flagged on **both** sides.
  The `before` side is built in RDF rather than by any git operation -- walk the owning named
  shape's `sh:property` to the matching `sh:path`, down the `sh:or` list to the `xsd:string`
  member, and set `sh:minLength` back to 3 -- which matters because `cdifDataDescription`'s bundle
  carries a SECOND `cdif:physicalDataType` property shape, from `cdifInstanceVariable`, that must
  stay at 1; a textual substitution over the bundle would have moved both.
  Two things deliberately left. `generatedBy`'s `prov:used` has **no `sh:minCount`**, so an absent
  value is clean on both sides -- that shape is advisory about the value's KIND and says nothing
  about presence, which may or may not be intended. And `cdifDataDescription`'s shape still carries
  `sh:minCount 1` and the `sh:or` under ONE message that mentions only presence ("should specify
  cdif:physicalDataType"), so a present-but-empty value is still reported as a missing property --
  the defect this file says to treat on sight, already split in the `cdifInstanceVariable` sibling
  and not split here.
  **A sweep for shared shape URIs found four more differing-definition collisions besides
  `cdifd:nameProperty`** (2026-11-24): 8 named `cdifd:` shapes are declared in more than one
  `rules.shacl`, and 4 of those 8 differed between files -- `cdifd:CDIFCatalogRecordShape`
  (`cdifCatalogRecord` vs `cdifCore`), `cdifd:CDIFDataDownloadShape` (`dataDownload` vs `xasCore`),
  `cdifd:cdifDataStructure_inlineStructureShape` (`cdifDataStructure` vs
  `DiscoveryDataDescriptionStructure`) and `cdifd:metadataProfileProperty`, in SIX files with FOUR
  distinct definitions. **All four are fixed:** `metadataProfileProperty` on 2026-11-24,
  `CDIFDataDownloadShape` in #151 (xasCore's copy deleted), and on 2026-12-01 the catalog-record
  pair made identical and DiscoveryDataDescriptionStructure's "override" of the inline-structure
  shape deleted (that shape
  is now a Warning). A re-sweep that day found 7 shared URIs, all with identical definitions.
  A related trap from that change: **`sh:severity` inside an `sh:sparql` constraint is not a
  SHACL term and is ignored** -- put it on the node shape, or the result reports as a
  Violation whatever it says. The other 4 of the 8 are
  byte-identical and therefore harmless -- `cdifd:termLabelProperty` across three files, plus
  `catalogRecordTypeProperty`, `metadataConformsToPresent` and `metadataSubjectProperty`. A shared
  URI as such is not the defect; a shared URI with DIFFERING definitions is.

  **`cdifd:metadataProfileProperty` was fixed by DELETING four declarations, not renaming them,
  because the four were redundant** (2026-11-24). `cdifCore` and `cdifCatalogRecord` declare the
  generic pin (core only, byte-identical); `CoreDiscovery`, `DiscoveryDataDescription`,
  `DiscoveryDataDescriptionStructure` and `cdifComplete` each redeclared the same URI with the whole
  set of profiles they compose, under comments saying *"Overrides the generic cdifCore
  metadataProfileProperty"*. **SHACL has no override.** The published bundle is a naive union, so
  the `sh:hasValue` entries merge into a conjunction, and `validate_shacl.py`'s `merge_shapes_dedup`
  instead picks ONE definition by precedence; neither is an override, and the comments described a
  mechanism that does not exist.
  It did not matter, because **every URI those four pinned is already pinned by the composed
  module's own `cdifd:CDIF<Profile>ConformsToShape`**, which lives in that module's `rules.shacl`
  and so travels with the `$ref` graph -- `discovery/2.0` from `cdifDiscovery`,
  `data_description/2.0` from `cdifDataDescription`, and so on, all at `sh:Warning`, plus `core/2.0`
  from the generic shape. **The proof was already in the tree:** `DiscoveryDataDescription`'s
  redeclaration had NEVER loaded, because `gather_rule_files` gates on the literal string
  `"sh:NodeShape"` and that file held a `sh:PropertyShape` and nothing else -- yet its bundle still
  demanded the full correct set. A dead rule that cost nothing, which is the one variety this
  register had not recorded.
  **That gate is still there and is now correct everywhere by accident:** after this change no
  `rules.shacl` has property shapes without a node shape (`xasOptional` has neither), so skipping is
  right in every current case. It stays a trap for the next PropertyShape-only file.
  Measured with a 16-case harness -- four composites, omitting each required profile URI in turn
  plus a case declaring all of them, run against emitted bundles before and after. **Flagged 15 of
  15 on BOTH sides**, which is the check that nothing went silent, and `omit nothing` clean on both.
  What improved: the finding now **names the omitted URI in 15 of 15 cases, against 12 of 15
  before**, and total findings fall **24 -> 15** -- the 9 removed ones were duplicates whose
  messages named the WRONG VERSION, `DiscoveryDataDescriptionStructure`'s reciting `core/1.0` ...
  `data_structure/1.0` and `cdifComplete`'s `/1.1`, while both pinned `/2.0`. A record missing
  `data_structure/2.0` was told to declare `data_structure/1.0`.
  Deleting `CoreDiscovery`'s copy made one diagnostic WORSE before it was fixed: that message named
  `core/2.0` and the generic one did not, so a missing core went from named to unnamed. The generic
  message now names the URI -- **edited in both byte-identical copies**, since changing one would
  have recreated a differing-definition collision one line after removing one.
  **`conformance.shacl` is not an option for this, though CLAUDE.md says that is where a
  profile-conformance advisory belongs:** it appears **0 times in `build/register.json`**, so the
  postprocessor never publishes it and the `cdifCodelist` / `cdifConceptScheme` / `cdifAccess`
  advisories are enforced by `validate_shacl.py` alone. Moving a pin there deletes it from the
  authoritative bundle.
  The check that this cut nothing else is label-level, not count-level: **197 distinct shape names
  across `_sources/**/rules.shacl` before and after, 0 gone and 0 new**, the only delta being that
  URI's file set going 6 -> 2. Gates unchanged at 168/0/0 and 133 of 133.
  Two gaps this surfaced and did not touch: **`cdifNIAID` demands only `core/2.0`** -- no
  `niaid/1.0` and no `discovery/2.0`, though its example declares all three -- and `xasDocument`
  gets its whole set (`core`, `discovery`, `data_description`, `data_structure`, `xasCore/1.2`)
  purely by composition, which is the mechanism working as intended and worth copying rather than
  re-pinning.
  **Consolidating onto `definedTerm`'s copy was the obvious fix and would have lost coverage** --
  its SPARQL VALUES list does not include `schema:roleName`, where `agentInRole`'s DefinedTerms
  sit, nor `schema:alternateName`, where `spatialExtent`'s do. Widening that list to cover every
  consumer is the same unmaintainable move as a type-list target, so both files keep their own
  `sh:targetClass`. `cdifd:termLabelProperty` is still shared by all three and that is fine: the
  three definitions are byte-identical, so merging them is a no-op -- it is a shared URI with
  *differing* definitions that is the defect, not a shared URI as such.

- **A rule can ask for the wrong property and look like a data problem for as long as nobody
  counts.** `schemaorgProperties/instrument` required `schema:category` for an instrument's
  classification, so `exampleCDIFxas` reported four warnings against four instruments that were
  all correctly classified -- in `schema:additionalType`, as controlled-vocabulary IRIs
  (`xas:xraymonochromator`, `nxs:base_classes/NXinstrument.html`). Measured 2026-11-06 across every
  mBB example: of 21 instrument nodes, **14 carry `additionalType` only, 3 `category` only, 1 both,
  3 neither**, and the schema declares both properties. A rule satisfied by 4 of 21 instances is
  not catching a widespread defect, it is describing a convention nobody adopted. Now
  `cdifd:instrumentClassified`, a second NodeShape over the same target with an `sh:or` across the
  two paths -- separate rather than a node-level `sh:or` on `cdifd:instrumentNode`, because the
  `sh:severity` that would need would also demote that shape's `sh:Violation` name rule.
  **Count the corpus before concluding the records are wrong.**

- **A type-selected shape over-reaches downward too: `schema:Dataset` catches the files inside a
  zip.** The mirror of the `schema:Action` case below, found 2026-11-06 in the Astromat record in
  `doc-discoverydatadescription`. `cdifd:CDIFDatasetMandatoryShape` selects every `schema:Dataset`
  minus catalog records and minus provenance references, so a zip distribution listing its
  components as `schema:hasPart`, each typed `schema:Dataset`, had an identifier, a licence, a
  `dateModified` and a landing page demanded of every component -- 8 of that record's 11
  violations, against a distribution whose own description says the components "are not
  individually accessible". The only way to satisfy it was to invent metadata for a file nobody
  can fetch. Now excluded, and scoped to parts of a **distribution** rather than to every object
  of `schema:hasPart`: `hasPart` carries several meanings here, and a member dataset of a
  collection IS an independently documented resource. The test that distinguishes narrowing from
  disabling is the same bare node in two positions -- as `hasPart` of the collection it must still
  raise, as `hasPart` of the distribution it must not.
  **That exclusion was one step deep until 2026-12-16, and "inside a bundle" is not one step.** It
  read `?dist schema:hasPart ?this`, so a Dataset-typed file in an archive *inside* the archive was
  not excluded, and the collection rules of 2026-12-07 then claimed it: the inner archive, if typed
  `schema:Dataset` or `schema:Collection`, looked like a collection and its files like members (an
  identifier, a licence and an address demanded of each); typed `schema:MediaObject` alone, its
  file was read as a documented dataset (`dateModified` as well). The same held one step below a
  collection part typed `schema:DataDownload`. The JSON Schema accepts all of these. The test is
  now `?bundle schema:hasPart+ ?this` with `?bundle` a `schema:distribution` value or a
  `schema:DataDownload`, in the eight targets that select datasets or parts: cdifCore, cdifManifest
  (3), cdifComplete, cdifProvenance, CoreDiscovery and cdifAccess. The last two had no
  bundle exclusion at all, so cdifAccess demanded an ODRL policy of a file in a flat zip. Probed
  with 7 bundle cases (27 Violations before, 0 after) and 10 collection and root cases (identical
  before and after); the 16 profile bundles report the same results over this repo's examples
  either side, which have no nested archive. **Collection members are a different case and are
  checked at every depth on purpose**, by the Manifest schema (`resourcePartItem` recurses) and by
  `CDIFCollectionMemberShape` alike.

  **`schema:hasPart` is cdifManifest's alone** (maintainer decision, 2026-12-16). cdifCore neither
  declares nor checks it, on the dataset or on a download, and a record that carries one without
  using the Manifest profile is not invalid: the property is ignored. Three things moved to make
  that true. `dataDownload/schema.yaml` lost the `else` that required `schema:hasPart` of every
  download typed `schema:Collection` (cdifCore `$ref`s that block, so cdifCore was reading it);
  cdifManifest restates it on `$defs/DataDownload` for the downloads a part carries.
  `CDIFCollectionDownloadHasPartShape` went from `dataDownload/rules.shacl` to
  `cdifManifest/rules.shacl`, and `CDIFCollectionMemberShape` from cdifCore to cdifManifest, with
  its property shapes written out inline, because cdifManifest does not compose cdifCore and a
  `rules.shacl` may not name a shape another file defines. The inline copy drops the two creator
  *value* checks the cdifCore shapes carried: the Manifest schema does not declare `schema:creator`
  on a part. **What cdifCore keeps are the exclusions**, and they are what "ignored" means in
  SHACL: `CDIFDatasetMandatoryShape` still has to say that a member, or a file in a bundle, is not
  the documented dataset, or its type-selected target claims them. Do not delete those filters as
  leftovers. Probed over 22 records and five bundles: `cdifCore`, `CoreDiscovery` and `xasDocument`
  report nothing on any part; `cdifComplete` is identical before and after; `cdifManifest` alone
  gains the member checks, which it never carried while they lived in cdifCore. Still in
  cdifCore: a download typed `schema:Collection` may omit `schema:contentUrl`, and the dataset then
  owes a `schema:url`. That is the bundle marker, not its contents.
  **Decided the same day: a record that carries `schema:hasPart` is to be tested against
  cdifManifest by the conformance test, whatever it declares.** Here that is the presence rule in
  `cdifManifest/conformance.json` plus `CDIFManifestConformsToShape`, both unchanged. It was not
  yet true in `CDIF/validation` when this was written: `ConformanceValidate` validates declared
  profiles only, so a record with members that declares `core/2.0` alone reported
  `DETECTED BUT NOT DECLARED: manifest/2.0` and ran no Manifest rule. Check that repo's log
  rather than this sentence.

- **One line in `deep_merge` decided what a composite enforces, and it was throwing constraints
  away.** Found and fixed 2026-11-07; it had eaten two separate families of constraint, recorded
  here as two unrelated traps until the cause turned out to be shared. `_deep_merge_inner`, with
  `in_properties=True`, **replaced** the base property definition outright whenever the overlay
  "looked complete" (carried `type`, `oneOf`, `anyOf`, `allOf` or `$ref`). Replacing is right when
  the two state different *shapes* -- `cdifCore`'s `schema:distribution` is an `anyOf` and a
  domain profile's is a `oneOf`, and combining those produces a schema nothing satisfies. It is
  wrong when they state the same shape from different angles, and a full resolve did that 18
  times: **7 lost information, every one of them `@context`.**
  What was lost. Every module states the record's `@context` as a plain object of prefixes, so in
  a composite only the last module merged survived. `cdifCore` pins `schema`, `dcterms`, `dcat`,
  `prov` and `spdx` and *requires* the first four be declared -- **none of that reached any
  composite**, so the `schema` = `http://schema.org/` pin the namespace section above calls
  load-bearing was decorative in every profile a record actually declares. `CoreDiscovery` kept
  `cdifDiscovery`'s block, `xasDocument` kept `xasOptional`'s, `cdifNIAID` kept `niaidDataset`'s.
  Separately, a base holding nothing but accumulated `{contains: ...}` entries was replaced by
  another module's `{items, minItems, type}`, which is how `DiscoveryDataDescription` came to
  demand `data_description/1.1` and forget that it also composes core and discovery.
  The fix is two rules beside the existing `contains` and `items` cases. **Plain object schemas
  merge instead of choosing** (`_is_plain_object_schema`: `type: object` with `properties` and no
  `oneOf`/`anyOf`/`allOf`/`$ref`/`not`/`if`/`then`/`else`), with `required` as the **union** --
  the generic merge did not do that until 2026-12-03, when `required` became a union in every
  merge -- a partial `subjectOf` patch in `cdifDiscovery` had been erasing `cdifCore`'s catalog-record
  `required` from all five composites that compose both. And **a `contains`
  survives a replacement** (`_contains_entries`), because it is a separate constraint rather than
  part of the shape. A property that really is a choice between shapes still replaces, which is
  what keeps the `distribution` case working.
  Measured: the composite artifacts changed and nothing else; **30 pins gained, 0 lost**; 4 cases
  that the pre-fix artifacts accepted and the post-fix ones reject (a required prefix removed, a
  prefix bound elsewhere, a record declaring one of three profile URIs -- the last two in
  `xasDocument`, which the pins could not reach at all before). `validate_examples.py` 141/141 and
  `test_fail_cases.py --strict` 111/111 either side. The one example that broke was genuinely
  wrong: `exampleCDIFDataDescription_widesimple_minimal.json` declared no `prov` prefix, which
  `cdifCore` has required all along.
  **A block added in parallel keeps the old output until someone regenerates it, and only
  `main` checks.** The fix was cut from a branch that predated `cdifNIAID`, so after the merge that
  composite still carried pre-fix output -- `niaidDataset`'s three prefixes and none of
  `cdifCore`'s five -- and the PR was green throughout, because a pull request regenerates only
  the reverse-`$ref` closure of its own change set. The unconditional `--all` on push to `main` is
  what catches this, which is the whole reason that asymmetry exists. After merging anything that
  changes the resolver, run `--all` against `main` itself rather than trusting the PR.
  **The check for any of this is a wrong-value instance, not a grep.** Validate
  `{"@context": {"<pfx>": "urn:wrong"}}` and look for a `const` error whose path ends
  `@context/<pfx>`, descending into `error.context` -- most class targets here are `anyOf`, so the
  real error is never the top-level one. A constraint that does not survive the merge reports
  nothing and reads exactly like a constraint that passes.

- **The viewer's gallery rots silently, and a declared profile can be attributed to the wrong
  module.** Both 2026-11-06. `SAMPLES` in `tools/cdif_viewer_app.py` pointed four entries at
  `validation/main/converters/...`; the converters moved to a repo of their own
  (`Cross-Domain-Interoperability-Framework/converters`, that repo's `e5fe741`), so a quarter of
  the gallery 404ed -- and because a remote sample is deliberately not fetched at boot, nothing
  said so until someone clicked one. Repointed. Separately, and NOT FIXED: `load_modules` maps
  `manifest/1.1` to the module labelled **Data Structure**, because `cdifDataStructure/schema.yaml`
  pins `data_structure/1.1` AND `manifest/1.1` while `cdifManifest` pins only the latter, and the
  sorted directory scan reaches `cdifDataStructure` first. No module labelled Manifest is in the
  map at all, so a `manifest/1.1` record is rendered and validated as Data Structure. On the same
  date `render_validation` was split into `render_violations` (top of page) and
  `render_advisories` (foot): one list under one summary buried the finding that needs acting on
  among dozens of recommendations -- the minimal `DiscoveryDataDescription` example reports 30
  advisory findings and no violation.

- **A tool nobody runs in CI rots in platform-specific ways, and the gate's own summary line
  hid it.** `validate_examples.py` read each example with a bare `open()`, so the platform
  default applied: cp1252 on Windows, which has no mapping for `0x81` or `0x9d`. Two
  `niaidProperties/niaidDataset` examples carry those bytes, so they raised `UnicodeDecodeError`
  before validation ran. The tool counts a read failure as an **error**, not a **failure**, so the
  summary read `159 passed, 0 failed` -- and the convention in this file, treat anything but
  `0 failed` as yours, gave no signal, because the number it reports was never wrong. Both
  examples were valid all along: fixed 2026-11-12, now `161 passed, 0 failed, 0 errors`. Nothing
  changed verdict; two examples came back into the gate. **Read the error count, not just the
  failure count.** Linux CI defaults to UTF-8, so this could only ever surface locally -- the
  inverse of the filename-case trap above, and the reason that heuristic cannot be trusted one
  way: a green CI run does not speak for a contributor's local gate. The same bare read was in
  `generate_property_tree2.py:400` and `augment_register.py:17`, fixed in the same pass; neither
  was a present defect, because 0 of 86 `resolvedSchema.json` fail a cp1252 read (a UTF-8 em-dash
  is `e2 80 94` and cp1252 defines all three bytes, so it mojibakes rather than crashing).

- **`generate_property_tree2.py` regenerated every workbook on 2026-11-25, and the caution this
  entry used to open with ("you should still not regenerate the workbooks") is spent.** It was
  about row-count explosion and the openpyxl round-trip, neither of which turned out to be a veto:
  the duplication profile is the honest check and it stayed in band, and the round-trip left all
  **60** hand-curated sheets across the five existing workbooks byte-equal in content. What the
  pass cost was five generator changes, below, and what it bought is a workbook for all **15**
  blocks plus one in each of the **14** release targets. Two separate things follow, and conflating
  them wastes the fix. It had been dead since
  **2026-05-28, 804 commits**: `3c2f5291b9` rewrote its targets to the `Basic*` directories and
  changed the workbook basenames to `Basic{Discovery,DataDescription}_properties.xlsx`, names that
  have **never existed** (`git rev-list --all --objects` finds 0 objects for either), so
  `existing: True` met `os.path.exists() == False` and it silently created a new workbook beside
  the real one; then `9ea41db485` renamed the directories and it died outright with
  `FileNotFoundError`. Targets are now discovered by scanning for `resolvedSchema.json`, and the
  workbook by globbing `*_properties.xlsx` -- **never** `<dirname>_properties.xlsx`, because the
  names in the tree do not follow that pattern: `CDIFDiscovery_properties.xlsx` and
  `CDIFDataDescriptionProfile_properties.xlsx` under `cdifCompositeProfile`, and a name-derived
  path misses both and duplicates them. That is the mistake `3c2f5291b9` made; do not reinstate a
  hardcoded table. **"the two that exist" was this sentence's own wording until 2026-11-25 and was
  wrong as a repo-wide count** -- it was true of `cdifCompositeProfile`, which is the only place
  the tool looked. There were **5**: the other three, under `cdifProfile`, were `cdifCore`,
  `cdifDataDescription` and `cdifProvenance`, and they had no target entry at all -- `cdifCore`'s
  `propertyTree_2` was still 12 columns wide, from a `MAX_DEPTH` of 5, and the other two had no
  such sheet. There are **15 now**, one per block, because `discover_targets` walks both profile
  families and the 2026-11-25 pass created the ten that were missing. **Both of those numbers are
  the kind this file keeps getting wrong, so count the directory rather than reading either.** The
  glob raises rather than guess if a directory ever holds two matches, and it spares any
  hand-maintained sibling whose name does not end `_properties.xlsx`. The three that used to be
  such siblings -- `cdifCorePropertiesBrief.xlsx` and the two `*_schema_summary.xlsx` -- were
  **moved to `archive/profiles/` on 2026-11-25**, byte-identical, because no tool generated or read
  them and they carried no record of which schema vintage they described, while sitting in the same
  directories as the regenerated files. The glob is why they could go stale invisibly and why
  moving them changed no behaviour: `--profile all` still finds 15 targets.
  **The hand-made per-type sheets INSIDE the five workbooks were left alone**, deliberately. Moving
  a worksheet is not a `git mv`; it needs an openpyxl rewrite, which is exactly what truncates the
  non-cell content described below.
  **Fixing the plumbing was not fixing the output, and that gap lasted one PR.** #86 made the tool
  execute; its tree was still wrong, because the walker read only `type` and resolved nothing.
  `resolve_schema.py` resolves EXTERNAL refs into `$defs` and leaves the internal ones, so a
  composite's `resolvedSchema.json` is full of `{"$ref": "#/$defs/Identifier"}` -- no `type`, so
  every one classified as `unknown` inside an `anyOf` or fell through to the bare-name fallback.
  Measured that day: `CoreDiscovery` regenerated to **224 rows against the committed 981** with 50
  `unknown` cells, `schema:identifier` printing as `unknown` / `string` instead of expanding to
  `@type`, `schema:propertyID`, `schema:value`, `schema:url`. **A row count is exactly the kind of
  green result that reads as success**, and it was reported as verification.
  Fixed 2026-11-12 in three layers, each exposed by removing the one before it: `deref()` for
  internal `$ref`s (50 unknown -> 31, 224 rows -> 927); `expand_union()` to splice a nested
  `anyOf` -- the shared `$defs` nest, `cdifConceptOrTermOrString` wrapping `cdifConceptOrTerm`'s
  own union -- which took it to 0 unknown, deduplicating members because flattening surfaces the
  same arm twice; and `merge_allof()`, a **display-only** shallow merge, because 18 properties
  across the six composites (`schema:distribution`, `schema:variableMeasured`,
  `prov:wasGeneratedBy`, `dcterms:conformsTo`, `schema:measurementTechnique`) are a bare `allOf`
  of object members plus constraint-only members, sometimes with the real union inside one member.
  Deeper expansion then made a **latent `IndexError` reachable** at `r[opts_col] = t` in the
  type-as-list branch -- the one write of `opts_col` that no guard covered, unreachable until the
  tree got deep enough. `resolve_schema.py` still owns real `allOf` composition; this merge takes
  the first member to supply a keyword and never intersects two unions.
  **Do not read the new row counts as bloat.** 2081-5244 per composite against the committed 981,
  and the honest check is the duplication profile, not the total: the **committed** sheets are
  already **78% identical rows** (981 rows, 213 distinct), because the tool re-expands shared
  shapes at every use site down to `MAX_DEPTH`. Fresh output is 87-88%, the same character, larger
  because the schema grew over 804 commits and the walker now reaches shapes it used to abandon.
  `schema:identifier` now matches the committed expansion exactly, the one delta being
  `schema:propertyID` as a CHOICE -- a real schema change since May, not a regression.

- **`add_sheet_to_existing` used to corrupt-then-abort on Windows.** openpyxl holds the source
  archive open past `wb.close()`, so the `os.remove()` of its temp copy raised `WinError 32`
  **after** `wb.save()` had already written the destination -- leaving one workbook modified and
  the run aborted partway down the target list, which looks like a crash and is really a partial
  write. Fixed 2026-11-12 by loading from an in-memory copy, which needs no temp file and holds no
  handle. Note what the tool still does: it round-trips the **whole** workbook through openpyxl, so
  anything openpyxl does not model is lost from every other sheet. **"Measured harmless because
  neither live workbook carries charts or images" was measured on the two composite workbooks --
  the only ones the tool then targeted -- and it does not hold.** Settled 2026-11-25:
  `cdifProfile/cdifCore/cdifCore_properties.xlsx` carries two hand-written TextBox legends
  (`xl/drawings/drawing1.xml`, `drawing2.xml`) explaining the suffix conventions, one on
  `propertyTree` and one on `propertyTree_2`.
  **The failure is not a clean drop, which is why it would not have been noticed.** Measured on
  openpyxl 3.2.0b1: a plain load/save preserves both drawings, but the tool's own
  delete-then-recreate of a sheet **deletes that sheet's drawing outright** (and the recreated
  sheet moves to the end of the sheet order), while the drawing on an **untouched** sheet survives
  as a file with **only its first text run** -- `'[..]'` in place of
  `'[..] -- value is an array (JSON list)object -- value is an object, properties not expanded
  here.'` A truncated legend reads as an intact one.
  Cell content is unaffected, and that is the distinction to hold onto: 60 of 60 hand-curated
  sheets came through with identical rows and identical label sets. It is the **non-cell** content
  that goes. So the legend now ships as cells on the `notes` sheet, where regeneration cannot
  truncate it. Before pointing this tool at a workbook someone has formatted, check
  `xl/drawings/`, `xl/media/` and `xl/charts/` in the zip -- `openpyxl.load_workbook` will not tell
  you, and a diff of cell values will not either.
  **The `notes` sheet churns by design, so a regeneration diff is not evidence of a schema
  change.** Checked 2026-11-25 with `PYTHONHASHSEED` 1 against 999: `propertyTree_2` is
  **byte-stable** (309 rows, identical hash -- no set-ordering nondeterminism of the kind
  `convert_for_jsonforms.py` had), and of the `notes` rows the **only** one that moves between
  two runs at the same commit is `Generated (UTC)`. (33 rows in the ten mBB workbooks that hold
  only generated sheets and in all 14 release ones; 46-55 in the five that also carry
  hand-made sheets, which the notes sheet lists and flags as unverified -- so a row count
  differing between workbooks is that section, not drift.) Across runs at *different* commits
  `Repository HEAD at generation` and `Generator commit` move too. So re-running the tool always
  produces a diff in all 15 workbooks even when no schema changed; the committed artifacts stay
  honest because they record the HEAD that was current when they were generated, and nothing under
  `_sources` changed afterwards. **Do not regenerate to "check for drift"** -- that is what
  re-reading the `notes` sheet is for. Nothing in CI covers this tool, so the stability above is
  measured, not enforced.

- **A walker written against COMPOSITES is wrong for MODULES, and the thin output reads as a
  small block rather than a broken walker.** Settled 2026-11-25, generating a spreadsheet for every
  block instead of the two composites that had one. `collect_root_properties` walked root
  `properties` plus root `allOf`, which is sufficient for a composite **only** because
  `deep_merge` always lands a module's slice in the root `allOf` -- a property of the resolver, not
  of JSON Schema. A standalone module carries its own applicators at the root: `cdifDataStructure`
  has root `if`/`then`/`else` and **no `allOf` at all**, so the whole module rendered as **3 rows
  and 5 labels**, and `cdifAccess` has a root `anyOf`. It now walks every root applicator
  (`ROOT_APPLICATORS`): cdifDataStructure **3 -> 2034 rows, 5 -> 188 labels**, with the other eight
  modules and all six composites unchanged in the properties they collect.
  Separately, `resolve_node` now treats a node with `properties` and no `type` as an object --
  `merge_allof` and `merge_refinement` already `setdefault` that for the nodes they build, so a
  node reaching neither kept no type and `emit_property`, which dispatches on `type == "object"`,
  dropped it to the bare-name fallback with its children unexpanded. `cdifAccess` is the measured
  case: a **refinement** module, so `schema:subjectOf` is `{properties: {...}}` with no type.
  **6 -> 148 rows.**
  **Both of those feed release repos** (`profile-datastructure`, `profile-access`), so a 3-row and
  a 6-row spreadsheet would have shipped as published artifacts describing nothing.

- **Two constraints were invisible to the tree, and only a label-level diff against a
  HAND-EDITED sheet found them.** Same pass. `cdifCore`'s `propertyTree_2` was hand-maintained
  (212 rows at 12 columns, predating `MAX_DEPTH` 6), and 23 of its 82 labels had no counterpart in
  the regenerated sheet. Twenty-one were the source's own typos (`schem:httpMethod`,
  `schemaWebAPI`, `string(date0`, `--[ CHOICE]`), formatting variants, renderings the generator
  makes more precise, or claims the schema does not make -- `@type (contains schema:Action)` and
  `(contains schema:DataFeed)` are `contains` consts **nowhere** in cdifCore, and
  `schema:dateModified -- string(date)` over-claimed a format the schema does not declare
  (`sdDatePublished` does carry `format: date`, and renders correctly). **The remaining two were
  real, and both were repo-wide:**
  - `contains_pin` now reads the **sealed-reference** shape as well as a direct const. The catalog
    record's `schema:additionalType` pins `dcat:CatalogRecord` through
    `contains.properties.@id.const`, which nothing read -- so a load-bearing constraint
    (`ConformanceValidate.extract_conforms_to` **skips a node that lacks it**) appeared nowhere.
    It is applied from a wrapper, `emit_property` -> `emit_property_rows`, because a `contains`
    applies whatever the value's type is and the body returns from a dozen places.
  - `type_option_label` now names the other permitted `@type` tokens. **A typed object's `@type`
    is never emitted as a property row** -- the pin goes in the parent row's options column and
    `@type` is then excluded from the children -- so an `enum` there had nowhere to appear.
    `Organization` pins `schema:Organization` and permits nine subtypes besides
    (`schema:FundingAgency`, `schema:Consortium`, ...), which the hand sheet recorded and the
    generated one silently dropped. (That enum was removed on 2026-12-16: `Organization` now
    requires `schema:Organization` and accepts any token beside it, as `person` does.)
  The lesson is the diff, not the two fixes: **a label-level comparison against older, even
  sloppier, output is what surfaced them**, and a row count would not have. Check each unmatched
  label against the schema before writing any of them off as stale -- most were, and two were the
  tool's.

- **A profile can declare properties outside `properties`, and a walker that reads only that
  keyword loses them without a trace.** `cdifDataStructure/schema.yaml` declares
  `properties: ['@context']` and nothing else -- every structure term it defines lives under its
  root `if`/`then`/`else` or in `$defs`. `deep_merge` hoists a module's root `properties` into the
  composite's root `properties` and appends the module's own `if`/`then`/`else` as a member of the
  composite's root `allOf`, so in a composite the whole slice arrives inside `allOf`.
  `generate_property_tree` read `schema["properties"]` only, so it saw none of it. Measured
  2026-11-13: 8 properties and 9 `$defs` (`DimensionComponent`, `MeasureComponent`, `ForeignKey`,
  `IsStructuredByProperty`, ...) reachable only via `allOf` in `DiscoveryDataDescriptionStructure`,
  the same 9 in `cdifComplete` and `xasDocument`, and 0 in `CoreDiscovery` and `cdifNIAID` -- which
  is exactly the three that compose `cdifDataStructure`. The tell was two trees being
  **byte-identical**: `DiscoveryDataDescriptionStructure` and `DiscoveryDataDescription` agreed to
  the byte because their `properties` really are identical and the only difference between the two
  schemas is one `allOf` member. Fixed by `collect_root_properties`.
  Three things that fix needed, each invisible until the one before it was in place:
  **a depth budget of its own** (`APPLICATOR_DEPTH`, 12) -- the dataset-level properties sit five
  applicators down (`allOf` -> member -> `then` -> `allOf` -> `anyOf`), so reusing `MAX_DEPTH` 6
  ran out one level short and collected nothing while looking like a working change;
  **`resolve_node` on the base before merging** -- root `schema:distribution` is
  `{type, items: {allOf}}`, and the union that defines a distribution only surfaces once that is
  flattened; and **distributing a refinement into every arm of that union**, because
  `emit_property` reads `anyOf`/`oneOf` in preference to `properties`, so a refinement merged only
  into `properties` renders nowhere. `cdi:isStructuredBy` is not a new property at all -- it is a
  refinement of a `schema:distribution` that `cdifCore` already put at the root -- so the obvious
  half of the fix (union the new names) surfaces the dataset-level structure and still publishes a
  tree with no `cdi:isStructuredBy` in it, looking finished.
  **The regression gate that matters is the three composites that should NOT change.**
  `CoreDiscovery`, `DiscoveryDataDescription` and `cdifNIAID` are byte-identical before and after;
  the other three gain the slice. `unknown` cells stay 0 everywhere.
  **The size that fix exposed was not the slice, and the first explanation of it was wrong.**
  The three grew to ~50k rows (`DiscoveryDataDescriptionStructure` 3980 -> 50223, 1.8 MB) at
  98% repeated rows, 794 distinct. #90's own description blamed `schema:distribution`, "whose two
  union arms each re-expand the `cdi:isStructuredBy` subtree". Measured properly on 2026-11-14:
  `cdi:isStructuredBy` appears **6 times in the whole sheet**, `cdif:has_PrimaryKey` 25. 76% of
  the rows are in the three deepest columns (10795 / 9321 / 17869 at cols 11-13) and the repeats
  are generic leaves -- `object reference` 3392 times, `string` 1816, the `skos:Concept` type row
  1304. The deeper tree did not add breadth; it reached a depth at which shared-shape re-expansion
  dominates. **Attribute a row count to a property before naming a cause in a commit message.**

- **The recursion guard was path-local, and making it accumulate is only safe if it keys on the
  SHAPE.** Settled 2026-11-14. `visited_types` was a frozen set of `@type` tokens threaded down
  (`visited_types | {tc}`), so it stopped a cycle but let every shared shape be re-expanded at
  every sibling position. Sharing one accumulating set per root property is what collapses the
  sheet: `DiscoveryDataDescriptionStructure` 50223 -> 4016 rows, 1.8 MB -> 0.16 MB, and the two
  composites that never had the slice shrink too (`CoreDiscovery` 2081 -> 1271). Depth truncation
  is strictly dominated -- `MAX_DEPTH` 4 gives 12372 rows AND fewer distinct rows (566) than
  sharing does (725), so do not reach for it. Sharing across the whole sheet instead of per root
  property is worse than it looks: 1170 rows but only 396 distinct, and the first property walked
  absorbs every shared shape, so the output depends on property order.
  **Two traps in doing it, the second of which read as a success.** Silently returning at the
  guard makes an elision indistinguishable from an absence, which is the same defect as the entry
  above one layer down, so an elision now emits `(see <type> above)` -- `elision_row`. And keying
  that guard on the `@type` token **lost 7-11 labels per composite while every check passed**:
  `schema:temporalCoverage` is a union of three arms that all pin `time:ProperInterval` and carry
  different properties, one with `time:intervalStartedBy`/`intervalFinishedBy` and another with
  `time:hasBeginning` and its whole `time:inTimePosition` subtree, so arms 2 and 3 were elided and
  pointed at arm 1, which does not contain their content. The pointer was false and the entire
  `time:` family, plus `schema:line`, `schema:value` and an xas `enum`, left the sheet. A
  same-token-different-shape union is not exotic here. `ExpandedShapes.key` is therefore
  `(type token, sha1 of the properties that would be emitted below it)`.
  **The check that catches this is label-level, not count-level.** "Pointers all resolve to a type
  expanded in the same block" passed throughout the broken version, because arm 1 *was* expanded;
  what fails is asking whether any label present before is now absent from the sheet entirely
  (0 of 6 composites, against 7-11 each before). Distinct (column, label) pairs still fall --
  794 -> 725 on that composite -- because a label may now be printed at fewer depths; no label
  disappears. Pointers always resolve upward (a shape is recorded only once expanded, so the
  expansion precedes every pointer to it), and a shape is claimed only where children are really
  emitted, so a depth-truncated site cannot claim one and leave a later site pointing at nothing.

- **The JSON Forms schema was 60 MB because every `$ref` is inlined, and the premise that it had
  to be was wrong.** Settled 2026-11-23. `inline_refs_and_merge_allof` resolves every `$ref`, which
  gives one copy per **use site**, so a shared shape is re-emitted everywhere it appears. In
  `xasDocument` that was 15599 subtrees over 2 KB of which only 214 were distinct — **98.6%
  repeated**, one shape appearing **1554 times** — and the entire 18.4 MB of compact JSON sat under
  a single property: `schema:distribution`, whose `items` carry `cdi:isStructuredBy` at three
  positions at 6.01 MB each. Not recursion (every recursive property nests at most **one** level)
  and not breadth (34 root properties, fewer than `CoreDiscovery`'s). The differentiator is simply
  that `CoreDiscovery` does not compose `cdifDataStructure` and is 128 KB, 470× smaller.
  `hoist_shared_subtrees` now puts each repeated shape in `$defs` once: **60.3 MB → 0.267 MB**.
  **"JSON Forms needs a self-contained schema" is false**, and that claim is what made this look
  structural rather than fixable: the converter already kept recursive `$defs` as named `$refs`
  because inlining them cannot terminate, and the shipped schema carried **2804 internal `$ref`
  occurrences** (`#/$defs/Concept` 2048 times) before any of this. The renderers resolve them.
  **The check that this is lossless is re-expansion, not a size number** — expand the hoisted refs
  and compare to the pre-hoist tree; identical for both profiles. A size win plus a green gate
  proves nothing here, because `validate_examples.py` never reads the form schema.

- **A uischema scope that does not resolve from the schema root is almost certainly fine — do not
  "fix" it.** 36 of them do not: 12 of 12 in `CoreDiscovery` and 24 of 24 in `xasDocument`, and
  **every one sits inside an `options.detail`, none outside one.** A detail renderer resolves its
  inner scopes against the ARRAY ITEM, so `#/properties/schema:affiliation/properties/schema:name`
  inside the creator array's detail means `creator/items/properties/schema:affiliation/...`, which
  exists. Deleting them would remove working controls (the affiliation and role fields, the bounding
  box, `schema:contentUrl` / `schema:encodingFormat` / `dcterms:conformsTo` on the distribution
  detail). **That re-basing is also the subtle half of the hoisting above.** Protecting the literal
  scope path is not enough: it leaves the `items` beneath it unprotected, and the first version
  hoisted `xasDocument`'s `schema:contributor` `items` into a `$ref` — 1 of 23 detail-bearing
  arrays, the one position where a detail renderer would have had to resolve one. The root-only
  scope check reported **0 newly broken** throughout, and was right about what it measured.

- **`convert_for_jsonforms.py` had no regenerate-twice gate, and emitted `$defs` in set order.**
  `_recursive_def_names` returns a `set`, and iterating it directly ordered `$defs` by set-iteration
  order, which varies between processes under hash randomization. Two runs on identical input
  differed by **4146 lines**, and `generate-jsonforms.yml` committed that churn into a 60 MB
  artifact on every push. One `sorted()`. It presented as *drift* — regenerating with the unmodified
  tool against an unchanged tree moved 3175 lines, which reads exactly like the pre-existing drift
  CLAUDE.md tells you to split into its own commit; the tell is that insertions equalled deletions.
  **Run the generator twice and compare before concluding a diff means anything.** `geochem` has a
  required `Regenerate twice and compare` check; `check-schema-drift.yml` here covers
  `resolve_schema.py` and `regenerate_schema_json.py` only, not this tool.

- **A `Building blocks postprocessing` commit rewrites ~190k lines per push and about 97% of it
  is reordering. Do not read one as a change.** Measured 2026-11-23. The last 12 such commits moved
  **2,278,436 lines** over eight days, and the shape is always the same: 500-1100 files,
  insertions within a hundred of deletions. It is self-generated, not source-driven --
  between `71bbb3eb9` and `da6572b266`, **0 files under `_sources` changed** (the only commits
  between them touched `build/jsonforms`, `tools/` and docs) and the postprocessor still rewrote
  962: 337 `.json`, 294 `.txt`, 163 `.yaml`, 86 `.md`, 79 `.ttl`.
  **Semantically the output is equivalent apart from build provenance**, and establishing that takes
  three passes, because the obvious test fails for an uninteresting reason. `build/bblocks.ttl` has
  the same 8198 triples either side but is **not** `rdflib.compare.isomorphic`: 98 triples differ,
  which are the per-block `modified` dates and `hasVersion git:<sha>`. Drop those predicates and it
  is *still* not isomorphic -- 7 triples remain, a `prov:Activity` for the build run carrying
  `startedAtTime`, `endedAtTime` and `used`, whose subject is hashed per run, so the differing
  subjects are URIs that isomorphism cannot reconcile. Only after excluding those is the rest
  identical: **6784 triples in common, 7 either side**. So of 4328 changed lines in that file, about
  98 triples' worth are real and the remainder is blank-node serialization order -- the same values
  under `schema1:additionalProperty` emitted in a different sequence, which also propagates into the
  86 generated `index.md` files that embed Turtle and into `build/tests/report.json` (55k lines) and
  `report.html` (33k).
  Across the whole commit only **5816 of 196714 changed lines (3.0%)** match a stamp pattern.
  **The fix is not available here.** The ordering comes from rdflib's Turtle serializer inside
  `opengeospatial/bblocks-postprocess`, which this repo calls as
  `validate-and-process.yml@master` -- the same position as the `Add & Commit` race recorded above,
  and the same conclusion: it belongs upstream. The structural option is the one already named for
  that race, stopping the push of `build/` to `main` (`deploy.mode` `artifact` or `branch`), and
  this is a much larger argument for it than the race was -- but it still relocates `build/`, which
  the release sync and the viewer deploy read from `main`.
  **Two things this makes harder, both of which have already bitten.** A real change to
  `build/tests/` is unreadable inside 190k lines of noise, which is the condition under which
  `convert_for_jsonforms.py`'s own nondeterminism survived for months. And `build/register.json`
  oscillates by exactly **±86 lines** on every push -- the postprocessor regenerates it without the
  `resolvedSchema` URLs and `augment_register.py` re-injects 86 of them -- which is by design and
  documented in `agents.md`, but it means a net `-86` on every postprocessing commit is normal and
  not a sign of anything.

- **`cdi:` is bound to DDI-CDI 1.1 since 2026-12-09, and that namespace does not resolve.**
  `http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/` returned 404 the day it was adopted (the DDI site
  publishes the 1.0 RDF files only), so an IRI check or a fetch of it is not a defect here. Decided by the
  maintainer (review S7/H2) because the Data Structure profile uses 1.1 changes. Three things were left on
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
- **`cdif:name` became `schema:name` on 2026-12-14, and every emitter of it is downstream.** One plain string, on RepresentedVariable, UnitType, DescriptorVariable, MeasureComponent and DimensionGroup; `agents.md` (*Names, labels and vocabulary values*) has the rule. Not yet followed when this was written: `FrameAndValidate.py` in `CDIF/validation` (`cdif:name` in `ARRAY_PROPERTIES` and `STRUCTURE_ARRAY_KEYS`), `cdifnexmetadata/emit.py`, `converters/DDI-CDI/extract_represented_variables.py`, `converters/croissant/ConvertToCroissant.py`, the release repos' examples and `XAS-CDIF`. An old record does not fail loudly: the classes are open, so `cdif:name` on a RepresentedVariable passes the schema and only draws a SHACL Warning that `schema:name` is absent. Only a DescriptorVariable, where the name is required, fails.

  **A second round the same day made several vocabulary properties and two others array-only, and that one does fail loudly.** `schema:serviceType` (webAPI and cdifOpenApi), `oa:motivatedBy`, `schema:statType`, `schema:alternateName` on a Person or Organization, `schema:encodingFormat` on a `linkRole` target and an OpenAPI media type, and `schema:license` / `schema:conditionsOfAccess` on a codelist or concept scheme reject a bare value; `schema:unitCode` rejects an `@id` reference. `dqv:isMeasurementOf` was in that list for two days and is a single value again since 2026-12-16: a quality measurement reports one measure, paired with its one `dqv:value`. 199 example values here were wrapped in one-item arrays. **JSON-LD compaction turns a one-item array back into a scalar**, so each of these names needs an entry in `ARRAY_PROPERTIES` in `CDIF/validation`'s `FrameAndValidate.py` or every framed record with one value fails a schema it satisfies. `schema:alternateName` had accepted a bare string on Person and Organization precisely because of that. The list is in `agents.md` under *Names, labels and vocabulary values*.
- **Renaming a property breaks emitters, not just schemas.** `cdif:isDefinedBy_RepresentedVariable`
  → `cdif:isDefinedBy_Variable` reached the release SHACL the same day and `cdifnexmetadata` did
  not, so every document it produced failed a rule that had not existed that morning — and its own
  test suite stayed green because a test asserted the old key. Downstream *writers* are as exposed
  as downstream *readers*; check `CDIF/cdifnexmetadata` and the converters under
  `validation/converters/` alongside the profile repos.

- **Release repos: `main` is the current release, and it is protected.** Since 2026-09-10 each
  `profile-*` / `doc-*` repo serves GitHub Pages from `main`, work happens on an `updates`
  branch, and `main` only advances by pull request (PR required, `enforce_admins: true` — with
  admins excluded the protection is decorative, since an admin just pushes past it). So the
  **merge is the release**: Pages republishes at merge time, before the tag exists. Local clones
  are on `updates`, and `tools/sync_release_repos.py --apply` writes into whichever branch is
  checked out — check first. The old `reviewRevision202606` branches are now `archive202609`.
  There are **14 sync targets** as of 2026-11-25 -- count `REPOS` in `sync_release_repos.py`
  rather than trusting a number here, which has been stale twice. They are 13 `profile-*` / `doc-*`
  clones **plus `XAS-CDIF/release`**, which is easy to miss because it is not named like the others,
  lives in a subdirectory, and sits in a different GitHub org (`CDIF-4-XAS/XAS-CDIF`, not
  `Cross-Domain-Interoperability-Framework`). Its `origin` also carries **two pushurls** -- the
  `smrgeoinfo` fork and upstream -- so one `git push origin updates` lands in both, by design.
  Three are exceptions, and the first two have `updates` on neither clone nor origin:
  - **`profile-access`** is a draft, published as `profile-access-draft` while the local clone is
    `profile-access`, so the name is load-bearing and `sync_release_repos.py` says so in a comment.
  - **`profile-provenance` is ALSO published under a `-draft` name** --
    `profile-provenance-draft` -- which this entry recorded for access alone until 2026-11-25.
    It is still in review and untagged, but **the old review branch is gone from origin**: a
    `ls-remote --heads` on 2026-11-25 showed `main` and nothing else, so the sentence that said it
    is "still on the old branch" no longer describes anything. Pages publishes from its `main`,
    which makes a push there release-affecting even though the repo is unreleased.
  - **`profile-niaid`** had `main` checked out while `origin/updates` existed; work belongs on
    `updates` like the rest.
  A clone's local `main` is routinely stale here -- six of the thirteen were 0-ahead / 2-behind
  `origin/main` on 2026-11-25, which a fetch makes newly visible and which is **not** drift. Check
  `rev-list --count` both ways, and `merge-base --is-ancestor`, before concluding anything diverged.

- **A versioned conformance URI points at Pages only while that version is current.** Pages
  serves `main`, and `main` is always the newest release — so when a newer minor version ships,
  the outgoing version's `w3id` rules must be repointed to its release tag. Miss it and
  `core/1.1/schema` silently serves 1.2: no build fails, because a 1.2 schema is a perfectly
  valid schema. `raw.githubusercontent.com` serves `text/plain`, which was measured harmless for
  every consumer CDIF has (the JSON Schema and SHACL loaders name the format rather than sniffing,
  and records carry an inline `@context`) — so **do not "fix" a tag-pointing rule back to Pages**.
  Rules live in a fork of `perma-id/w3id.org` and reach production by PR on that project's
  schedule. **Upstream moved every rule directory under `ids/` on 2026-09-04**, so a PR must
  target `ids/cdif/`; a fork that has not synced still shows the old top-level `cdif/`, and a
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
  reports `STALE`, or `MIXED` when a sweep was only partly applied. The 2026-09-10 v1.1.1 sweep
  moved 82 links across 11 files.

- **An `@id` that is not a usable IRI silently deletes the triple, and the JSON Schema gate
  cannot see it.** Settled 2026-10-01 in `profile-provenance`. Galaxy writes RO-Crate `@id`s
  containing spaces and pipes (`#input-Sn Foil`, `output-plot_collection|0_flat`); a JSON-LD
  parser cannot resolve those, so it drops the node **and the incoming triple with it**. In
  `Paper_1_Pt3Sn.actions.cdifprov.json` 28 `prov:used` keys became **6 subjects** in the graph,
  so 22 activities that do name their inputs looked like activities naming none, and the
  `cdifProvActivity` `minCount` fired on all of them. 170 spaces and 31 pipes across 96 distinct
  `@id`s in 6 files. The loss happens *after* the JSON Schema gate, during RDF expansion, which
  is why the corpus reported a clean 17/17 schema run while 12 examples failed conformance --
  the same split as `validate_examples.py` vs `FrameAndValidate`, one layer down. Percent-encode,
  and encode definitions and references alike: doing one side breaks the join instead. The check
  that catches it is graph-level -- parse the example and compare the triple count for a property
  against the number of keys in the JSON; equal counts are the invariant.

- **An over-claimed profile is not always a wrong declaration.** `detect_conformance` declares a
  class iff presence AND its content SHACL raises no Violation, so a *content* defect reports as
  `DECLARED BUT NOT DETECTED: <profile>` -- the identical message a genuinely false claim gives.
  Measured 2026-10-01: 12 of `profile-provenance`'s 17 examples over-claimed `provenance/1.1`
  while declaring it **correctly**; presence was true in all 12 and one `prov:used` Violation was
  suppressing the class. Run the detection with `verbose=True` and read which half failed before
  touching a `conformsTo` -- `presence False` is a declaration problem, `presence True` then
  `-> N SHACL violation(s)` is a content problem, and "fixing" the declaration there deletes a
  true claim to silence a real defect. The same pass found the cause was a modelling error rather
  than a missing value: both Galaxy converters swept `{CreateAction, OrganizeAction}` into the
  activity list, making "Run of Galaxy workflow engine" an object of `prov:wasGeneratedBy`, which
  no crate says -- across all eight, the root's `mentions` names the `CreateAction` every time and
  the `OrganizeAction` never. **Do not satisfy that rule by giving the engine run a `prov:used`**;
  it has no `object` and no `result` to map, so the only available value is its own
  `schema:instrument` restated as an input.

- **`raw.githubusercontent.com` is Fastly-cached, so a consumer's drift check can fail on content
  that is already correct.** The `check-frameandvalidate` workflow in each release repo curls the
  normative `FrameAndValidate.py` from `validation/main` over raw, and on 2026-10-01 three
  consecutive runs across six minutes read the superseded blob while a local curl of the same URL
  returned the new one -- a stale POP, with origin and every local copy byte-identical (`diff`
  over the canonical bodies: 0 lines). **Push `validation` BEFORE the repos that are synced from
  it**, or every consumer goes red for a cache window; and when it does go red, diff the bodies
  before touching anything, because the error message names hand-editing as the cause and it is
  the one cause that has never been it yet.

- **`cdif-umlmodel/tools/` is a MIRROR, and its sync workflow has reported success while doing
  nothing since it was created.** Measured 2026-10-02. The directory is not a release repo: it
  holds a copy of the `CDIF/validation` instance-validation tools, owned by
  `validation/tools/sync_mirror_tools.sh`, which copies `FrameAndValidate.py` **verbatim** along
  with the three framed-tree schemas, the frame, the context, `ConformanceValidate`,
  `detect_conformance`, the local conformance map and six SHACL shape sets. Running it by hand
  updated **all 15 tracked files** — every one was stale.
  The workflow (`validation/.github/workflows/sync-mirror-tools.yml`) guards on a
  `MIRROR_SYNC_TOKEN` secret, and that secret has never existed: unset, the guard emits a
  `::warning::`, sets `run=false`, every later step is skipped by its `if`, and the job concludes
  **`success`**. It ran on all six recent `validation` pushes, each in 7-9 s — just the guard. So
  the mirror was unmaintained and nothing said so.
  **Fixed the same day by inverting the direction, which removes the credential entirely.** Both
  repos are public, so `cdif-umlmodel/.github/workflows/sync-tools-from-validation.yml` checks
  `validation` out unauthenticated and pushes to its own repo with the built-in `GITHUB_TOKEN`
  (`permissions: contents: write`); the push-from-`validation` direction is the one that needed a
  PAT, which is why it stalled. The old workflow is deleted -- **do not reinstate a push-based
  one.** `tools/sync_mirror_tools.sh` still owns the file list, still lives beside the files it
  mirrors, and is still runnable by hand
  (`bash tools/sync_mirror_tools.sh . ../cdif-umlmodel/tools`) when you do not want to wait for
  the daily schedule; `workflow_dispatch` does the same from the Actions tab.
  Verified by both halves, because a green run proves neither: a clean dispatch reported
  `Synced 16 files` and `already up to date with validation@d7134df`, and then deleting a mirrored
  shape file had the next run restore it, name it in the log and push -- `Updating 1 file(s)`.
  **A no-op run cannot distinguish a working push from a broken one**, which is the trap the
  original fell into.

- **Two mechanisms were writing the same `FrameAndValidate.py`, and the loser was whichever ran
  last.** `sync_frameandvalidate.py` discovers any repo with a copy one level down **that carries
  the GENERATED banner** (`_is_generated_copy`), which the mirror's did, because an earlier run had
  stamped it. So `--apply` claimed a mirror it does not own — twice on 2026-10-01, reverted twice.
  Ownership now sits with the mirror script, and that is **structural, not just policy**: a verbatim
  copy carries the NORMATIVE banner, so `discover_targets` no longer finds the repo at all
  (measured: `Wrote: 12`, not 13, with no flag passed). `DEFAULT_SKIP` in
  `sync_frameandvalidate.py` is kept as belt-and-braces, because the structural exclusion only
  holds while the mirror is current — a mirror still carrying an old GENERATED banner gets claimed
  back on the next run.

- **A mirror holds several schemas, and that is why its examples never validated.** A release repo
  ships one schema so `FrameAndValidate._auto_default` resolves it; a mirror ships three
  (discovery, data_description, complete) and `_auto_default` correctly refuses to guess, leaving
  **no schema at all** — so every example failed under every copy of the script, and the sync
  regression gate could prove nothing, because with no baseline pass nothing could regress.
  `conformance-schema-map.json` already stated which schema serves which profile and nothing read
  it; since 2026-10-02 declared conformance selects one, most-inclusive first
  (`complete` > `data_description` > `discovery`) — a complete record checked against the discovery
  schema **passes while validating a fraction of itself**. Two traps found doing it: the map's own
  filename matches the `*schema*.json` glob, so one real schema plus the map looked ambiguous and
  auto-detection refused a schema it should have found (`NOT_A_SCHEMA` excludes it); and records
  declare the **composite** BB URI, never `complete/1.1`, so a complete record resolved to the
  data-description schema until the map gained that URI.

- **The release repos' CI workflow is a deployed copy of a template, and the template is not where
  you would look.** `check-frameandvalidate.yml` lives in each release repo under
  `.github/workflows/`, but its source is `validation/tools/templates/check-frameandvalidate.yml`
  -- under `tools/`, not a top-level `templates/` -- and `sync_frameandvalidate.py --with-ci`
  redeploys it. **Editing the deployed copies without the template gets silently reverted
  by the next `--with-ci`** (**11** carry it, counted 2026-11-25 -- and the prediction this
  parenthesis used to make, that "`profile-access` makes 12", never came true: access does **not**
  have the workflow, nor do `profile-niaid` or `XAS-CDIF`. **The CI-template set and the sync-target
  set are different sizes** -- 11 against 14 -- so neither count substitutes for the other, and
  both are worth re-counting rather than reading off this file).
  Found during the 2026-10-02 `actions/checkout` v4 -> v5 sweep: a
  first survey globbed `templates/` and missed it entirely. After any such edit, check the copies
  are still byte-identical to the template (`diff` each; they were, 11 of 11). Two other things
  that sweep is worth remembering for: `validation/node_modules/` has its own vendored workflows
  (gitignored -- leave them), and a workflow edited into invalid YAML does not fail, it silently
  stops running, so re-parse every file you touch.

- **`gh workflow run` dispatches against the DEFAULT branch, and the release repos work on
  `updates`.** So a bare `gh workflow run check-frameandvalidate.yml` in a `profile-*` / `doc-*`
  repo checks `main` -- the *previous* release -- against the current normative source, and
  correctly reports drift that does not exist on the branch you are working on. Measured
  2026-10-02 on `profile-core`: `local f8b9c918` (main, the shipped release) vs
  `upstream c961ed19`, failing; `--ref updates` reported `OK: in sync`. The check cannot go red on
  its own there, because it only triggers on a push touching `FrameAndValidate.py` and `main` only
  receives one at release time -- but a manual dispatch without `--ref` will mislead you into
  "fixing" a branch that is already correct.

- **A README that names a workflow which no longer exists is worse than one that names none.**
  `validation/README.md` listed `sync-mirror-tools.yml` for some time after it was deleted, telling
  any reader the cdif-umlmodel mirror sync was handled from that repo -- which is exactly the
  belief that let the mirror sit stale. When you delete or move a workflow, grep the `*.md` in that
  repo for its filename. The same sweep found `cdif-umlmodel/tools/readme.md` described the mirror
  without naming any mechanism: not wrong, but it left a reader unable to tell whether their copy
  was current, so it now states the schedule and the two ways to force a refresh.
