# Metadata Building Blocks Repository
Created by S.M. Richard and claude-code  2026-02-15

Core modular schema components following the [OGC Building Blocks](https://opengeospatial.github.io/bblocks/) pattern for implementation of modular interoperable metadata for the [Cross-Domain Interoperability Framework (CDIF)](https://cdif.org). Each building block is a self-contained directory with a JSON Schema, JSON-LD context, metadata, and description. Building blocks compose into profiles that define complete metadata schemas for specific use cases.

This repository contains the **shared core building blocks** (schema.org properties, CDIF properties, PROV-O provenance, SKOS vocabulary, Bioschemas, data quality, XAS spectroscopy, and DDI-CDI). Domain-specific building blocks have been refactored into separate repositories:

- **[ddeBuildingBlocks](https://github.com/usgin/ddeBuildingBlocks)** — DDE (Deep-time Digital Earth) geoscience properties and profiles (7 BBs + 11 profiles)
- **[geochemBuildingBlocks](https://github.com/usgin/geochemBuildingBlocks)** — ADA (IEDA Analytics & Data Archive) geochemistry properties and profiles (30 BBs + 36 profiles)
- **[ecrrBuildingBlocks](https://github.com/usgin/ecrrBuildingBlocks)** — ECRR (EarthCube Resource Registry) properties and profiles (10 BBs + 11 profiles)

Domain-specific repos reference core building blocks in this repository via absolute URLs (`https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/...`).

Those pages are served from `main`, so **they are the cutting edge and may have diverged from the
current release tags** in the `profile-*` and `doc-*` release repositories, which hold the published
CDIF profiles and implementation guides. The `updates` branch of each release repository should be
current with the cutting edge here, while its `main` branch carries the most recent release; some
profiles have no `updates` branch because they have not been released yet. To reference this
repository at release parity instead, use the tag the release was emitted from — `profiles-v1.1` for
the 1.1 profile family.

For more info see [the OGC Documentation](https://ogcincubator.github.io/bblocks-docs/).

## Schema Pipeline

The schema pipeline transforms modular YAML source schemas into JSON Forms-compatible Draft 7 schemas in two steps, plus an augmentation step for the bblocks-viewer:

```
schema.yaml → resolve_schema.py → resolvedSchema.json → convert_for_jsonforms.py → schema.json
                                → augment_register.py → register.json (adds resolvedSchema URLs)
```

### Step 1: Resolve (`resolve_schema.py`)

Resolves all external `$ref` references from modular YAML/JSON source schemas into a single standalone JSON Schema and writes it to `resolvedSchema.json` next to each `schema.yaml`. Output is in **structured form**: composing BBs are deep-merged into `properties` + `allOf`, frequently-used type schemas (Person, Identifier, Organization, etc.) appear as named `$defs` with internal `$ref`s, and recursive types stay as `$ref` cycles. Types used ≤2 times are inlined at usage sites. The structured output is recursion-safe and typically 88–90% smaller than the older fully-inlined form. Handles relative paths, fragment-only refs (`#/$defs/X`), cross-file fragments, URL refs (including transitive relative refs within fetched files), and both YAML/JSON extensions.

```bash
# Resolve a profile by name (searches profiles/cdifProfile/ and
# profiles/cdifCompositeProfile/ for modules and composites respectively)
python tools/resolve_schema.py CoreDiscovery

# Resolve every BB that has external $refs OR already ships a
# resolvedSchema.json (68 blocks), reporting how many actually changed
python tools/resolve_schema.py --all

# Resolve an arbitrary schema file
python tools/resolve_schema.py --file path/to/any/schema.yaml

# Print instead of writing
python tools/resolve_schema.py CoreDiscovery --stdout
```

**Writing is the default (changed 2026-08).** Naming a block used to print
to stdout and leave the `resolvedSchema.json` beside the source untouched,
while `--all` wrote in place — one tool with two opposite behaviours, the
silent one the default. A `schema.yaml` edit could therefore land in the
source and in nothing that validates against it. Use `--stdout` for the old
behaviour; `-o` still redirects.

**`--all` no longer skips blocks whose `$ref`s are all internal.** Selecting
on external refs alone missed 13 blocks that publish a `resolvedSchema.json`,
6 of which had already drifted. A **type library** (`isTypeLibrary: true` in
`bblock.json`) additionally keeps every `$def`: its definitions are referenced
from *other* blocks, so their local use count is zero and the low-use inlining
pass would otherwise delete them — `ddicdiDataTypes` declared 28 `$defs` and
published none.

The legacy `--structured` flag is accepted but ignored — structured form is the only output mode.

**Requirements:** Python 3.6+ with `pyyaml` (`pip install pyyaml`)

### Step 2: Convert for JSON Forms (`convert_for_jsonforms.py`)

Reads `resolvedSchema.json` and converts to JSON Forms-compatible Draft 7:
- Converts `$schema` from Draft 2020-12 to Draft 7
- Simplifies `anyOf` patterns for form rendering
- Converts `contains` → `enum`, `const` → `default`
- Removes `not` constraints and relaxes `minItems`

```bash
# Convert all profiles
python tools/convert_for_jsonforms.py --all -v

# Convert a single profile
python tools/convert_for_jsonforms.py CoreDiscovery -v
```

### Step 3: Augment register.json (`augment_register.py`)

Adds `resolvedSchema` URLs to `build/register.json` for each profile building block that has a `resolvedSchema.json` file. This enables the bblocks-viewer's "Resolved (JSON)" button to fetch and display the standalone resolved schema (structured form — external `$ref`s resolved into `$defs` + internal `$ref`s; recursive types stay as `$ref` cycles).

```bash
python tools/augment_register.py
```

The `generate-jsonforms` workflow runs this automatically after schema conversion.

### Custom Validation Report (`generate_custom_report.py`)

Replaces the OGC bblocks-postprocess `report.html` with a version that shows granular validation labels instead of binary PASS/FAIL. Parses SHACL severity levels (Violation, Warning, Info) from the report data and displays them as separate badges.

- **JSON Schema Fail** (red) if JSON Schema validation fails
- **SHACL: N Violation, N Warning, N Info** with color-coded severity
- SHACL Warnings and Info do not cause a building block to be marked as failed

```bash
python tools/generate_custom_report.py
```

The `deploy-viewer` workflow runs this automatically after `augment_register.py`.

## UML Model Browser (`cdif-uml-model/`)

A static HTML browser rendering each profile module / composite as a UML class diagram + per-class pages. Two emitters feed the same browser:

1. **XMI-driven pipeline** (`../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py` + the ucmism2m mapping configs at `../ucmism2m/configuration/`) — drives most pages. Each `ddi-cdi2<slug>_mapping.json` config controls one profile's class set, with `composes:` chaining for composites. Run via `../ucmism2m/script/build-docs.ps1` (needs Java + `tools/plantuml.jar`; the Docker bblocks-postprocess step is optional, skip with `-SkipBblocks`).
2. **JSON-schema-direct tool** (`tools/jsonschema_to_html.py`) — generates HTML + PlantUML SVGs straight from a profile module's `schema.yaml`. No XMI / mapping config needed; useful for tight modules where the schema is the single source of truth. Run via `python tools/jsonschema_to_html.py cdifConceptScheme`.

Both emitters share the same `_static/style.css` + `diagram.js` for visual consistency and click-to-zoom / pan / copy on the SVGs. The root `cdif-uml-model/index.html` splits profiles into **Composite Profiles** and **Profiles** sections, driven by `cdif-uml-model/_categories.json` (a `umlName → 'composite' | 'module'` map written by `build-docs.ps1`).

Diagram layout uses three skinparams (`ranksep 250`, `nodesep 20`, `linetype ortho`) to push the bounding box toward ~1:1 aspect ratio instead of the default very-wide Graphviz dot layout.

## Record Viewer (`tools/cdif_viewer_app.py`)

Renders a CDIF JSON-LD **metadata record** as a tabbed, self-contained HTML page. Not to be confused with the bblocks register viewer above, which browses this repository's building blocks; this one reads one record at a time and shows what that record says.

The layout is driven by the record itself: the conformance URIs in `schema:subjectOf` → `dcterms:conformsTo` select which profile modules apply, and each selected module contributes one tab holding the properties it defines. Properties present in the record but defined by no selected module are still rendered — root-level ones in an "Additional" tab, nested ones in place — so nothing in the record is silently dropped. Profile modules are discovered by scanning the building-block sources for the conformance URI each one pins, so adding a module or bumping a version URI needs no change to the viewer.

Two entry points over the same renderer:

```bash
# The pick-and-render web app: open a local file, paste a URL, or pick a sample
python tools/cdif_viewer_app.py                  # opens the picker in a browser
python tools/cdif_viewer_app.py --no-browser     # just serve it
python tools/cdif_viewer_app.py --port 8800      # a busy port falls back to a free one
python tools/cdif_viewer_app.py --no-validate    # skip the SHACL pass
python tools/cdif_viewer_app.py --fetch-context  # allow remote @context fetches

# The renderer on its own, for one record or a batch plus a catalogue page
python tools/cdif_record_to_html.py record.json -o record.html
python tools/cdif_record_to_html.py record.json --validate --offline
python tools/cdif_record_to_html.py --list-profiles
```

Note the asymmetry: the app validates **by default** and `--no-validate` turns it off, while the renderer does not and `--validate` turns it on. Both default to offline, so a remote `@context` is not fetched unless asked; a record whose context could not be resolved is reported as *not validated* rather than as clean.

Each record's SHACL findings are shown in two places, because they carry different weight. `sh:Violation` results — the record breaks a rule it is subject to — appear above the tabs, together with the one-line statement of whether validation happened at all. `sh:Warning` and `sh:Info` results are advisory, since SHACL cannot tell whether a record *meets* a profile, and a sound record routinely carries dozens; those are listed at the foot of the page.

`tools/cdif_record_to_html.py` holds the record→HTML renderer and `tools/cdif_viewer_app.py` the picker, gallery and HTTP serving. The gallery (`SAMPLES`) spans hand-written profile examples from this repository, machine conversions from four other metadata formats, and records harvested from live repositories that were never written with CDIF in mind — 24 entries in three groups. Rendered output lives in `htmlViews/`.

Served pages carry a **Home** link at the right of the CDIF bar, back to the picker. Standalone files written by the renderer's CLI do not: `render_html` and `render_part_page` take an optional `home_url`, which only the app passes, because a hardcoded `/` in a file someone opens from disk or republishes elsewhere resolves against whatever happens to serve it. The logo on the left is a separate link, to the handbook.

**Requirements:** `requirements-viewer.txt` — PyYAML plus `pyshacl` for the per-record findings. Deliberately not the full `requirements.txt`, which also pulls in `jsonschema` and the build tooling.

**Deployment.** The app is a live service, not only a local script: `render.yaml` is a [Render](https://render.com) blueprint publishing it as `cdif-record-viewer`, started with `python tools/cdif_viewer_app.py --no-browser`. It runs on the free plan, so it sleeps after inactivity and the first request then takes ~30 s to wake. The blueprint's `buildFilter` restricts rebuilds to the paths the running service actually reads — the two Python files, `_sources/profiles/`, `_sources/xasProperties/`, `_sources/jsonforms/profiles/`, every `_sources/**/*.shacl`, `requirements-viewer.txt` and `render.yaml` — because CI auto-commits to `main` several times a day and without the filter each of those would redeploy a service whose code had not changed. **Editing either Python file therefore changes a deployed service once it reaches `main`.**

`agents.md` documents both CLIs in full, including the per-record HTML structure and the companion-page handling for records with very large property lists.

## Other Tools

### UML → Schema Generator (`uml_to_schema.py`)

Generates a CDIF building-block `schema.yaml` (plus `bblock.json`/`context.jsonld`/`rules.shacl`/`examples.yaml` skeletons) from a DDI-CDI / UCMIS class model. Used to bootstrap and refresh the `_sources/ddiProperties/ddicdi*` BBs. The XMI format is **auto-detected**: both the canonical XMI 2.5.1 (OMG namespaces, `uml:Model`) and the Enterprise Architect native XMI 1.1 export (`xmlns:UML="omg.org/UML1.3"`) are supported — both parsers emit the same internal model so the rest of the generator is format-agnostic.

Generated schemas follow the project's conventions: Node-only root (no single/array/`@graph` wrapper); class-typed properties default to inline-or-ref with sibling-BB lookup before local inline; UCMIS overload of duplicate role names merged via flat `anyOf`; multiplicity → array-only when upper is `*`; UML generalization walked with subclass-shadows-parent.

The generator lives in the cdif-umlmodel repo (sibling of this one). From this repo's root:

```bash
python ../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py \
  --xmi C:/path/to/ddi-cdi_ea15.2026.March.xml \
  --class EnumerationDomain \
  --bb-name ddicdiEnumerationDomain \
  --out-dir archive/ddiProperties/
```

See `cdif-umlmodel/cdifjsonxmi/uml_to_schema.md` for full CLI options and convention details.

**Requirements:** Python 3.10+ with `pyyaml`

### DDI-CDI Consistency Audits

- **`audit_ddi_xmi_consistency.py`** — checks the `archive/ddiProperties` BBs against a DDI-CDI EA XMI export: flags classes a BB references that are no longer in the model, attributes/associations added or dropped, and (with `--dump-class`) prints a class's full member set. `python tools/audit_ddi_xmi_consistency.py --xmi <xmi> [--bb NAME] [--dump-class A,B]`
- **`audit_cdif_vs_ddi.py`** — checks that every `cdi:`-prefixed property in `_sources/cdifDataType` (and `_sources/profiles/cdifProfile/`) has a value-type shape consistent with the corresponding `_sources/ddiProperties` definition; classifies MATCH / SOFT / STRUCTURAL / CDIF-ONLY.

### Validate Examples (`validate_examples.py`)

Validates all example JSON files against their resolved schemas. Uses `tools/resolve_schema.py`'s structured resolver — the same code that writes `resolvedSchema.json`, so an example is checked against the schema the published block carries — falling back to that module's inline resolver for schemas with circular references.

```bash
python tools/validate_examples.py --verbose
python tools/validate_examples.py --filter person
```

**Requirements:** Python 3.6+ with `pyyaml`, `jsonschema`

### Validate with SHACL (`validate_shacl.py`)

Optional, standalone SHACL validation for one building block or profile (the JSON-Schema `validate_examples.py` stays the default gate). Gathers the target's `rules.shacl` plus every transitively-composed BB's rules, expands the target's examples from JSON-LD to RDF, and runs `pyshacl`. Report-only by default; `--strict` fails on `sh:Violation`. Catches cross-reference constraints JSON Schema can't (e.g. "every RepresentedVariable used by a component must be instantiated by an InstanceVariable").

```bash
python tools/validate_shacl.py DiscoveryDataDescriptionStructure
python tools/validate_shacl.py DiscoveryDataDescriptionStructure --verbose
python tools/validate_shacl.py DiscoveryDataDescriptionStructure --strict
```

**Requirements:** `pyshacl` (pulls in `rdflib`) — `pip install --user pyshacl`

### Audit Building Blocks (`audit_building_blocks.py`)

Comprehensive audit tool for any OGC Building Block repository. Checks file completeness, schema consistency, example validation, SHACL completeness, and property coverage.

```bash
python tools/audit_building_blocks.py -v
python tools/audit_building_blocks.py /path/to/_sources -v
python tools/audit_building_blocks.py --json -o report.json
```

**Requirements:** Python 3.6+ with `pyyaml`, `jsonschema`

### Generate Property Tree (`generate_property_tree2.py`)

Generates `propertyTree_2` worksheets from resolved JSON Schemas showing complete property hierarchy with type suffixes and array cardinality.

```bash
python tools/generate_property_tree2.py --profile all
python tools/generate_property_tree2.py --profile CoreDiscovery
```

`--profile` is a composite profile directory name, or `all`; targets are discovered by
scanning `_sources/profiles/cdifCompositeProfile/` for `resolvedSchema.json`. Note this
writes committed `.xlsx` workbooks — commit those separately from code changes.

The walker resolves internal `$ref`s, nested `anyOf` unions and bare `allOf` compositions as of
2026-11-12, so all six composites generate with no `unknown` cells. Expect substantially more rows
than the committed sheets (2081–5244 against 981): the tool re-expands shared shapes at every use
site, which the committed sheets already did — they are 78% identical rows. See `agents.md` for the
measurements and for what the merge deliberately does not do.

**Requirements:** Python 3.6+ with `openpyxl`, `pyyaml`

## Examples

Each building block and profile includes example JSON-LD instances:
- **Minimal** (`*Minimal.json`) — only required properties, simplest valid record
- **Complete** (`*Complete.json`) — exercises every property allowed by the schema

Validate examples with:
```bash
python tools/validate_examples.py --verbose
python tools/validate_examples.py --filter CDIFDiscovery --verbose
```

### Negative tests (`tests/*-fail.json`)

Beside the examples, most blocks carry a `tests/` directory of records that must **not**
validate. Each is a valid example with one deliberate defect, named for the property it breaks:
`person/tests/name-fail.json` gives `schema:name` a number, `cdifAccess/tests/hasPolicy-fail.json`
gives a distribution an empty `odrl:hasPolicy`. 162 cases across 81 of 86 blocks (2026-11-30); the other five
are pure unions or a `$defs`-only type library, where a single mutation names no property.

They are **not listed in `examples.yaml`**, and should not be. The OGC postprocessor finds them by
convention, from the `tests/` directory and the `-fail` suffix, and reports each as a test resource
that is required to fail. It checks only *that* a case fails, though, on any error from JSON Schema
or SHACL, so three checks divide the work:

| Check | Asks | Where it runs |
|---|---|---|
| OGC postprocessor | Does the case fail at all? | `process-bblocks.yml`, `build/tests/report.json` |
| `tools/test_fail_cases.py --strict` | Does it fail JSON Schema **on the property its filename names**? | `check-examples.yml`, a hard gate |
| `tools/cross_check_fail_cases.py` | Does SHACL flag the same defect? | locally, report-only |

```bash
python tools/test_fail_cases.py --strict      # every case fails for the reason it names
python tools/test_fail_cases.py --coverage    # blocks with no tests/
python tools/cross_check_fail_cases.py        # JSON Schema vs SHACL disagreements, report-only
```

To add one, copy a validating example into `tests/`, change exactly one thing, and name the file
`<property>-fail.json` after the property's local name (`has_Statistics-fail.json`,
`rdf-value-fail.json`). A case that fails on some other constraint, such as a missing `@type`,
asserts nothing, and `--strict` rejects it. See `agents.md` for the matcher's rules.

## Profiles

Profile content is split across two trees (2026-05 reorg):

- **`_sources/profiles/cdifProfile/`** — *profile modules*. Tight, self-contained building blocks that each add one slice of metadata (discovery properties, data-description extensions, archive distribution, provenance, …). Modules do NOT compose cdifCore; they're composed by composite profiles.
- **`_sources/profiles/cdifCompositeProfile/`** — *composite profiles*. Thin `allOf` chains over modules; these are what an instance document validates against.
- **`_sources/profiles/archive/`** — deprecated / not-promoted-to-composite (e.g. `CDIFCodelistProfile`).

### Composite profiles

| Composite | Composes (allOf) | Notes |
|---|---|---|
| `CoreDiscovery` | cdifCore + cdifDiscovery | Smallest valid CDIF dataset metadata record |
| `DiscoveryDataDescription` | cdifCore + cdifDiscovery + cdifDataDescription | Adds per-variable physical types, primary key, statistics, per-distribution physical mappings, file fingerprint |
| `DiscoveryDataDescriptionStructure` | + cdifDataStructure | Full DDI-CDI structural complexity (DataStructure variants Dimensional / Long / Wide, six component subtypes, PrimaryKey / ForeignKey over RepresentedVariables with `cdif:position`) |
| `xasDocument` | cdifCore + cdifDiscovery + cdifDataDescription + cdifDataStructure + xasProperties (xasCore, xasOptional) | X-ray Absorption Spectroscopy document profile (conformance URI `xasDocument/1.2`; supersedes the archived 5-profile `XASdata` composite) |
| `cdifComplete` | cdifCore + cdifDiscovery + cdifDataDescription + cdifDataStructure + cdifManifest + cdifProvenance | Everything |

### Profile modules

| Module | Adds (on a CDIFCore Dataset) |
|---|---|
| `cdifCore` | Foundational schema:Dataset shape — identifiers, name/description, distribution, license, agents, dateModified, subjectOf → CatalogRecord |
| `cdifDiscovery` | `schema:measurementTechnique`, `schema:variableMeasured` (PropertyValue), `schema:spatialCoverage`, `schema:temporalCoverage`, `dqv:hasQualityMeasurement` |
| `cdifDataDescription` | `cdif:hasPrimaryKey`, `cdif:statistics`, InstanceVariable with `cdif:physicalDataType`, `cdif:hasPhysicalMapping` (PhysicalMapping / TextMapping / LocatorMapping), `cdi:characterSet`, `cdi:fingerprint`, DataDownload co-typing as `cdi:TabularTextDataSet` / `cdi:StructuredDataSet` |
| `cdifDataStructure` | Distribution-level `cdi:isStructuredBy` → DataStructure / Dimensional / Long / Wide; six component subtypes; `cdif:has_PrimaryKey` + `cdif:has_ForeignKey` over RepresentedVariables (membership wrapped in a `cdi:ComponentPosition` carrying `cdi:indexes` (an `@id` reference only) and a required 1-based `cdi:value`). Both take a `cdif:Key`; there is no separate `cdif:PrimaryKey` class |
| `cdifManifest` | `schema:hasPart` on a DataDownload listing schema:MediaObject component files. Conditional: when `schema:encodingFormat` contains `application/zip`, `schema:hasPart` is required. Requires `cdif:manifest/1.0` conformsTo. (Merged from the previous `cdifArchive` BB.) |
| `cdifProvenance` | `prov:wasGeneratedBy` → ProvActivity array (instruments, agents, temporal bounds, methodology, action chaining) |
| `cdifCodelist` | `skos:ConceptScheme` shape constrained for CDIF codelist use |
| `cdifConceptScheme` | SKOS concept scheme wrapper (thin) |

See [agents.md](agents.md) for the full building block structure, authoring rules, and composition hierarchy.

### Published release repos (downstream)

Per-profile repos publish the release form of these profiles for implementers (GitHub org `Cross-Domain-Interoperability-Framework`): **profile (module) repos** `profile-core`, `profile-discovery`, `profile-datadescription`, `profile-datastructure`, `profile-provenance`, `profile-manifest`, `profile-codelist`, `profile-conceptscheme`, and **composite-profile repos** `doc-corediscovery`, `doc-discoverydatadescription`, `doc-discoverydatadescriptionstructure`. (Renamed + expanded in the 2026-05 reorg from the original four `core`/`discovery`/`datadescription`/`codelist`.) Each carries a `*StructuredSchema.json` (generated here via `resolve_schema.py <Profile> --structured`), a merged `*Rules.shacl`, an implementation guide (`.md`/`.docx`), JSON-LD frame, and validated examples. They are **manually synced** from this repo (no automation) — see [agents.md](agents.md) §"Release profile repos & sync".

### Wrapper Building Blocks

Some building blocks define *item-level* schemas (e.g., a single provenance activity, or a single archive distribution item) rather than root-level dataset properties. These cannot be placed directly in a profile's `allOf` because their constraints would apply to the root dataset object instead of to items within a property array.

**Wrapper building blocks** solve this by defining a root-level property whose items reference the item-level building block. This keeps profiles as pure `allOf` compositions of building block refs, with no inline property definitions.

| Wrapper | Root Property | Item Building Block |
|---------|--------------|---------------------|
| `cdifProvenance` | `prov:wasGeneratedBy` (array) | `cdifProvActivity` |
| `cdifManifest` | `schema:distribution` (array, adds archive option) | `cdifArchive` |

For example, `cdifProvActivity` defines the schema for a single provenance Activity object. The `cdifProvenance` wrapper defines `prov:wasGeneratedBy` as an array of `cdifProvActivity` items, making it composable at the profile level. Similarly, `cdifArchive` defines the schema for a single archive DataDownload item (with `schema:hasPart` component files), and `cdifManifest` adds it as a valid `schema:distribution` item type alongside the DataDownload and WebAPI options already provided by `cdifCore`.

## Building Block Categories

| Category | Directory | Description |
|----------|-----------|-------------|
| schemaorgProperties | `_sources/schemaorgProperties/` | schema.org vocabulary building blocks (person, organization, identifier, definedTerm, instrument, etc.) |
| cdifDataType | `_sources/cdifDataType/` | CDIF data-type / value-object building blocks: `cdifInstanceVariable`, `cdifKey`, `cdifEnumerationDomain`, `cdifValueDomain`, `cdifRepresentedVariable`, `cdifDataStructureComponent`, `cdifDescriptorVariable`, `cdifPhysicalMapping`, `cdifTextMapping`, `cdifLocatorMapping`, `cdifTabularTextDataSet`, `cdifStructuredDataSet`, `cdifDataFingerprint`, `cdifStatistics`, `cdifCatalogRecord`, `cdifReference`, `objectReference`, `cdifProvActivity`, `cdifOpenApi`, `cdifTabularData`, `cdifDataCube`, `cdifLongData`. (Renamed from `cdifProperties` in the 2026-05 reorg; profile-level BBs that compose these moved to `_sources/profiles/cdifProfile/`.) |
| ddiProperties | `archive/ddiProperties/` | DDI-CDI vocabulary building blocks. **Archived 2026-10-05** -- reference-only, `$ref`d by no active CDIF schema. |
| provProperties | `_sources/provProperties/` | PROV-O provenance (generatedBy, derivedFrom, provActivity) |
| skosProperties | `_sources/skosProperties/` | W3C SKOS vocabulary building blocks (ConceptScheme, Concept, Collection) |
| qualityProperties | `_sources/qualityProperties/` | DQV data quality measures |
| xasProperties | `_sources/xasProperties/` | X-ray Absorption Spectroscopy domain properties |
| bioschemasProperties | `_sources/bioschemasProperties/` | Bioschemas vocabulary building blocks (lab protocols, samples, computational workflows) |
| cdifProfile (modules) | `_sources/profiles/cdifProfile/` | Profile-module building blocks: cdifCore, cdifDiscovery, cdifDataDescription, cdifDataStructure, cdifManifest, cdifProvenance, cdifCodelist, cdifConceptScheme |
| cdifCompositeProfile | `_sources/profiles/cdifCompositeProfile/` | Composite profiles assembled via `composes` from the modules above: CoreDiscovery, DiscoveryDataDescription, DiscoveryDataDescriptionStructure, xasDocument, cdifComplete |
| archive | `_sources/profiles/archive/` | Deprecated profiles retained for reference (e.g. CDIFCodelistProfile) |

### ddiProperties (archived 2026-10-05)

Moved to `archive/ddiProperties/`: the transcriptions are reference material and are `$ref`d by
no active CDIF schema (verified: zero inbound refs here, zero across 16,452 external schema
files). They remain the canonical comparison source for `audit_cdif_vs_ddi.py`, which was
repointed in the same commit. See `archive/README.md`.

DDI-CDI vocabulary building blocks for communities using the DDI Cross-Domain Integration standard natively. Most are **generated from a DDI-CDI XMI export** of the Enterprise Architect UML model via `../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py`, which auto-detects the canonical XMI 2.5.1 and the EA-native XMI 1.1 formats (see `agents.md` for details). The set was reconciled against the 2026-03 DDI-CDI model: `ddicdiDataStore` was retired in favour of `ddicdiLogicalRecordRepository`, `ddicdiPhysicalSegmentLayout` in favour of `ddicdiPhysicalMapping`, and `ddicdiStatistics` / `ddicdiKeyValueStructure` / `ddicdiCollections` were added. The table below is representative, not exhaustive.

Each BB's `schema.yaml` validates a single Node (or, for multi-class BBs, an `anyOf` of Node `$defs`); profile schemas wrap nodes for `@graph` JSON-LD documents. Class-typed properties default to inline-or-ref (`anyOf [class def, id-reference]`), where the class def comes from another BB if one owns that class, otherwise inlined locally.

| Building Block | Description |
|----------------|-------------|
| `ddicdiActivity` | DDI-CDI Activity class (DDICDILibrary/Classes/Process) -- describes tasks using `cdi:Activity`, `cdi:Step`, and `cdi:Parameter`. Includes `cdi:definition` (InternationalString), `cdi:start`/`cdi:end` (timestamps), `cdi:hasInternal` (ControlLogic), `cdi:entityUsed`/`cdi:entityProduced` (References), and `cdi:has_Step` with `cdi:script` (CommandCode). SHACL shapes for Activity and Step. |
| `ddicdiDataTypes` | Shared DDI-CDI data types used across BBs: identifiers (`cdi:Identifier`, `cdi:NonDdiIdentifier`, `cdi:IRDI`), names (`cdi:ObjectName`, `cdi:IndividualName`, `cdi:OrganizationName`), contact information (`cdi:ContactInformation`, `cdi:Address`, `cdi:Email`, `cdi:Telephone`, `cdi:WebLink`), references (`cdi:Reference`, `cdi:ControlledVocabularyEntry`, `cdi:PairedControlledVocabularyEntry`), strings (`cdi:InternationalString`, `cdi:LanguageString`), and others (`cdi:DateRange`, `cdi:CombinedDate`, `cdi:PrivateImage`, `cdi:CatalogDetails`, `cdi:AccessLocation`). |
| `ddicdiIndividual` | DDI-CDI Individual agent (person) with `cdi:individualName` (IndividualName), `cdi:contactInformation`, and identification. Refs `ddicdiDataTypes` for shared data types. |
| `ddicdiMachine` | DDI-CDI Machine agent (software/hardware) with `cdi:accessLocation`, `cdi:function`, `cdi:machineInterface`, and `cdi:typeOfMachine`. Refs `ddicdiDataTypes` for shared data types. |
| `ddicdiOrganization` | DDI-CDI Organization agent (group/institution) with `cdi:organizationName` (OrganizationName), `cdi:contactInformation`, and identification. Refs `ddicdiDataTypes` for shared data types. |
| `ddicdiProcessingAgent` | DDI-CDI ProcessingAgent that orchestrates activities via `cdi:performs` and `cdi:operatesOn` (ProductionEnvironment references). Refs `ddicdiDataTypes` for shared data types. |
| `ddicdiAgent` | Umbrella building block composing the 4 agent subtypes (`ddicdiIndividual`, `ddicdiMachine`, `ddicdiOrganization`, `ddicdiProcessingAgent`) via root `anyOf` of `$ref` to each sub-BB. |
| `ddicdiValueDomain` | DDI-CDI ValueDomain (DDICDILibrary/Classes/Representations) -- multi-root BB covering both `cdi:SubstantiveValueDomain` (subject-matter values) and `cdi:SentinelValueDomain` (processing/missing-value codes like SAS `.R`, SPSS `999`). Includes `cdi:isDescribedBy` (ValueAndConceptDescription with min/max bounds, regex, classification level), `cdi:takesValuesFrom` (refs `ddicdiEnumerationDomain`), `cdi:takesConceptsFrom` (Substantive/SentinelConceptualDomain), and `cdi:platformType` (sentinel only). |
| `ddicdiEnumerationDomain` | DDI-CDI EnumerationDomain — base class acting as an extension point so all codifications (codelist, statistical classification, etc.) are usable as enumerated value domains. Refs LevelStructure, CategorySet, Concept. |
| `ddicdiCodeList` | DDI-CDI CodeList (extends EnumerationDomain) — collection of `cdi:Code`s with their `cdi:CodePosition`s. Both targets reachable via `cdi:has` (merged `anyOf`). |
| `ddicdiStatisticalClassification` | DDI-CDI StatisticalClassification (extends EnumerationDomain) — full classification with `cdi:has` reaching ClassificationItem / ClassificationItemPosition / LevelStructure, plus `cdi:isMaintainedBy` (refs `ddicdiOrganization`), `cdi:isIndexedBy` (ClassificationIndex), and self-references for variant/successor/predecessor lineage. |
| `ddicdiControlledVocabularyEntry` | DDI-CDI ControlledVocabularyEntry — entry from an externally maintained controlled vocabulary. 5 properties: `cdi:entryReference`, `cdi:entryValue`, `cdi:name`, `cdi:valueForOther`, `cdi:vocabulary`. Same shape as the inlined `dt-ControlledVocabularyEntry` `$def` in `ddicdiDataTypes`. |
| `ddicdiDataStructure` | DDI-CDI DataStructure — multi-root BB covering DataStructure plus the four leaf subclasses (`Dimensional`, `KeyValue`, `Long`, `Wide`). Inherits component properties from DataStructureComponent: `cdi:has → ForeignKey` (1..*), `cdi:identifier`, `cdi:isDefinedBy → RepresentedVariable` (refs `ddicdiRepresentedVariable`), `cdi:semantic`, `cdi:specialization`. |
| `ddicdiDataStructureComponent` | DDI-CDI DataStructureComponent subclasses (IdentifierComponent, MeasureComponent, AttributeComponent, DimensionComponent, VariableValueComponent, VariableDescriptorComponent). |
| `ddicdiRepresentedVariable` | DDI-CDI RepresentedVariable — variable definition with `cdi:takesSubstantiveValuesFrom` / `cdi:takesSentinelValuesFrom` (refs `ddicdiValueDomain`), conceptual domains, unit-of-measure, and intended data type. Pulled out as its own BB to break the DataStructure → RepresentedVariable → ValueDomain transitive cascade. |
| `ddicdiInstanceVariable` | DDI-CDI InstanceVariable plus the RepresentedVariable property set (ConceptualVariable-level properties excluded). |
| `ddicdiPresentationalVariable` | DDI-CDI ReferenceVariable / DescriptorVariable — long-format presentational variables. |
| `ddicdiLogicalRecord` | DDI-CDI LogicalRecord. |
| `ddicdiLogicalRecordRepository` | DDI-CDI LogicalRecordRepository — successor to the retired `DataStore` class (renamed and relocated to the FormatDescription package in the 2026-03 model). `$defs` for LogicalRecordRepositoryStructure, LogicalRecordRelationship (successor to RecordRelation), and InstanceVariableMap. |
| `ddicdiPhysicalDataSet` | DDI-CDI PhysicalDataSet subclasses (Wide / Long / Dimensional / Tabular / Structured DataSet). |
| `ddicdiPhysicalMapping` | DDI-CDI PhysicalMapping — successor to the retired `ValueMapping` class; describes how an InstanceVariable's values are physically represented. Root validates `cdi:PhysicalMapping` / `cdi:TextMapping` / `cdi:LocatorMapping`; `$def` for PhysicalMappingPosition. |
| `ddicdiStatistics` | DDI-CDI Statistics / CategoryStatistics / StatisticsCollection — summary and per-category statistics for an instance variable. |
| `ddicdiKeyValueStructure` | DDI-CDI KeyValueStructure family (KeyValue package): KeyValueStructure, KeyValueDataStore, InstanceKey, MainKeyMember, ContextualComponent, SyntheticIdComponent. |
| `ddicdiCollections` | DDI-CDI CollectionsPattern: the generic Collection / List / Map / Member / MemberRelationship / Position / Structure / Comparison machinery. |

### skosProperties

W3C SKOS vocabulary building blocks for controlled vocabulary and codelist representation.

| Building Block | Description |
|----------------|-------------|
| `skosConceptScheme` | SKOS ConceptScheme with `skos:hasTopConcept`, prefLabel, and nested concepts. Composed by `cdifConceptScheme` (cdifProfile) and the archived `CDIFCodelistProfile`. |
| `skosConcept` | SKOS Concept with prefLabel, notations, broader/narrower/related hierarchical relations, cross-scheme mapping properties, and documentary notes. Defines `$defs`: ConceptRef, LanguageTaggedValue. |
| `skosCollection` | SKOS Collection and OrderedCollection. Collection groups concepts via `skos:member`; OrderedCollection preserves ordering via JSON-LD `@list`. References `skosConcept` for concept items. |

### schemaorgProperties

Schema.org vocabulary building blocks for reusable metadata components.

| Building Block | Description |
|----------------|-------------|
| `instrument` | Generic instrument or instrument system -- typed `schema:Product` (`schema:Thing` allowed, not required). Supports hierarchical instrument systems via `schema:hasPart` for sub-components. Instruments are nested within `prov:used` items via a `schema:instrument` sub-key (instruments are `prov:Entity` subclasses). Referenced by `cdifProvActivity`, `provActivity`, and `xasInstrument`. |
| `statisticalVariable` | `schema:StatisticalVariable` — a variable representing a statistical measure. Properties: `@type`, `@id`, `schema:name`, `schema:description`, `schema:measurementTechnique`, `schema:statType`, `schema:measuredProperty`. Uses `definedTerm` building block. |
| `actionResult` | The `schema:result` of a `schema:Action` on a WebAPI distribution — the format/serialization of the data the service returns. Typed `schema:DataDownload` but with **no** `schema:contentUrl`/`schema:contentSize` (the response is generated per request). Properties: `@type`, `schema:name`, `schema:description`, `schema:encodingFormat`, `dcterms:conformsTo`. Referenced by the `action` BB's `schema:result`. |
| `labeledLink` | A resolvable URL with an optional `schema:name` and `schema:description`, typed `schema:CreativeWork`. Optionally carries the DCAT relation surface (`dcat:hadRole`, `dcterms:relation`) for a link expressing a typed relationship. Absorbed the former `cdifDataType/cdifReference` block (2026-09-23). |
| `linkRole` | A typed link, `schema:LinkRole`: `schema:linkRelationship` names how the target relates to the subject, `schema:target` carries the `schema:EntryPoint` linked to. Used by `cdifCore` and `instrument` for `schema:relatedLink`. |

#### Choosing between `labeledLink` and `linkRole`

Two link blocks, with a clean division:

- **`labeledLink`** — for **a work at a URL**. A licence, a terms-of-service
  document, a manual, a landing page. The value *is* the thing being pointed at.
- **`linkRole`** — for **a typed relationship to a target**. "The canonical
  version of this", "the download endpoint for this", "the calibration record for
  this instrument". The relationship is the point, and `schema:linkRelationship`
  names it.

The test is whether the relationship carries information. A licence link needs no
role -- it is a licence -- so wrapping it in a `schema:LinkRole` only forces every
consumer through an indirection to reach the document. A related-resource link is
meaningless without one: "related how?"

This is why one block does not serve both. In the corpus, `schema:license` and
`schema:conditionsOfAccess` appear 36 times as plain strings or `CreativeWork`s
and never as a `LinkRole`; `schema:relatedLink` is the reverse.

Both were consolidated on 2026-09-23 from four overlapping definitions.
`cdifDataType/cdifReference` was `labeledLink` plus two optional properties and is
now retired to `archive/`; `linkRole` was defined inline inside the `cdifCore`
profile, where nothing else could reuse it, which is why `instrument` had defined
the same property with a different shape.

Note that `ddiProperties` keeps its own `dt-Reference` (`cdi:uri`,
`cdi:ddiReference`, `cdi:semantic`). That is the canonical DDI-CDI datatype, not a
CDIF link, and it is deliberately not part of this consolidation.

### provProperties

PROV-O provenance building blocks.

| Building Block | Description |
|----------------|-------------|
| `generatedBy` | CDIF core provenance activity -- minimal `prov:Activity` whose optional `prov:used` items are strings or objects carrying an `@id` (an open reference: profiles may describe the entity in place). Extended, only by narrowing, by `cdifProvActivity` and `provActivity` (see agents.md §"prov:used (core definition)"). |
| `provActivity` | PROV-O native provenance activity -- extends `generatedBy` with W3C PROV-O properties (`prov:wasAssociatedWith`, `prov:startedAtTime`, `prov:endedAtTime`, `prov:atLocation`, `prov:wasInformedBy`, `prov:generated`). Uses schema.org fallbacks only where PROV-O has no equivalent (name, description, methodology, status). `prov:used` items are strings, `{@id}` references, or inline `prov:Entity` nodes with an `@id`. |
| `derivedFrom` | Provenance derivation -- `prov:wasDerivedFrom` linking. |

### Provenance Layering

The repository implements a three-tier provenance architecture:

| Tier | Building Block | Introduced At | Description |
|------|---------------|---------------|-------------|
| 1 (simple) | `generatedBy` (provProperties) | `cdifCore` | Minimal `prov:Activity` — optional `prov:used` items are strings or `@id` references |
| 2 (extended) | `cdifProvActivity` (cdifDataType) | `cdifComplete` (via `cdifProvenance`, both in `cdifProfile/`) | Extends `generatedBy` with schema.org Action properties (`schema:agent`, `schema:actionProcess`, `schema:object`, `schema:result`, temporal bounds, location). Requires `@type: ["schema:Action", "prov:Activity"]`. Records what the activity used with `schema:instrument` (instruments, software and reagents, told apart by a required Wikidata kind term in `schema:additionalType`) and `schema:object` (inputs), and requires at least one of `schema:instrument`, `schema:object` or `schema:actionProcess`. The `cdifProvenance` building block wraps `cdifProvActivity` items in the `prov:wasGeneratedBy` root property. |
| 3 (domain) | `xasGeneratedBy`, etc. | Domain-specific profiles | Extend `cdifProvActivity` with domain-specific instrument types, agents, and additional properties (see [ddeBuildingBlocks](https://github.com/usgin/ddeBuildingBlocks), [geochemBuildingBlocks](https://github.com/usgin/geochemBuildingBlocks)) |

### xasProperties

| Building Block | Description |
|----------------|-------------|
| `xasSample` | Material sample that is the `schema:mainEntity` of an XAS analysis (extends `schema:Product`). |
| `xasInstrument` | XAS instrument with `schema:hasPart` for hierarchical sub-components (refs generic instrument building block). |
| `xasFacility` | XAS facility (synchrotron source / beamline host). |
| `xasGeneratedBy` | XAS analysis event — extends `cdifProvActivity` with `xas:analysisevent` typing, XAS facility location, sample object, XAS-specific instrument types (one `schema:instrument` item per instrument), and XAS additional properties (`xas:edgeenergy`, `xas:calibrationmethod`, etc.). |
| `xasXdiTabularTextDataset` | XDI data structure description — fixed-width tabular text dataset for XAS experiment results. |
| `xasCore` | XAS mandatory properties — requires an `nxs:BaseClass/NXsource` peer (via `xas:source`) and an `nxs:BaseClass/NXmonochromator` peer (via `xas:xraymonochromator`) with `xas:dspacing`, `xas:monochromatortype`, `xas:reflectionplane` propertyIDs; requires `schema:keywords` tagged with `schema:about "element.edge"` (XDI dictionary) and `schema:about "element.symbol"` (SWEET matrElement); pins `schema:variableMeasured.schema:propertyID` to the XAS SKOS concept URIs. |
| `xasOptional` | Optional XAS content (a module, not a conformance tier — it declares nothing required, so its URI is not claimed) — beamline (`xas:beamline`) operational properties, sample-environment propertyIDs, and activity-level propertyIDs (`xas:edgeenergy`, `xas:calibrationmethod`, `xas:experimentdocumentation`, `xas:installedoptions`). |

**XAS SKOS glossary.** The `xas:` prefix binds to `https://w3id.org/cdif/xas/`, whose concepts are curated in the CDIF-4-XAS project [XAS-CDIF](https://github.com/smrgeoinfo/XAS-CDIF/) repo (source: `XAS_Glossary_SKOS_v2.json`). A browsable HTML view is published to <https://smrgeoinfo.github.io/XAS-CDIF/>. Every `xas:*` URI used as a `schema:propertyID` or `schema:additionalType` value in a CDIF-XAS metadata record resolves to a SKOS concept there.

**JSON-LD URI serialization policy (XAS profile).** URI values on `schema:propertyID` and `schema:additionalType` must be JSON-LD IRI references (`{"@id": "xas:foo"}`), not string literals. Bare-string CURIEs are still valid on the underlying schemas (for free-label values like `"MaterialSample"`), but the XAS profiles' `contains` checks require the `{"@id":}` object form for URI-shaped values, and a SHACL rule in `schemaorgProperties/additionalProperty/rules.shacl` (`cdifd:PropertyIDUriShouldBeIRIShape` + `cdifd:AdditionalTypeUriShouldBeIRIShape`) flags string literals matching the `prefix:localname` pattern as violations. Cross-BB URI CURIEs like `dcat:CatalogRecord` and `wd:Q3099911` currently remain bare strings and are surfaced by SHACL as advisory reports pending a future migration.

## Building Block Conformance URIs

Each building block that represents a CDIF specification component declares a required `dcterms:conformsTo` URI in the metadata catalog record (`schema:subjectOf`). When building blocks are composed into profiles via `allOf`, these constraints roll up automatically — the conformsTo array must include URIs for **all** constituent building blocks. Corresponding SHACL shapes enforce the same constraints via `sh:hasValue` on `dcterms:conformsTo`.

See [agents.md → Building Block Conformance URIs](agents.md#building-block-conformance-uris) for the canonical table of URIs, the per-profile rollup, the URI convention (no trailing slash), and the JSON Schema / SHACL patterns used to enforce them.

## Building Block Identifiers and Web Resolution

Each building block has a persistent HTTP URI under `https://w3id.org/cdif/bbr/metadata/`. The URI pattern is:

```
https://w3id.org/cdif/bbr/metadata/{category}/{name}
```

where `{category}` is one of `schemaorgProperties`, `cdifDataType`, `provProperties`, `qualityProperties`, `xasProperties`, `skosProperties`, `bioschemasProperties`, or `profiles/cdifProfile` / `profiles/cdifCompositeProfile`, and `{name}` is the building block directory name (e.g., `person`, `cdifProvActivity`, `xasGeneratedBy`, `cdifCore`, `CoreDiscovery`).

Examples:
- `https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person`
- `https://w3id.org/cdif/bbr/metadata/cdifDataType/cdifProvActivity`
- `https://w3id.org/cdif/bbr/metadata/xasProperties/xasGeneratedBy`

The register root `https://w3id.org/cdif/bbr/metadata` resolves to the building blocks viewer home page.

All redirects use HTTP 303 (See Other).

### Content negotiation

A single building block URI serves different representations depending on the `Accept` header:

| Accept header | Returns |
|---|---|
| `text/html` (default) | Landing page in the building blocks viewer |
| `application/schema+json` | JSON Schema (JSON format) |
| `application/yaml` | JSON Schema (YAML format) |
| `text/turtle` | SHACL validation rules (Turtle) |
| `application/ld+json` | JSON-LD context |
| `application/json` | Full JSON documentation |

```bash
# Landing page (browser default)
curl -L https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person

# JSON Schema
curl -L -H "Accept: application/schema+json" \
  https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person

# SHACL rules
curl -L -H "Accept: text/turtle" \
  https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person

# JSON-LD context
curl -L -H "Accept: application/ld+json" \
  https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person
```

### Explicit sub-path resources

These resolve directly to the named resource regardless of `Accept` header:

| Sub-path | Returns |
|---|---|
| `.../{category}/{name}/schema` | JSON Schema (YAML; or JSON via `Accept: application/json`) |
| `.../{category}/{name}/resolved` | Resolved schema -- all `$ref` inlined (JSON) |
| `.../{category}/{name}/shacl` | SHACL validation rules (Turtle) |
| `.../{category}/{name}/context` | JSON-LD context |

```bash
curl -L https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person/schema
curl -L https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person/resolved
curl -L https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person/shacl
curl -L https://w3id.org/cdif/bbr/metadata/schemaorgProperties/person/context
```

## License

This work is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).

## Acknowledgments

This material is based upon work supported by the National Science Foundation (NSF) under awards 2012893, 2012748, and 2012593.
