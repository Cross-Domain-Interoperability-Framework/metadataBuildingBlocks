# Archived building blocks

Building blocks retained for reference but **not** part of any active profile or the
`_sources` build tree.

## profiles/cdifCompositeProfile/XASdata

Archived 2026-07-24. Superseded by the six-profile
[`xasDocument`](../_sources/profiles/cdifCompositeProfile/xasDocument/) composite
(conformance URI `https://w3id.org/cdif/xasDocument/1.0`). The two composites
differed only in whether `cdifDataStructure` was included:

- `XASdata` (5 profiles): core + discovery + dataDescription + xasCore + xasOptional
- `xasDocument` (6 profiles): the above + **cdifDataStructure**

An XAS document profile without a byte-level structural mapping (`cdi:isStructuredBy`
+ `cdif:hasPhysicalMapping` on the distribution) can no longer be described as
"conformant to CDIF for XAS"; `xasDocument` requires that mapping. The unique
content that lived under `XASdata/` — the `CHANGES-from-UKDS.md` transformation log,
the `README.md`, the `assets/` diagram, the `tests/` negative-case fixtures, and the
three example instances — was migrated into `xasDocument/` before the move.

## xasXdiTabularTextDataset

Archived 2026-07. It was an orphan — referenced by no schema in `_sources` (the XASdata
profile composes `xasCore`/`xasOptional`, whose `schema:distribution` uses the generic
`dataDownload` block, not this one). It also modeled the tabular data structure with the
DDI-CDI `cdi:` DataStructure vocabulary (`cdi:WideDataStructure` / `cdi:has_DataStructureComponent`
/ `cdi:haslength`) rather than the CDIF `cdif:hasPhysicalMapping` convention used by
`cdifDataType/cdifTabularData`. If XAS needs an XDI-specific tabular block, it should be
reworked to `cdif:hasPhysicalMapping` and wired into the profile before being restored.

## ddiProperties/ddicdiDataStructure, ddiProperties/ddicdiRepresentedVariable (examples only)

Archived 2026-09-02. **The building blocks themselves are still active** — both are
`$ref`d by `ddicdiKeyValueStructure`, `ddicdiPhysicalDataSet`, `ddicdiLogicalRecord` and
`ddicdiDataStructureComponent`. Only their `example*.json` files moved here.

Superseded by the whole-tree move below (2026-10-05): those blocks now live here in full,
and the two files whose names collided with their 2026-09-02 live replacements carry a
`-synthetic` suffix, so both the original fixture and the replacement are preserved.

These five files came in as synthetic fixtures (`ec4973e0a`, "Add synthetic examples
exercising every schema option") and were never adopted: unlike every other
`ddiProperties` block, neither `examples.yaml` references them — both still read
`TODO: replace with a JSON-LD example.` — and nothing else in the repo does either. They
were carried along by schema-change sweeps without being reconciled, and all five failed
`validate_examples.py`.

Retiring them took the JSON Schema gate to 142 passed / 0 failed.

**Both blocks have since been given fresh examples** (same commit day): a
`cdi:WideDataStructure` with one `cdi:IdentifierComponent` and one
`cdi:MeasureComponent`, and a `cdi:RepresentedVariable` using the canonical DDI-CDI
value types. Both validate and are wired into `examples.yaml`, so the files here are
superseded reference material, not a gap waiting to be filled. Nothing needs restoring —
if you want the old fixtures' broader coverage, write it into the new examples rather than
un-archiving these.

`_sources/ddiProperties/ddicdiInstanceVariable/exampleDdicdiInstanceVariable.json` was
unreferenced in the same way but **was never archived** — it validates, so it was unwired
rather than broken, and it is now wired into its `examples.yaml` too.

## schema_resolver.py

Archived 2026-09-02. The repo had two `$ref` resolvers, which was history rather than design: this
one began as the root `resolve_schema.py`, and commit `c76ae456d` (2026-04-08) renamed it to
`schema_resolver.py` purely to stop it colliding with `tools/resolve_schema.py`. It was frozen from
that day; the tools copy kept growing (structured mode, `$defs` promotion, type libraries) and
became the resolver that writes every `resolvedSchema.json`.

The split mattered because the two were used for different things: `tools/resolve_schema.py`
produced what shipped, while `validate_examples.py` validated against **this** one. Same
`schema.yaml`, two different schemas — an example could pass the gate and be invalid against the
published block, or the reverse. That is exactly what happened to a new `ddicdiPhysicalDataSet`
example, which validated against `resolvedSchema.json` and failed the gate.

`validate_examples.py` now uses `tools/resolve_schema.py`, which left nothing importing this file
(`audit_building_blocks.py` already called `resolve_structured`; only a stale comment claimed
otherwise). Switching resolvers changed no result — 152 passed / 0 failed either way — so the
docstring claim that this resolver "correctly handles transitive internal `$defs`" is not a
capability the tools resolver lacks.

## update_conformsto_uris.py

Archived 2026-09-24. A one-time migration utility whose target URI scheme no longer exists.
It wrote `https://w3id.org/cdif/bbr/metadata/<directory path>` identifiers, derived from each
example's location under `_sources/`. CDIF moved to per-profile, per-version conformance URIs
(`https://w3id.org/cdif/<profile>/<version>`) and **no file in the repo uses the old form** --
measured 0 occurrences on the day this was archived, against 58 for `core/1.1` alone.

Three of its four `BB_LEVEL_DIRS` (`cdifProperties/cdifCore`, `DDEproperties/ddeRequired`,
`xasProperties/xasRequired`) no longer exist either, so most of it could not run at all.

Running it now would corrupt records rather than migrate them, for two reasons beyond the dead
URIs. `update_existing_conformsto` assigns `target["dcterms:conformsTo"] = [{"@id": w3id_uri}]`
-- it *replaces* the array, and a record may legitimately declare several profiles
(`exampleCDIFcomplete.json` declares six). And `inject_ecrr_subject_of` writes
`schema:additionalType: ["dcat:CatalogRecord"]` as plain strings, where the current schemas
require `{"@id": "dcat:CatalogRecord"}` objects -- the string form is the one that made
`ConformanceValidate.extract_conforms_to` skip the node entirely.

Its replacement is `CDIF/validation/detect_conformance.py`, which derives conformance from what
a record actually contains rather than from where its file sits, and which handles the
multi-profile case this tool could not express.

## cdifDataType/cdifLongData

Archived 2026-09-05. Referenced by no schema in `_sources`, and its one distinctive
property was misspelled.

The block described a long/narrow dataset (`cdi:LongStructureDataSet`) and attached its
structure with **`cdif:isStructuredBy`**, `$ref`-ing the very same
`cdifDataStructure` `$defs/LongDataStructure` that the profile itself attaches with
**`cdi:isStructuredBy`**. Same target, same semantics, two property IRIs — and
`https://w3id.org/cdif/isStructuredBy` denotes nothing. The namespace policy is that
`cdi:` is used where value types match the canonical DDI-CDI XMI, which here they do:
every target is a `cdi:LongDataStructure` or `cdi:DimensionalDataStructure` carrying
`cdi:has_DataStructureComponent`. So the `cdif:` spelling was drift, not a CDIF
simplification.

Eleven sites use `cdi:isStructuredBy` (the `cdifDataStructure` profile,
`ddicdiDataStructureComponent`, `ddicdiKeyValueStructure`, `ddicdiLogicalRecord`,
`ddicdiPhysicalDataSet`). This block was the only schema using the other form, and
nothing composed it, so retiring it costs nothing that the profile does not already
provide. The `cdif:` spelling was migrated to `cdi:` in the same change wherever it had
spread: the DDI 2.5 mapping table, `ddi_mappings.json`, `CDIF-graph-schema-2026.json`
and `MetadataExamples/nwis-water-quality-longdata.json` in the `validation` repo.

Its `cdif:hasPhysicalMapping`, `cdi:arrayBase` and `csvw:` properties are not lost —
they are the ordinary physical-mapping vocabulary, declared in `cdifPhysicalMapping` and
used by every tabular block.

## profiles/cdifCompositeProfile/xasDocument/rules.shacl

Archived 2026-09-11. A 1546-line **merged bundle checked in as source**: 81 NodeShapes, of
which 80 were already supplied by `xasDocument`'s own `$ref` graph. A composite is a thin
`allOf` over modules, so its shapes come from those modules; this file duplicated them.

It was not merely redundant, it had drifted. Three shapes carried older, smaller versions than
their canonical source -- `CDIFDefinedTermShape` 6 triples against 10, `CDIFCatalogRecordShape`
7 against 9, `CDIFDataDownloadShape` 4 against 5 -- so an improvement made to a shape upstream
was silently shadowed here, with nothing to report the divergence.

The 81st shape, `CDIFCodelistConformsToShape`, was a **codelist** conformance advisory sitting
in an **XAS** bundle. It is the one thing removal drops, and dropping it is the point: a
profile-conformance advisory belongs to one profile only (see `conformance.shacl` in CLAUDE.md).

Removing it changed nothing else: the emitted bundle went from 2092 triples / 42 rule files to
2094 / 41 -- *up*, because the canonical shapes are fuller than the stale copies -- and
`validate_shacl --strict` reports the same 0 violations, 19 warnings, 4 info across both
examples.

## cdifDataType/cdifReference

Archived 2026-09-23, folded into
[`schemaorgProperties/labeledLink`](../_sources/schemaorgProperties/labeledLink/).

The block was an `allOf` of `labeledLink` plus a `Relation` surface that added exactly two
properties, `dcat:hadRole` and `dcterms:relation`, both optional. Its earlier
`dcat:Relationship` co-type mandate had already been removed -- it applied to every
`cdifReference`, making the block unsatisfiable for an ordinary labeled link and breaking
every `schema:license` example that followed schema.org's own advice to label a license
with a `CreativeWork`.

With that gone, the block added two optional properties and nothing else, behind five
`$defs/Reference` alias hops in six consumers. Both properties now live on `labeledLink`
directly. Because they are optional, no document's validity changes.

`CDIFRelationShape` moved to `labeledLink/rules.shacl`. It targets `dcat:Relationship` as a
class, so it applies to any node declaring that type regardless of which block the node's
schema came from -- but `rules.shacl` travels with the `$ref` graph, so leaving it here
would have removed it from every consumer's bundle with no rule left to fire and nothing
to report the loss.

Both examples moved to `labeledLink` as `exampleLabeledLinkRelation.json` and
`exampleLabeledLinkRelationComplete.json`, keeping the relation surface exercised.

## ddiProperties (the whole tree, 24 blocks)

Archived 2026-10-05. The canonical DDI-CDI transcriptions are **reference material only** and are
`$ref`d by no active CDIF schema. Measured before moving, by parsing every `schema.yaml` with YAML
rather than grepping -- quoting variants (`'$ref':` vs `$ref:`, quoted vs bare targets) hid edges
three separate times while this was being checked:

- **active `schema.yaml` -> ddiProperties: zero.** The only mentions anywhere in active sources are
  three prose comments (`cdifKey/schema.yaml:9`, `cdifDataStructure/schema.yaml:455` and `:546`).
- **external repos -> ddiProperties: zero.** 16,452 schema-ish files scanned across every repo under
  `CDIF/`, `usgin/` and `amds-ldeo/`. The apparent hits in `dde`/`ecrr`/`geochem` are
  `sourceSchema` / `sourceLdContext` / `resolvedSchema` fields inside cached copies of this repo's
  published *register* -- a catalogue listing every block, not a dependency. `ecrr`'s even point at
  the retired `usgin.github.io` host.

What the move costs, recorded rather than discovered later:

- **66 outbound `$ref`s go dead.** 13 of the 24 blocks `$ref` out to `skosProperties/skosConcept`,
  `cdifDataType/cdifKey` and `cdifDataType/cdifInstanceVariable`. `../../cdifDataType/...` from
  `archive/ddiProperties/X/` resolves to `archive/cdifDataType/...`, which does not exist. Inert
  while nothing resolves archived blocks, and every block keeps its committed `resolvedSchema.json`
  so it stays readable -- but re-resolving one will now fail, by design ("an unresolvable `$ref` is
  fatal and nothing is written").
- **24 published blocks leave the register**, so `.../_sources/ddiProperties/...` URLs 404. No
  consumer references them in source, but the published URLs did exist.
- **`tools/audit_cdif_vs_ddi.py` and `tools/audit_ddi_xmi_consistency.py` were repointed here in the
  same commit.** ddiProperties is the canonical reference the whole `cdi:`/`cdif:` namespace rule is
  measured against; left pointing at `_sources/`, the audit would collect zero canonical properties,
  find zero disagreements and print a clean result. `_require_ddi_dir()` now refuses to run against
  a missing or blockless tree for exactly that reason.

Verified after the move: `audit_cdif_vs_ddi.py --self-test` 9/9, and the full run still collects
**297** canonical `cdi:` properties and returns the identical verdict
(`MATCH: 54  SOFT: 6  STRUCTURAL: 0  CDIF-ONLY: 1`).

## add_property_tree.py

Archived 2026-11-25. The v1 property-tree generator, superseded by
`tools/generate_property_tree2.py`. It wrote a sheet named `propertyTree`; the survivor writes
`propertyTree_2` and a `notes` sheet beside it.

**It had been dead since 2026-05-28.** Its targets are a hardcoded table naming
`profiles/cdifCompositeProfile/BasicDiscovery/BasicDiscovery_properties.xlsx` and
`BasicDataDescription/BasicDataDescription_properties.xlsx` -- directories that `9ea41db485`
renamed away. That is the same reorg that killed `generate_property_tree2.py`, which was repaired
on 2026-11-12 by discovering targets from the tree instead; this one was never repaired, and
nothing noticed because nothing ran it.

Three `propertyTree` sheets it produced are still live, in
`cdifCore_properties.xlsx`, `cdifDataDescription_properties.xlsx` and
`CDIFDataDescriptionProfile_properties.xlsx`. **They are stale generated output, not
hand-maintained content** -- a distinction worth keeping, because the per-type sheets in those same
workbooks (`Identifier`, `Person`, `DataDownload`, ...) genuinely are hand-made and no tool in this
repo generates them. The `propertyTree` sheets were deliberately left in place when this tool was
archived: regenerating them is not possible without reviving the tool, and deleting them would
discard the only record of what it emitted.

Do not revive it to refresh those three sheets. `generate_property_tree2.py` covers every block in
both profile families, resolves shapes v1 never did (`deref`, `expand_union`, `merge_allof`,
root applicators, the sealed-reference `contains` pin), and records its own provenance.

## profiles/cdifProfile/cdifCore/cdifCorePropertiesBrief.xlsx, profiles/cdifCompositeProfile/CoreDiscovery/CDIFDiscovery_schema_summary.xlsx, profiles/cdifCompositeProfile/DiscoveryDataDescription/CDIFDataDescription_schema_summary.xlsx

Archived 2026-11-25, moved byte-identical (pure `git mv`, no openpyxl round-trip -- see the
caution in `CLAUDE.md` about what that round-trip does to floating shapes).

Three hand-maintained workbooks that **no tool in this repo generates or reads**, sitting beside
the generated `*_properties.xlsx` and describing the same schemas at an unknown and unrecorded
vintage. `cdifCorePropertiesBrief.xlsx` is a 5-sheet abridgement of `cdifCore_properties.xlsx`
(`cdifMandatory`, `identifier`, `labeledLink`, `dataDownload`, `cdifCatalogRecord`); the two
`*_schema_summary.xlsx` each hold a `Types` and a `Properties` sheet.

They were moved out because the 2026-11-25 pass gave every block a generated workbook carrying a
`notes` sheet that states which commit its schema came from. These three state nothing of the kind,
so a reader had no way to tell whether they were current -- and they sat in the same directories as
the regenerated files, where they read as peers of them.

`generate_property_tree2.py` never touched them: it globs `*_properties.xlsx`, which matches none
of these three names. That is why they could go stale invisibly, and it is also why moving them
changes no tool's behaviour -- verified by re-running `--profile all` after the move, which still
finds 15 targets and writes the same 15 workbooks.

Nothing in `_sources/` is affected. The hand-made per-type sheets **inside** the five
`*_properties.xlsx` workbooks were deliberately left where they are: they cannot be moved without
an openpyxl rewrite of workbooks that are otherwise generated artifacts, and that rewrite is what
truncates the kind of content a `git mv` preserves.

## cdifDataType/cdifDataFingerprint

Archived 2026-11-30, review item F2: a distribution's checksum was statable two ways.
`cdifDataDescription` added `cdi:fingerprint` (this block, the DDI-CDI `DataFingerprint`
datatype: `cdi:value`, `cdi:algorithmSpecification`, `cdi:algorithmVersion`,
`cdi:typeOfFingerprint`) to every `schema:DataDownload`, while `dataDownload` already
defines `spdx:checksum` (`spdx:algorithm`, `spdx:checksumValue`) on every distribution
and `cdifManifest` uses it on archive parts. `spdx:checksum` is the one kept.

`cdi:fingerprint` was `$ref`d from nowhere else and used by no example outside this block.
`cdi:algorithmVersion` and `cdi:typeOfFingerprint` have no `spdx:Checksum` counterpart; the
algorithm name carries the version where it matters (`sha256`, `sha3-256`). The
DataDownload branch in `cdifDataDescription` is not sealed, so a record still carrying
`cdi:fingerprint` keeps validating -- the property is simply no longer declared.
Domain repos that resolved it did so through a pinned snapshot tag
(`geochemBuildingBlocks` `vendor/remote/.../snapshot-2026-11-24`), which still serves it.

## audit_cdif_vs_ddi.py, audit_cdi_property_types.py

Archived 2026-12-07. Both checked that a `cdi:`-prefixed property took the value types of
the DDI-CDI model. With the 2.0 property rename (decisions D29 and D41) no CDIF property
carries `cdi:`, so there is nothing for either to check. The correspondence to DDI-CDI is
now a mapping generated from the model by the workbook toolkit in `cdif-umlmodel`.

