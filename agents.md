# Agents Guide: OGC Building Blocks Repository

This document explains how to work with this repository — the building block structure, authoring rules, validation workflow, and the schema resolver tool.

## What This Repository Is

This repository contains modular schema components following the [OGC Building Blocks](https://opengeospatial.github.io/bblocks/) pattern. Each building block is a self-contained directory with a JSON Schema, JSON-LD context, metadata, and description. Building blocks compose into profiles that define complete metadata schemas for specific use cases.

The repository is included as a git submodule in the [IEDA Data Submission Portal](https://github.com/smrgeoinfo/IEDADataSubmission) monorepo.

## Repository Structure

```
metadataBuildingBlocks/
├── _sources/                        # All building block sources
│   ├── schemaorgProperties/         # Core schema.org property types
│   │   ├── person/                  # schema:Person
│   │   ├── organization/            # schema:Organization
│   │   ├── identifier/              # schema:identifier (PropertyValue)
│   │   ├── definedTerm/             # schema:DefinedTerm
│   │   ├── definedTermSet/          # schema:DefinedTermSet (controlled vocab / list of DefinedTerms)
│   │   ├── additionalProperty/      # schema:PropertyValue for soft-typed properties
│   │   ├── variableMeasured/        # schema:variableMeasured (PropertyValue)
│   │   ├── statisticalVariable/     # schema:StatisticalVariable
│   │   ├── spatialExtent/           # schema:Place (bounding box, facility/lab base)
│   │   ├── temporalExtent/          # schema:temporalCoverage
│   │   ├── dataDownload/            # schema:DataDownload
│   │   ├── labeledLink/             # schema:CreativeWork -- a work at a URL (+ optional DCAT relation surface)
│   │   ├── linkRole/               # schema:LinkRole -- a typed relationship to a schema:EntryPoint target
│   │   ├── monetaryGrant/            # schema:MonetaryGrant (funding acknowledgement)
│   │   ├── webAPI/                  # schema:WebAPI
│   │   ├── action/                  # schema:Action
│   │   ├── agentInRole/             # schema:Role wrapping Person/Org
│   │   └── instrument/              # schema:Thing/Product instrument
│   ├── cdifDataType/                # CDIF data-type / value-object BBs (renamed 2026-05 from cdifProperties; profile-level BBs that used to live here moved to profiles/cdifProfile/)
│   │   ├── cdifCatalogRecord/       # dcat:CatalogRecord metadata-about-metadata
│   │   ├── cdifProvActivity/         # CDIF provenance activity (extends generatedBy)
│   │   ├── cdifTabularData/         # CDIF tabular data description
│   │   ├── cdifDataCube/            # CDIF data cube description
│   │   ├── cdifInstanceVariable/    # CDIF Instance Variable: profile of cdi:InstanceVariable / schema:PropertyValue for schema:variableMeasured items (with cdi:role / cdif:qualifies). Renamed 2026-05 from cdifVariableMeasured.
│   │   ├── cdifPhysicalMapping/     # CDIF physical mapping — per-field physical representation of a variable in a distribution
│   │   ├── cdifTextMapping/         # CDIF TextMapping — per-field text-format mapping (specialization of PhysicalMapping)
│   │   ├── cdifLocatorMapping/      # CDIF LocatorMapping — per-field locator for structured data
│   │   ├── cdifTabularTextDataSet/  # CDIF TabularTextDataSet co-type on a DataDownload
│   │   ├── cdifStructuredDataSet/   # CDIF StructuredDataSet co-type on a DataDownload
│   │   ├── cdifStatistics/          # CDIF Statistics / CategoryStatistics / StatisticsCollection
│   │   ├── cdifOpenApi/             # OpenAPI-aligned WebAPI distribution (alternative to schemaorgProperties/webAPI)
│   │   ├── cdifKey/                 # CDIF Key — ordered set of cdi:InstanceVariables that uniquely identify a data instance
│   │   ├── cdifEnumerationDomain/   # CDIF Enumeration Domain — extension point that documents a codification as a cdif:EnumerationDomain
│   │   ├── cdifValueDomain/         # CDIF Value Domain — cdi:SubstantiveValueDomain + cdi:SentinelValueDomain
│   │   ├── cdifRepresentedVariable/ # CDIF RepresentedVariable — conceptual variable definition referenced by Data Structure components
│   │   ├── cdifDataStructureComponent/  # CDIF DataStructureComponent — component subclasses (Identifier / Measure / Attribute / Dimension / VariableValue / VariableDescriptor)
│   │   └── cdifDescriptorVariable/  # CDIF DescriptorVariable + DescriptorValueDomain — long-format pattern
│   ├── provProperties/              # W3C PROV provenance types
│   │   ├── generatedBy/             # prov:wasGeneratedBy (Activity)
│   │   ├── provActivity/            # PROV-O native activity (extends generatedBy)
│   │   └── derivedFrom/             # prov:wasDerivedFrom
│   ├── ddiProperties/               # DDI-CDI data description types (most generated from XMI via ../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py; reconciled with the 2026-03 DDI-CDI model)
│   │   ├── ddicdiActivity/          # DDI-CDI Activity (Process package)
│   │   ├── ddicdiAgent/             # DDI-CDI Agent (umbrella: refs 4 agent sub-BBs)
│   │   ├── ddicdiIndividual/        # DDI-CDI Individual (person)
│   │   ├── ddicdiMachine/           # DDI-CDI Machine (software/hardware)
│   │   ├── ddicdiOrganization/      # DDI-CDI Organization (group/institution)
│   │   ├── ddicdiProcessingAgent/   # DDI-CDI ProcessingAgent (orchestrates activities)
│   │   ├── ddicdiDataTypes/          # DDI-CDI structured data types (from DDICDILibrary/DataTypes; incl. CorrespondenceDefinition, StructureSpecification)
│   │   ├── ddicdiValueDomain/       # DDI-CDI ValueDomain (SubstantiveValueDomain + SentinelValueDomain)
│   │   ├── ddicdiEnumerationDomain/ # DDI-CDI EnumerationDomain (base for codifications)
│   │   ├── ddicdiCodeList/          # DDI-CDI CodeList (Code + CodePosition collections)
│   │   ├── ddicdiStatisticalClassification/  # DDI-CDI StatisticalClassification (with ClassificationItems and LevelStructure)
│   │   ├── ddicdiControlledVocabularyEntry/  # DDI-CDI ControlledVocabularyEntry (entry in an external vocabulary)
│   │   ├── ddicdiInstanceVariable/  # DDI-CDI InstanceVariable + RepresentedVariable property set (ConceptualVariable-level props excluded)
│   │   ├── ddicdiRepresentedVariable/  # DDI-CDI RepresentedVariable (variable definition with VD/CD ranges)
│   │   ├── ddicdiPresentationalVariable/  # DDI-CDI ReferenceVariable / DescriptorVariable (long-format presentational variables)
│   │   ├── ddicdiLogicalRecord/     # DDI-CDI LogicalRecord
│   │   ├── ddicdiLogicalRecordRepository/  # DDI-CDI LogicalRecordRepository — successor to the retired DataStore class (+ LogicalRecordRepositoryStructure, LogicalRecordRelationship, InstanceVariableMap)
│   │   ├── ddicdiPhysicalDataSet/   # DDI-CDI PhysicalDataSet subclasses (Wide/Long/Dimensional/Tabular/Structured DataSet)
│   │   ├── ddicdiPhysicalMapping/   # DDI-CDI PhysicalMapping / TextMapping / LocatorMapping — successor to the retired ValueMapping class
│   │   ├── ddicdiDataStructure/     # DDI-CDI DataStructure (Dimensional/Long/Wide variants + shared key structures)
│   │   ├── ddicdiDataStructureComponent/  # DDI-CDI DataStructureComponent subclasses
│   │   ├── ddicdiStatistics/        # DDI-CDI Statistics / CategoryStatistics / StatisticsCollection
│   │   ├── ddicdiKeyValueStructure/ # DDI-CDI KeyValue package (KeyValueStructure, KeyValueDataStore, InstanceKey, ...)
│   │   └── ddicdiCollections/       # DDI-CDI CollectionsPattern (Collection, List, Map, Member, Structure, ...)
│   ├── odrlProperties/               # W3C ODRL 2.2 policy types (draft, for cdifAccess)
│   │   ├── odrlPolicy/              # Policy + Set/Offer/Agreement/Request/Ticket/Assertion/Privacy rules
│   │   ├── odrlRule/                # Permission, Prohibition, Duty (duty/remedy/consequence)
│   │   ├── odrlAction/              # action reference or rdf:value + refinement
│   │   ├── odrlConstraint/          # Constraint, LogicalConstraint (and/or/xone/andSequence)
│   │   ├── odrlParty/               # Party, PartyCollection
│   │   ├── odrlAsset/               # Asset, AssetCollection
│   │   ├── odrlTerms/               # type library: open action/operand IRIs, closed ConflictTerm
│   │   └── odrlOffer/               # CDIF Access profile of odrl:Offer (allOf odrlPolicy)
│   ├── skosProperties/               # W3C SKOS vocabulary types
│   │   ├── skosConceptScheme/       # skos:ConceptScheme
│   │   ├── skosConcept/            # skos:Concept
│   │   └── skosCollection/          # skos:Collection / skos:OrderedCollection
│   ├── qualityProperties/           # Data quality types
│   │   └── qualityMeasure/          # Quality measure definitions
│   ├── bioschemasProperties/         # Bioschemas vocabulary types
│   │   └── cdifBioschemasProperties/  # Lab protocols, samples, workflows
│   ├── xasProperties/               # X-ray Absorption Spectroscopy types
│   │   ├── xasSample/               # XAS sample (extends schema:Product)
│   │   ├── xasInstrument/           # XAS instrument (beamline, synchrotron)
│   │   ├── xasFacility/             # XAS facility (synchrotron source)
│   │   ├── xasGeneratedBy/          # XAS analysis event (extends cdifProvActivity)
│   │   ├── xasCore/                 # XAS mandatory tier (required constraints)
│   │   └── xasOptional/             # XAS optional tier (optional fields, no requirements)
│   └── profiles/                    # Profile modules + composite profiles (split 2026-05)
│       ├── cdifProfile/             # Profile MODULE BBs (tight; each adds one slice; NO composes of cdifCore)
│       │   ├── cdifCore/            # Foundational schema:Dataset shape (identifiers, distribution, agents, license, subjectOf → CatalogRecord, etc.)
│       │   ├── cdifDiscovery/       # Discovery extensions: measurementTechnique, variableMeasured, spatialCoverage, temporalCoverage, hasQualityMeasurement
│       │   ├── cdifDataDescription/ # Per-variable physicalDataType, primaryKey, statistics, distribution-level cdif:hasPhysicalMapping (PhysicalMapping / TextMapping / LocatorMapping), cdif:characterSet
│       │   ├── cdifDataStructure/   # cdif:isStructuredBy on each distribution → DataStructure / Dimensional / Long / Wide variants; six component subtypes; PrimaryKey + ForeignKey over RepresentedVariables (each membership wrapped with required cdif:position integer)
│       │   ├── cdifManifest/  # schema:hasPart on a DataDownload (ZIP etc.); required when encodingFormat contains application/zip; conformsTo cdif/manifest/2.0. Merged from the previous cdifArchive BB; archivePart $defs are local. Also dataset-level schema:hasPart: the dataset (and any part with parts) is typed schema:Collection; a part is an @id reference or a reachable CreativeWork; member datasets get the lighter CDIFCollectionMemberShape, which is this module's (cdifCore does not read schema:hasPart) (see the block's description.md)
│       │   ├── cdifProvenance/      # prov:wasGeneratedBy → cdifProvActivity[] (instruments, agents, methodology, temporal bounds, action chaining)
│       │   ├── cdifCodelist/        # CDIF Codelist — skos:ConceptScheme constrained for CDIF use
│       │   └── cdifConceptScheme/   # SKOS ConceptScheme wrapper (thin)
│       ├── cdifCompositeProfile/    # COMPOSITE profiles — thin allOf chains; what instance docs validate against
│       │   ├── CoreDiscovery/                  # composes cdifCore + cdifDiscovery
│       │   ├── DiscoveryDataDescription/            # composes cdifCore + cdifDiscovery + cdifDataDescription
│       │   ├── DiscoveryDataDescriptionStructure/    # + cdifDataStructure
│       │   ├── xasDocument/                     # cdifCore + cdifDiscovery + cdifDataDescription + cdifDataStructure + xasCore + xasOptional
│       │   └── cdifComplete/                    # Everything (incl. ArchiveDistribution + Provenance)
│       └── archive/                 # Deprecated / not-promoted-to-composite (e.g. CDIFCodelistProfile)
├── tools/
│   ├── resolve_schema.py            # Schema resolver (see below)
│   ├── convert_for_jsonforms.py     # JSON Forms converter (see below)
│   ├── compare_schemas.py           # Schema comparison tool
│   ├── validate_instance.py         # Profile-aware validation tool
│   ├── validate_examples.py         # Validates all examples against resolved schemas (JSON Schema only)
│   ├── validate_shacl.py            # Standalone SHACL validation for a BB/profile (gathers rules transitively, expands JSON-LD, runs pyshacl)
│   ├── test_fail_cases.py           # Do tests/*-fail.json fail JSON Schema for the reason their filename names? (--strict, --coverage)
│   ├── cross_check_fail_cases.py    # Does SHACL also flag each tests/*-fail.json? Report-only JSON Schema vs SHACL disagreements (see below)
│   ├── cdif_record_to_html.py       # Renders a CDIF record as tabbed HTML; tabs chosen from the record's declared conformsTo (see below)
│   ├── cdif_viewer_app.py          # Pick-and-render app for the above; opens a file, a URL or a sample (stdlib http.server)
│   ├── augment_register.py          # Adds resolvedSchema URLs to register.json
│   ├── regenerate_schema_json.py    # Regenerates *Schema.json files from schema.yaml sources
│   ├── rename_cdif_properties.py    # Converts records and sources to the 2.0 property names (D29, D41)
│   ├── affected_blocks.py           # Reverse-$ref closure of a change set; narrows the PR drift check (see below)
│   ├── test_redirects.py            # Tests w3id.org redirect rules for building block URIs
│   ├── audit_cdif_vocabulary.py     # Inventories every cdif: term for ontology authoring (see below)
│   ├── audit_building_blocks.py     # Comprehensive BB repo audit (pluggable to any repo)
│   ├── audit_bb_descriptions.py     # description.md prose vs the current schema
│   ├── audit_shacl_coverage.py      # Compares schema.yaml properties vs rules.shacl shapes
│   ├── audit_ddi_xmi_consistency.py # Audits ddiProperties BBs vs a DDI-CDI EA XMI export (missing/renamed classes, attr/assoc drift; --dump-class)
│   ├── generate_custom_report.py    # Custom validation report with SHACL severity breakdown
│   ├── generate_property_tree2.py   # Generates propertyTree_2 + notes worksheets from resolved schemas
│   ├── generate_pv_comparison.py    # Generates Word doc comparing PropertyValue implementations across BBs
│   ├── sync_resolve_schema.py       # Syncs shared tool scripts to domain BB repos
│   └── cors_server.py               # CORS dev server for local testing
└── .github/workflows/               # Validation + JSON Forms generation + custom Pages deploy

Domain-specific building blocks (moved to separate repositories):
  ddeBuildingBlocks/     → DDEproperties/ + DDEProfiles/       (github.com/usgin/ddeBuildingBlocks)
  geochemBuildingBlocks/ → adaProperties/ + adaProfiles/       (github.com/usgin/geochemBuildingBlocks)  [formerly in this repo]
  ecrrBuildingBlocks/    → ecrrProperties/ + ecrrProfiles/     (github.com/usgin/ecrrBuildingBlocks)
```

## Building Block Composition

**Composites** (`profiles/cdifCompositeProfile/`) are pure `allOf` compositions of module `$ref`s, with no inline property definitions. **Modules** (`profiles/cdifProfile/`) are not: each carries inline properties, and `cdifCodelist` and `cdifConceptScheme` compose no other module -- they are building blocks filed under `profiles/`, referencing only datatype and agent blocks. Verified 2026-09-11; the earlier blanket statement covered composites only. Unlike the other profiles, those two accept **a single value or an array** for every repeatable SKOS and schema.org property of a scheme or concept (toolkit decision D66); the catalog record (`schema:subjectOf`) keeps arrays. `cdifEnumerationDomain` embeds `cdifCodelist`, so this holds for a codelist inside a data description too.

Some building blocks define **item-level schemas** (e.g., a provenance activity object, an archive distribution item) rather than root-level dataset properties. Placing these directly in a profile's `allOf` would apply their constraints to the root object. **Wrapper building blocks** solve this by defining the root-level property (e.g., `prov:wasGeneratedBy`, `schema:distribution`) whose items reference the item-level building block.

| Wrapper BB | Root Property | Wraps |
|------------|--------------|-------|
| `cdifProvenance` | `prov:wasGeneratedBy` (array) | `cdifProvActivity` |
| `cdifManifest` | `schema:distribution` (adds archive option) | `cdifArchive` |

## BB Root Convention: Node-only schemas, no `@graph` wrapper

A building block's `schema.yaml` validates a **single Node** (or, for multi-class BBs, an `anyOf` of Node `$defs`). It does NOT include the {single | array | `{@context, @graph}`} wrapper trio at root. The wrapping responsibility belongs to **profiles** that compose BBs — they decide whether the document is a single Node, an unwrapped array, or a `@graph`-style JSON-LD document.

Single-class root:
```yaml
type: object
properties:
  "@type":
    type: array
    items: { type: string }
    contains: { const: "cdi:EnumerationDomain" }
    minItems: 1
  ...
required: [ "@type" ]
$defs:
  ...helpers (only types not already a BB on their own)...
```

Multi-class root (e.g. `ddicdiValueDomain`):
```yaml
anyOf:
  - $ref: '#/$defs/SubstantiveValueDomain'
  - $ref: '#/$defs/SentinelValueDomain'
$defs:
  SubstantiveValueDomain:
    ...
  SentinelValueDomain:
    ...
```

Examples should use single-Node form. The historical wrapper pattern (with `anyOf` over single/array/@graph branches) was removed in favor of this cleaner shape; `uml_to_schema.py` (now in cdif-umlmodel/cdifjsonxmi) and the resolver both follow it.

## Class Targets: inline-or-ref by default

For any property whose UML type is a class (a node, not a literal/datatype), the generated schema emits the JSON-LD embed-or-link pattern:

```yaml
"cdi:isMaintainedBy":
  anyOf:
    - $ref: ../ddicdiOrganization/schema.yaml   # external BB if one exists
    - $ref: ../ddicdiDataTypes/schema.yaml#/$defs/id-reference
```

Resolution order for the first `$ref`:
1. Another BB in this repo whose root class matches the target — `$ref` to that BB's `schema.yaml`.
2. Otherwise inline the class as a local `$def`.

The second `$ref` (to `id-reference`) lets a JSON-LD document carry just `{"@id": "..."}` instead of the full inline node.

**Principle:** local `$defs` are only for classes not already owned by another BB. As more classes get pulled out into their own BBs, more property targets resolve through the external-`$ref` path.

**Sealed bare-`{@id}` references (2026-08).** The reference alternative of an `anyOf` — the `{"@id": "..."}` shape — is `additionalProperties: false` with `required: ['@id']`, so a reference slot no longer silently accepts an arbitrary inline object that merely happens to carry an `@id` (the old lenient catch-all). The canonical strict form is the **`cdifDataType/objectReference`** BB (`{@id}` only, sealed); new schemas should `$ref` it rather than re-inline a local `id-reference` `$def`. **Only seal a reference alternative of an `anyOf`.** Never add `additionalProperties: false` to an `allOf` member or a catch-all stub: because profiles compose via `allOf`, a sealed member intersected with a richer one becomes unsatisfiable. When a bare reference legitimately carries `@type` or `@context` (e.g. a standalone JSON-LD example doc), either drop those keys or model the node fully — don't loosen the seal.

## Conforming an instrument used by an activity

In the schema.org implementation (`cdifProvActivity`), what an activity used is
recorded with `schema:instrument` and `schema:object` directly on the activity
(see the provenance proposal, profile-provenance
`docs/PROPOSAL_2026-11-11_activity_used_resources.md`). Each `schema:instrument`
item is an `{@id}` reference, or a description in place whose
`schema:additionalType` carries exactly one Wikidata kind term:

```json
"schema:instrument": [
  {
    "@type": ["schema:Product"],
    "schema:name": "Example ICP-MS",
    "schema:additionalType": [{"@id": "xas:beamline"}, {"@id": "https://www.wikidata.org/entity/Q3099911"}]
  }
]
```

- **Kind term in `schema:additionalType`** — `Q3099911` (measuring instrument),
  `Q7397` (software) or `Q2356542` (chemical reagent, also used for reference
  materials). The kind selects the pinned shape (Instrument, Software, Reagent).
  It is read from `additionalType`, not `@type`, because a reagent can be a
  `schema:Product` just as an instrument is. Write it as the Wikidata entity
  IRI, `https://www.wikidata.org/entity/Q…`, or as a `wd:` CURIE bound to
  `https://www.wikidata.org/entity/`; the `/wiki/` page URL is not accepted.
- **`@type`** — an instrument must include `schema:Product`; `schema:Thing` is
  allowed but no longer required. `prov:Entity` is no longer needed: the item is
  not a `prov:used` value.
- The domain type (`xas:beamline`, `xas:source`, …) sits alongside the kind
  term, not instead of it.

`schema:identifier` on an instrument is an **array** slot. (`cdif:name` was one too until 2026-12-14, when it was replaced by a single-string `schema:name`; see *Names, labels and vocabulary values* below.)

Diagnosing a miss is awkward: the top-level error is the unhelpful "not valid
under any of the given schemas" plus a dump of the whole document. Walk
`error.context` to the deepest sub-error.

## prov:used (core definition)

`provProperties/generatedBy` is the CDIF core definition of a
`prov:wasGeneratedBy` value: `@type` contains `prov:Activity`, and `prov:used` is
optional, each item a **string** or an object that carries an **`@id`**. The `@id`
reference is deliberately **open** (not sealed), so an extending profile may
describe the entity in place as long as it keeps the `@id`; a profile that wants
only bare references seals it itself. Role-keyed wrappers (an object whose key
names a role, with no `@id`) are no longer accepted (2026-11, provModelUpdate).

The extending profiles only narrow it: `provActivity` (PROV-O) limits items to a
string, an `{@id}`, or an inline `prov:Entity` with an `@id`; `cdifProvActivity`
(schema.org) does not use `prov:used` and accepts one only in the core shape. It
requires `schema:Action` in `@type` and at least one of `schema:instrument`,
`schema:object` or `schema:actionProcess`. The plan an activity followed is the
`{@id}` form of `schema:actionProcess`; when the activity also records its
procedure as an inline HowTo, that HowTo links the plan with `schema:isBasedOn`.

The pinning rule still holds for any profile that narrows an array of mixed
item shapes: pin with a constraint-only `if/then`, never a re-declared narrower
`anyOf`, because profiles compose via `allOf` and an `anyOf` there intersects
away every base branch it does not re-list.

## Distribution Composition Pattern

Building blocks that add properties to `schema:distribution` items must use partial property patches (no `type`, `anyOf`, `allOf`, or `$ref` at the distribution level) so the resolver's `deep_merge` merges them with cdifCore's `anyOf: [DataDownload, WebAPI]` rather than replacing it.

**Correct** — adds CDI properties without replacing base types:
```yaml
'schema:distribution':
    items:
      properties:
        'cdif:characterSet':
          type: string
```

**Wrong** — `type: array` triggers full replacement, losing DataDownload/WebAPI:
```yaml
'schema:distribution':
    type: array
    items:
      allOf:
        - type: object
          properties: ...
        - anyOf: [...]
```

## Namespace Conventions: `cdi:` and `cdif:`

**Every CDIF property is `cdif:` and camelCase, including those taken from DDI-CDI** (decisions D29 and D41, 2.0 release). `cdi:` (`http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/`) is used for **class names only** (`cdi:InstanceVariable`, `cdi:LongDataStructure`, ...), which did not change. No property name has an underscore: write `cdif:hasDataStructureComponent`, not `cdif:has_DataStructureComponent`. How a CDIF property corresponds to a DDI-CDI one is a mapping, generated from the model by the workbook toolkit in `cdif-umlmodel`, not something the prefix says.

**Converting existing records.** `python tools/rename_cdif_properties.py <files or folders>` rewrites 1.1 and pre-rename names in place (`--check` only reports). The table in that script is the whole mapping. Two names are more than a spelling change: a data structure component's `cdif:isDefinedBy_Variable` is now `cdif:isDefinedByRepresentedVariable`, the same property an InstanceVariable uses (D03), and a foreign key's `cdif:references_PrimaryKey` is now `cdif:references` (D04). Because of the first, a SHACL rule that means "what a component points at" must select by the subject, not by `sh:targetObjectsOf`.

Value shapes that are unchanged by the rename:
- **InternationalString / LabelForDisplay / ObjectName simplification.** Where the DDI-CDI property is valued by one of those structured-string datatypes, CDIF uses a plain string (`cdif:definition`, `cdif:descriptiveText`), or for `cdif:displayLabel` an array of plain or language-tagged strings. A DDI-CDI `name` (ObjectName) is `schema:name`, one plain string.

### Names, labels and vocabulary values

Three value kinds, applied to every class (review of 2026-12-13, workbook rows C10 and C11):

- **`schema:name`** when one English-language name as a plain string is enough. This is the name on every class, DDI-derived ones included: `cdi:RepresentedVariable`, `cdi:UnitType`, `cdi:DescriptorVariable` (required), `cdi:MeasureComponent`, `cdi:DimensionGroup`, `cdif:EnumerationDomain` and `cdi:InstanceVariable`. **`cdif:name` no longer exists** (it was `string | array of string` on five of those classes until 2026-12-14). A record that still writes it validates, because the classes are open, and gets a SHACL Warning that `schema:name` is missing on a RepresentedVariable or UnitType; on a DescriptorVariable it fails the schema.
- **`cdif:displayLabel`** when a label may be localized or more than one is needed: always an array, each item a plain string or a language-tagged value (`{"@value": ..., "@language": ...}`, the `LanguageTaggedValue` in `skosProperties/skosConcept`). Declared on RepresentedVariable, UnitType, InstanceVariable, TextMapping and both value domains. SHACL accepts `xsd:string` or `rdf:langString`.
- **`cdifConceptOrTermOrString`** (`$ref` it, do not spell the union out by hand) when a value from a controlled vocabulary is expected: a string, an `@id` reference, a `schema:DefinedTerm` or an inline `skos:Concept`. A hand-written `string | reference | DefinedTerm` copy silently drops the concept branch; seven of them were replaced on 2026-12-14. The matching SHACL `sh:or` list needs `[sh:class skos:Concept]` beside `[sh:nodeKind sh:IRI]`, `[sh:datatype xsd:string]` and `[sh:class schema:DefinedTerm]`, or an inline concept with no `@id` passes the schema and is reported by SHACL.

Decisions of 2026-12-14 on the cases the three lines do not settle (the maintainer's, recorded against the same review):

- **A vocabulary-valued property that may repeat is an array and nothing else.** `schema:serviceType` (in `webAPI` and `cdifOpenApi`), `oa:motivatedBy`, `schema:statType`, `schema:measurementMethod`, `schema:programmingLanguage` and a ParameterValue's `schema:propertyID` are `array of cdifConceptOrTermOrString`; a single bare value no longer validates. The NIAID term properties (`nde:species`, `schema:healthCondition`, `schema:infectiousAgent`, `schema:keywords`, `schema:measurementTechnique`, `nde:cellType`, `cdifniaid:assayformat`) are the same, with NIAID's annotation check kept on any term that carries one. `dqv:isMeasurementOf` is not one of them: a quality measurement reports the result of one measure, so it takes a single value.
- **One value where only one makes sense.** `spdx:algorithm` (one algorithm per checksum), `dqv:value` and `cdif:describedUnitOfMeasure` (on an InstanceVariable and a RepresentedVariable alike) are a single `cdifConceptOrTermOrString`.
- **`schema:unitCode` is `string | schema:DefinedTerm`**, in `variableMeasured` and `additionalProperty`: no `@id` reference and no `skos:Concept`. Write a unit IRI as the string.
- **`schema:alternateName` is an array of plain strings on every class** (Person, Organization, Place, instrument, variables). A bare string is rejected, so a framed record needs the property restored to an array. An alternate identifier goes in `schema:sameAs`, which a Place now declares.
- **`schema:name` on a `schema:Place` is `cdifConceptOrTermOrString`**: a place is a thing in the world, so a gazetteer entry is a legitimate name.
- **`schema:encodingFormat` is an array of strings at every site**, including a `linkRole` target and an OpenAPI media type.
- **A `linkRole` target gives a `schema:url`, a `schema:name`, or both** (2026-12-14). A name alone is for a target with no web address, such as a cited work known only by its bibliographic description; a target with neither is rejected by the schema and by SHACL. An Action's target is unaffected: `schemaorgProperties/action` still requires its `schema:urlTemplate`.
- **`schema:license` and `schema:conditionsOfAccess` are arrays of `string | @id reference | labeledLink`** on a Dataset, a codelist and a concept scheme. A Dataset must carry at least one of the two (JSON Schema and a SHACL Violation). A codelist and a concept scheme need not since 2026-12-14: the properties they share with `cdifCore` (also `schema:identifier`, `schema:dateModified` and the `schema:subjectOf` catalog record) are optional in those two modules, `cdifCore` requires them of a document that composes it with one of them, and each module's `conformance.shacl` reports an absent one on a standalone codelist or concept scheme at `sh:Info`. A part of a manifest need not either.

Left as they are on purpose: closed `enum` lists (`cdif:role`, `schema:httpMethod`, ...), registry tokens written as bare strings (language tags, character sets), the identifier-scheme `schema:propertyID` (string or `@id` reference), the ODRL terms, and the Bioschemas sample transcription.
- **Target-suffixed names.** The DDI-CDI role names `has`, `uses`, `isDefinedBy`, `isDescribedBy` are polymorphic, so CDIF names the target (`cdif:hasStatistics`, `cdif:usesConcept`, `cdif:isDefinedByDescriptorVariable`, `cdif:isDescribedByStatisticsCollection`).
- **Statistics.** An InstanceVariable points at 0..1 `cdi:StatisticsCollection` with `cdif:isDescribedByStatisticsCollection`. The collection's `cdif:hasStatistics` holds `cdi:Statistics` and `cdi:CategoryStatistics` nodes (or `@id` references) side by side. A CategoryStatistics is a Statistics for one category: every Statistics property plus the required `cdif:for` (`cdifConceptOrTermOrString`). `cdif:hasCategoryStatistics` on a Statistics was removed on 2026-12-14 and is rejected outright (`not: {}` in the schema, a SHACL Violation), because the classes are open and an undeclared property would pass with its category statistics unchecked.
- **ControlledVocabularyEntry as skos:Concept.** Concept-typed slots such as `cdif:typeOfStatistic` and `cdif:semantic` accept an `@id` reference, a `schema:DefinedTerm` or an inline `skos:Concept`.

## Data Description vs Data Structure profiles

CDIF carries two parallel ways to describe a dataset's variables:

- **CDIFDataDescriptionProfile** — flat: each `schema:variableMeasured` item is a `cdi:InstanceVariable` with `cdif:role` (UnitIdentifier / Measure / Attribute / Dimension / Descriptor / ReferenceVariable) and, for Attribute, `cdif:qualifies` pointing at the qualified InstanceVariable. Value-domain links (`cdif:takesSentinelValuesFrom` → `cdif:SentinelValueDomain`, `cdif:takesSubstantiveValuesFrom` → `cdif:SubstantiveValueDomain`) live **at the profile level** (added via `cdifDataDescription/schema.yaml`'s `allOf` on `schema:variableMeasured.items`), not on the base `cdifInstanceVariable` BB — this is the mechanism by which Discovery's plain `PropertyValue` and the Data-Description-level extended InstanceVariable diverge from the same base. Per-variable statistics: `cdif:isDescribedByStatisticsCollection`. Dataset-level: `cdif:hasPrimaryKey`, `cdif:statistics`. No component classes, no DataStructure node required.
- **CDIFDataStructureProfile** — full DDI-CDI: `schema:variableMeasured` items still carry InstanceVariables (for physical-column identity), but `cdif:role` is forbidden at this level (redundant — the component subclass on `cdif:isStructuredBy` encodes role). The structural commitments live on `cdif:isStructuredBy → cdi:DataStructure / cdi:DimensionalDataStructure / cdi:LongDataStructure / cdi:WideDataStructure`, which carries `cdif:hasDataStructureComponent` items (IdentifierComponent, MeasureComponent, AttributeComponent, DimensionComponent, VariableValueComponent, VariableDescriptorComponent), `cdif:hasPrimaryKey`, foreign keys, and dimension groups. RepresentedVariables and value domains hang off `cdi:isDefinedBy` on each component. The profile's `cdif:isStructuredBy` slots (distribution-level and `potentialAction.result`) reference the concrete variant `$defs` — `cdifDataStructure/schema.yaml#/$defs/{Dimensional,Wide,Long}DataStructure` — plus the abstract `#/$defs/DataStructure` (kept because the bare-`cdi:PhysicalDataSet` rule requires the abstract); the `cdifDataStructure` BB itself is unchanged.

### Physical dataset layout: PhysicalDataSet subclasses & mappings (Data Description)

A `cdi:PhysicalDataSet` is implemented as a `schema:DataDownload` distribution, optionally dual-typed as a DDI-CDI subclass. `cdifDataDescription` adds, via `if @type contains … then`:

- **`cdi:TabularTextDataSet`** → mixes in `cdifTabularTextDataSet` (delimited/fixed-width layout: `cdif:delimiter`, `cdif:hasHeader`, `cdif:headerRowCount`, `cdif:quoteCharacter`, `cdif:lineTerminator`, `cdif:tableDirection` / `cdif:textDirection` / `cdif:trim` as `string`+`enum`, …). Per-field mappings are `cdifTextMapping`.
- **`cdi:StructuredDataSet`** → mixes in `cdifStructuredDataSet` (XML/JSON; `cdif:encoding`). Fields are located with `cdifLocatorMapping` (`cdif:locator` = XPath/JSONPath) rather than a column index — enforced by the `cdifd:structuredDataSetLocatorMappingShape` SHACL rule (Violation) in `cdifDataDescription/rules.shacl`, because the JSON Schema keeps `cdif:hasPhysicalMapping` permissive.
- Every `schema:DataDownload` may carry `cdif:characterSet`. Its checksum is `spdx:checksum` (from `dataDownload`); `cdif:fingerprint` and the `cdifDataFingerprint` block were retired to `archive/` on 2026-11-30 (review F2).

`cdif:hasPhysicalMapping` items are `allOf[cdifPhysicalMapping, if @type contains cdif:TextMapping then cdifTextMapping, if cdif:LocatorMapping then cdifLocatorMapping]`, in `cdifDataDescription` (both sites), `cdifTabularData` and `cdifDataCube`. Not `anyOf`: the base is open and accepts the whole mapping family, so a TextMapping matched it and its own properties (`cdif:length: "ten"`) were never checked (review K2, 2026-12-01). **Mapping class split:** `cdifPhysicalMapping` is the serialization-agnostic base (`cdif:index`, `cdif:format`, `cdif:physicalDataType`, `cdif:numberPattern`, `cdif:scale`, null sequence, …); `cdifTextMapping` extends it with text specifics (`cdif:length`, decimal/digit separators, `cdif:displayLabel`); `cdifLocatorMapping` adds `cdif:locator` for structured documents. `cdifTabularTextDataSet` / `cdifStructuredDataSet` are typeless attribute mixins flagged `isTypeLibrary: true` (no examples — the `@type` token lives on the distribution). `cdifDataCube` (also a `cdi:StructuredDataSet`) uses the same `cdif:locator`.

### RepresentedVariable / InstanceVariable disambiguation (Data Structure profile)

In the Data Structure profile, the InstanceVariable in `schema:variableMeasured` is conceptually a pointer (via `cdif:isDefinedByRepresentedVariable`) into a richer RepresentedVariable that lives inside `cdif:isStructuredBy.cdif:hasDataStructureComponent.cdif:isDefinedByRepresentedVariable`. The RepresentedVariable carries the conceptual/represented-level properties; the InstanceVariable carries the physical-column identity.

To prevent the same property being declared in both places at this profile level, the Data Structure profile applies a **conditional SHACL rule per property** in `CDIFDataStructureProfile/rules.shacl` (five shapes: `NoDuplicateHasIntendedDataTypeShape`, `NoDuplicateDescribedUnitOfMeasureShape`, `NoDuplicateSimpleUnitOfMeasureShape`, `NoDuplicateTakesSentinelValuesFromShape`, `NoDuplicateTakesSubstantiveValuesFromShape`):

> If the RepresentedVariable referenced by the InstanceVariable's `cdif:isDefinedByRepresentedVariable` already specifies property *P*, then *P* MUST NOT also be set on the InstanceVariable.

`cdif:qualifies` is not one of them. A sixth shape, `NoDuplicateQualifiesShape`, forbade it on the InstanceVariable when the wrapping AttributeComponent carried it, while `cdifInstanceVariable` requires it of every variable whose `cdif:role` is `Attribute`. Together they left such a variable no way to conform. The shape was deleted on 2026-12-02 (review SH-2.4-qualifies), and the requirement is now in the JSON Schema too. Within a structure the component's `cdif:qualifies` governs and the variable's should agree with it (review G5).

**The pointer is `cdif:isDefinedByRepresentedVariable`, and `cdif:uses` is gone.** From 2026-09-08 to 2026-09-25 `cdif:uses` was widened to carry this link as well as concepts; the RepresentedVariable branch was removed on 2026-09-25, leaving `cdif:uses` concept-valued, and on 2026-12-01 it was renamed `cdif:usesConcept` (review F4), the name a RepresentedVariable and a UnitType already used. It carries concepts only, and is narrower than `schema:propertyID`; no RDF subproperty axiom is declared. cdifnexmetadata still emits `cdif:uses`, because it targets CDIF 1.1.

Simplification: JSON Schema and SHACL can't easily express "the InstanceVariable's value domain is a subset of the RepresentedVariable's" — so any duplication is forbidden rather than verifying subsetness. The JSON schema does NOT blanket-disallow these properties on the InstanceVariable; only the SHACL rules fire (and only when there is actually a RepresentedVariable to consult).

`CDIFDataStructureProfile/rules.shacl` also carries two **cross-reference integrity** shapes for RepresentedVariables referenced by a component (`cdif:isDefinedByRepresentedVariable`), both `sh:Violation` and both selecting the objects of that property on a node that is not an InstanceVariable:

- `RepresentedVariableMustHaveStableIdShape` — the RV must be an IRI node (`sh:nodeKind sh:IRI`), i.e. have a stable `@id`, not an inline blank node.
- `RepresentedVariableMustBeInstantiatedShape` — the RV must be referenced by at least one `cdi:InstanceVariable` via `cdif:isDefinedByRepresentedVariable` (inverse-path qualified count), **unless the component points straight at an InstanceVariable**, which is already an instance: an `sh:or` covers that branch, because without it the rule would demand a variable that instantiates an instance and would fail every component taking the widened route.

Both shapes are named `RepresentedVariable*` and read like InstanceVariable rules, but they target the **component**'s property. When that property was renamed they had to be renamed with it: `sh:targetObjectsOf` on a property nobody uses matches nothing, and a rule matching nothing reports zero violations — indistinguishable from passing.

These are coverage/identity constraints JSON Schema cannot express (they correlate sets of `@id`s across `schema:variableMeasured` and `cdif:isStructuredBy`), so they only run under SHACL — in CI, or locally via `tools/validate_shacl.py`, not in the JSON-Schema-only `validate_examples.py`.

### Value domains & descriptor components (2026-05)
A `cdifValueDomain` node (`cdif:SubstantiveValueDomain` | `cdif:SentinelValueDomain`) carries `cdif:takesValuesFrom` (→ `cdifEnumerationDomain`), `cdif:displayLabel`, `cdif:recommendedDataType`, and **`cdif:isDescribedBy` → `ValueAndConceptDescription`** (ranges, patterns, classification level, expressions; the `ValueAndConceptDescription` `$def` lives in `cdifValueDomain`). CDIF does **not** model the DDI-CDI conceptual side: there is no `cdi:takesConceptsFrom`, no `Substantive/SentinelConceptualDomain`, no `cdi:ConceptSystem` (and DDI-CDI `ReferenceVariable` collapses to a plain `cdifRepresentedVariable`). `cdifDescriptorVariable` (long-format descriptor) is minimal: `@id` + `cdif:name` + `cdif:hasValuesFrom` → `DescriptorValueDomain`. **`cdif:refersTo` on a `VariableDescriptorComponent` must point at a `cdi:VariableValueComponent`** — enforced by `cdifDataStructureComponent/rules.shacl` (`cdifVariableDescriptorComponentShape`, `sh:class cdi:VariableValueComponent`), since JSON Schema types it only as an `@id` reference.

### Conditional distribution typing rules (Data Structure profile)

Profile-level `if/then` constraints on `schema:distribution.items` (inline in the profile's `schema.yaml`, not via BB composition, because the resolver's `deep_merge` would drop them otherwise):

| `@type` includes... | `cdif:hasPhysicalMapping` | `cdif:isStructuredBy` |
|---|---|---|
| `cdi:TabularTextDataSet` or `cdi:StructuredDataSet` | **required** | a Dimensional, Long or Wide structure |
| `cdi:PhysicalDataSet` (no subclass) | not required at this level | if present, a Dimensional, Long or Wide structure, or an `@id` reference |
| `schema:WebAPI` | not required on the distribution itself | **not required on the distribution**; required on each `schema:potentialAction.schema:result` (see below) |

`cdi:DataStructure` is abstract: no record types a structure with it, alone or beside a layout type. The bare-`cdi:PhysicalDataSet` case is the "structure reuse" pattern: a dataset that points at a data structure without committing to a specific physical file layout.

### WebAPI `schema:potentialAction.schema:result` physical realization

A `schema:WebAPI` distribution describes the *service*; the bytes it serves are
described by the action **result**, so physical-realization metadata lives on
`schema:distribution.items.schema:potentialAction.items.schema:result`, not on the
WebAPI distribution itself.

- **`potentialAction` is WebAPI-only.** It comes from the `webAPI` BB (on the
  `WebAPI` branch of cdifCore's `distribution.items.anyOf`). Do **not** add
  `potentialAction` at `distribution.items` level — that wrongly applies it to
  `DataDownload` too and duplicates the result.
- **The result base type is its own BB:** `schemaorgProperties/actionResult`
  (`@type` contains `schema:DataDownload`, `schema:name`, `schema:description`,
  `schema:encodingFormat`, `dcterms:conformsTo`). The `action` BB's `schema:result`
  `$ref`s it. Unlike a file `DataDownload`, the result has **no** `schema:contentUrl`
  / `schema:contentSize` — the response is generated per request, so its size
  depends on the request. (`cdif:fileSize` / `cdif:fileSizeUofM` were **removed**;
  file size on a file distribution is `schema:contentSize`.)
- **Data Description** adds the per-profile physical props to the result via an
  `if @type contains schema:WebAPI` branch in `cdifDataDescription`'s
  `schema:distribution.items.allOf` (a sibling `if @type contains
  schema:DataDownload` branch adds the same props at the DataDownload top level):
  `cdif:characterSet`, `cdif:hasPhysicalMapping` (whose `cdif:formatsInstanceVariable`
  references the **parent dataset's** `schema:variableMeasured` `@id`s — the API
  response is another physical realization of the same conceptual variables; do not
  redeclare InstanceVariables on the result). These props are scoped to the Data
  Description profile — they do **not** appear in Core or Discovery. (This BB-level
  `items.allOf` `if/then` survives composition — verified in the BB's resolvedSchema
  — because the profile composes it as a separate `allOf` member; contrast the Data
  Structure profile, which inlines its distribution `if/then` in the profile schema.)
- **Data Structure** result: `cdif:isStructuredBy`. MAY differ from sibling
  DataDownload distributions' `cdif:isStructuredBy` (e.g., the API may serve a
  long-format variant of a wide-format file download).

The same SHACL rules that target `cdi:TabularTextDataSet` / `cdi:StructuredDataSet` / `cdif:hasPhysicalMapping` apply unchanged because their targets are class-based or path-agnostic.

## JSON-LD URI serialization policy (`schema:propertyID`, `schema:additionalType`)

**Policy**: URI values on `schema:propertyID` and `schema:additionalType` must be JSON-LD IRI references (`{"@id": "…"}`), not string literals. Bare-string CURIEs are still permitted by the shared `propertyID_item` shape and the widened `items` shape on `additionalType` (so free-label values like `"MaterialSample"` remain valid), but XAS profile `contains` checks reject them for URI-shaped values, and a SHACL rule catches any string literal that matches `prefix:localname`.

**JSON Schema layer** — the XAS profile `contains` checks require the `{"@id":}` object form for URI-shape values:

```yaml
schema:propertyID:
  type: array
  contains:
    type: object
    required:
    - '@id'
    properties:
      '@id':
        const: xas:dspacing
```

For `schema:additionalType`, the shape is widened at `items` to accept either a bare string or an `{"@id": "…"}` object. Required-value `contains` checks in the XAS profile schemas (source, monochromator, beamline, monochromator-crystal, monitor, analysisevent, facility) all require the object form. The base `schemaorgProperties/instrument/schema.yaml` was widened so peer-instrument `additionalType` can carry `{"@id":}` items. Widened files: `schemaorg/instrument`, `xasProperties/xasFacility`, `xasInstrument`, `xasGeneratedBy`, `xasSample`.

**SHACL layer** — two shapes in `schemaorgProperties/identifier/rules.shacl`. They apply to every profile, because every profile's bundle reaches that file (moved there 2026-12-07 from `additionalProperty`, which Core, Discovery, Data Description and Data Structure do not reach):

- `cdifd:PropertyIDUriShouldBeIRIShape` — targets `schema:propertyID` object values; fails when the value is a string literal matching `^[A-Za-z][A-Za-z0-9+.\-]*:[^\s"]+$`.
- `cdifd:AdditionalTypeUriShouldBeIRIShape` — same pattern for `schema:additionalType`.

Both are `sh:Violation`. Free-label strings (no colon or don't match the URI shape) pass. `nodeKind sh:IRI` and `schema:DefinedTerm`-typed objects also pass. Any other blank node fails, so an inline `skos:Concept` used as `schema:additionalType` needs an `@id`; the JSON Schema requires it too (`cdifConceptOrTermOrString#/$defs/additionalTypeValue`, which every `additionalType` definition uses). Elsewhere an inline concept still needs no `@id`. A catalog record's `schema:additionalType` is stricter: every item is an `{"@id": …}` reference, so a label string or inline term is rejected there (R-CORE-11).

**Cross-BB closure (2026-07-23).** The policy is now applied to the major cross-BB URI values: `dcat:CatalogRecord` (cdifCatalogRecord, cdifCore, cdifCodelist, cdifConceptScheme `contains: const:` narrowed; SHACL `sh:hasValue` switched to `dcat:CatalogRecord` CURIE-IRI form), `wd:Q3099911` (xasInstrument narrowed), and the iSamples/Wikidata full URIs used on `xasSample.schema:additionalType`. Examples throughout the mBB tree carry these URI values as `{"@id":"…"}` object refs. Widened `additionalType.items` shapes in `schemaorgProperties/instrument`, `cdifCatalogRecord`, `cdifCodelist`, `cdifConceptScheme`, `bioschemasProperties/cdifBioschemasProperties`, and every XAS schema, so peer instrument / sample / catalog-record additionalType can carry the object form. Free-label strings (e.g., `"MaterialSample"`) remain valid. The SHACL rules `cdifd:PropertyIDUriShouldBeIRIShape` and `cdifd:AdditionalTypeUriShouldBeIRIShape` were also extended to accept `sh:class schema:DefinedTerm` on additionalType, so inline DefinedTerm objects pass. Residual violations from the new policy are limited to a handful of `schema:propertyID` URI strings inside `schema:identifier` PropertyValue blocks (`https://doi.org`, `https://example.org/vocab/sample-prep`) — those are example-level cleanups. All other SHACL violations that surface in an XAS example are from pre-existing shapes: catalog-record completeness rules (`xas:ja51-pz63` catalog record needs a `schema:name`, `schema:identifier`, `schema:license`, and either `schema:url` or `schema:distribution`), FAIR-license reminders, and similar dataset-metadata sanity checks — those are not caused by the URI-serialization policy and predate it.

**When adding a new required `contains` check for a URI additionalType or propertyID value:** use the `{"@id":}` object shape from the start. When writing a new XAS example: use `{"@id": "xas:foo"}` for all URI values on `schema:propertyID` and `schema:additionalType`. When updating an existing example that pre-dates the policy, convert bare-string CURIEs to `{"@id":}` objects at the same time.

**Framed-example workflow reference.** The `_sources/profiles/cdifCompositeProfile/xasDocument/example_dds_framed.json` file exercises the full XAS-CDIF metadata pattern end-to-end (Dataverse export → CDIF-compliant JSON-LD). It validates against the `xasDocument` composite profile (conformance URI `https://w3id.org/cdif/xasDocument/1.2`). When walking a mapping template through the JSON-LD serialization policy, use this file as the reference — it demonstrates the peer `prov:used` instrument model, the required `xas:analysisevent` typing, the `{"@id":}` form for URI CURIEs, and the `schema:about "element.edge"` / `schema:about "element.symbol"` tagging.

## URI-valued strings: `format: uri` is an annotation, the `pattern` is the check

A string that must be a URI carries both keywords, and the `pattern` is the one that is enforced:

```yaml
'schema:url':
  type: string
  format: uri
  pattern: '^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$'
```

JSON Schema 2020-12 treats `format` as an annotation. `tools/validate_examples.py`, the OGC postprocessor and `FrameAndValidate.py` do not assert it, so until 2026-12-16 `"not a uri at all"` passed at all 26 `format: uri` sites. (`validation/validate-cdif.js` is the exception: it loads `ajv-formats`, which does assert it.) `format: uri` stays beside the pattern because `generate_property_tree2.py` reads it to print `string(uri)`.

- **The pattern is a scheme, a colon, and no whitespace.** It is the regex the SHACL layer already used for "a URI" (`identifier`, `dataDownload` and `labeledLink` `rules.shacl`, review SH-2.1-idUrl), so the two layers state one rule. It accepts any scheme (`https:`, `ftp:`, `doi:`, `urn:`), and so also a compact IRI such as `cdif:testing/valid.xdi`. It rejects an empty string, a value with no scheme (`www.example.org/x`, a bare file name, a relative reference such as `#/components/schemas/X`), a blank-node label (`_:b0`) and any value containing whitespace.
- **What it does not check:** characters or structure after the scheme (`https://doi.org/10.1/x']` passes, and so does `C:\data\x.csv`, which reads as scheme `C`). Python's `$` also accepts one trailing newline that JavaScript rejects. The http(s) preference stays where it was, as SHACL advice.
- **Use the identical pattern at every site.** There is no shared definition to `$ref`, so it is repeated inline. These two counts must be equal (26 on 2026-12-16):

  ```bash
  grep -rn "format: uri" _sources --include=schema.yaml | wc -l
  grep -rn -A1 "format: uri" _sources --include=schema.yaml | grep -c "pattern: '^\[a-zA-Z\]"
  ```
- **An unknown URL is not `""`.** Leave the property out, or where it is required write the OGC nil URI `http://www.opengis.net/def/nil/OGC/0/missing`, as `cdifCodelist`'s default does.
- The eight `format: iri` sites (the ODRL `@id`s) have no pattern and are still annotations only.

## Building Block Conformance URIs

Building blocks that represent CDIF specification components declare required `dcterms:conformsTo` URIs in the metadata catalog record (`schema:subjectOf`). Each building block's `schema.yaml` adds a `contains` constraint on `schema:subjectOf` → `dcterms:conformsTo` requiring its specific URI. Corresponding SHACL shapes state the same constraint with `sh:hasValue`, at **`sh:Violation`** (toolkit decision C13, 2026-12-07; they were advisory Warnings from 2026-09-03), so the two layers agree.

Whether a declaration is *correct* is checked where the evidence is, by `detect_conformance` — see **Declared vs detected conformance** below. `cdifd:metadataConformsToPresent` separately requires that a `conformsTo` is present and is an IRI.

| Building Block | Conformance URI | SHACL Shape |
|---|---|---|
| `cdifCore` | `https://w3id.org/cdif/core/2.0` | `sh:hasValue` on existing `metadataProfileProperty` |
| `cdifDiscovery` | `https://w3id.org/cdif/discovery/2.0` | `CDIFDiscoveryConformsToShape` |
| `cdifDataDescription` | `https://w3id.org/cdif/data_description/2.0` (**conditional** — non-empty `schema:variableMeasured`; see below) | `CDIFDataDescriptionConformsToShape` |
| `cdifDataStructure` | `https://w3id.org/cdif/data_structure/2.0` (**conditional** — a distribution with `cdif:isStructuredBy`; see below) | `CDIFDataStructureConformsToShape` |
| `cdifManifest` | `https://w3id.org/cdif/manifest/2.0` (**conditional** — `schema:hasPart` on the dataset or a distribution; see below) | `CDIFManifestConformsToShape` |
| `cdifProvenance` | `https://w3id.org/cdif/provenance/1.0` (**conditional** — a `cdifProvActivity`-form activity; see below) | `CDIFProvenanceConformsToShape` |
| `cdifAccess` | `https://w3id.org/cdif/access/1.0` (draft) | `CDIFAccessConformsToShape` (in `conformance.shacl`) |
| `cdifCodelist` | `https://w3id.org/cdif/codelist/2.0` | `CDIFCodelistConformsToShape` (in `conformance.shacl`) |
| `cdifConceptScheme` | `https://w3id.org/cdif/conceptscheme/2.0` | `CDIFConceptSchemeConformsToShape` (in `conformance.shacl`) |
| `xasCore` | `https://w3id.org/cdif/xasCore/1.2` (**conditional** — an XAS analysis event or the PaNET XAS technique; see below) | `XasCoreConformsToShape` (XAS mandatory tier) |
| `xasOptional` | *(none — no conformance claim; see below)* | *(none)* |
| `niaidDataset` (`cdifNIAID`) | `https://w3id.org/cdif/niaid/1.0` (draft, not minted) | `CDIFNIAIDConformsToShape` |

**Every `ConformsToShape` above uses one target** (2026-12-02, review SH-3.2-template): a
catalog record — typed `schema:Dataset`, `schema:additionalType` `dcat:CatalogRecord` as an IRI —
of a resource of the profile's type, reached through `schema:about` **or** `schema:subjectOf`.
The resource type is `schema:Dataset`, or `skos:ConceptScheme` for the codelist and concept-scheme
shapes; it is what keeps an embedded codelist's own catalog record from being told to declare a
dataset profile. Copy the query from `cdifDiscovery/rules.shacl` for a new profile. Until that
date there were four variants: some required the `subjectOf` link, so a record linked only by
`about` was never advised; two selected any `subjectOf` object with no marker check; and
`xasCore`'s had no `sh:severity`, so it reported as a Violation.

**Five of those targets then add a "uses the profile" condition** (data description earlier; data
structure, manifest, provenance and `xasCore` on 2026-12-14). The shared target selects every
dataset's catalog record, so without a condition a dataset that does not use a profile is told to
declare it -- and a declaration without the content is an over-claim to `detect_conformance`, so
such a record cannot satisfy both. `geochemBuildingBlocks` had declared `data_structure/2.0` on 74
records with no structure to get past the rule. The conditions, each on the dataset the catalog
record describes:

| Shape | Selects a dataset that has |
|---|---|
| `CDIFDataDescriptionConformsToShape` | `schema:variableMeasured` |
| `CDIFDataStructureConformsToShape` | a distribution carrying `cdif:isStructuredBy`: on itself, on a `schema:hasPart` part, or on the `schema:result` of a `schema:potentialAction` |
| `CDIFManifestConformsToShape` | `schema:hasPart`, on the dataset or on a distribution |
| `CDIFProvenanceConformsToShape` | a `prov:wasGeneratedBy` activity typed `prov:Activity` and `schema:Action` with `schema:instrument`, `schema:object` or `schema:actionProcess` |
| `XasCoreConformsToShape` | a `prov:wasGeneratedBy` activity classified `xas:analysisevent`, or a `schema:measurementTechnique` naming PaNET01196 |

The manifest and provenance conditions are the presence tests `detect_conformance` uses. **Only
SHACL changed.** The JSON Schemas of `cdifManifest`, `cdifProvenance` and `cdifDataStructure` still
pin their URI on any record validated against a composite that includes them, so a `cdifComplete`
record must still declare all of them. A condition reads a property name, so renaming one of those
properties silences its rule: `DiscoveryDataDescriptionStructure/tests/conformsTo-fail.json` is the
guard for the data structure one, and the other three have none.

**URI convention:** Conformance URIs must NOT have a trailing `/` character.

### Declared vs detected conformance

`CDIF/validation` compares what a record **claims** against what its content actually
supports (`detect_conformance`: presence ASK + per-class content SHACL), in
`ConformanceValidate.run_conformance` and in `FrameAndValidate.py -v`.

- **Over-claiming** — declaring a profile the content does not support — is **fatal**.
  The declared URI is what selects the schema and shapes to validate against, so
  "profile X: PASSED" for an over-claimed X describes a profile the record was never
  going to satisfy.
- **Under-declaring** is advisory.
- **Which profiles get compared depends on the rule source, and the two sources differ.**
  The in-code `CONFORMANCE_CLASSES` registry holds **seven** classes — core, discovery,
  data_description, data_structure, provenance, manifest, plus `niaid/1.0` — and that is
  the default. A record declaring something no rule can produce, `complexCitation/0.1`
  say, is reported as *not checked* rather than as an over-claim. With `--from-source`
  (`CDIF_CONFORMANCE_FROM_SOURCE=1`) the rules come instead from this repo's **11**
  `conformance.json` sidecars, which add `access/2.0`, `codelist/2.0`,
  `conceptscheme/2.0` and `xasCore/1.2` — so a codelist record *is* compared in that
  mode and was not before. The sidecars are the superset: those four have no in-code
  equivalent, and they are the whole difference between the two sources (measured
  2026-11-24). `load_bb_conformance` globs the sidecars from a working tree, so an
  uncommitted sidecar changes what one checkout detects and nothing else — which is why
  they are tracked.
- **Core's presence ASK is its whole required set**, not a marker: every property
  `cdifCore/schema.yaml` requires that RDF can show (the dataset's IRI, `name`, `identifier`,
  `dateModified`, `license`/`conditionsOfAccess`, `url`/`distribution`, the bundle landing-page
  rule, and the `subjectOf` catalog record's `@id`, `@type`, `additionalType` and `about`). Two
  exceptions: `@context` is JSON syntax, and the record's `dcterms:conformsTo` is the claim
  detection is compared with, so requiring it would make detection circular. Until 2026-11-28 the
  ASK was name + identifier only, so a record lacking access, license or dateModified was detected,
  and its Core claim reported CONSISTENT, while it failed the Core JSON Schema.
- Both halves are read from the **source** document, never the framed one. Framing
  drops evidence below `schema:distribution`, so detecting from a framed result
  under-reports and manufactures over-claims for correct records.

Converters follow the same rule: emit a `conformsTo` only when detection supports it,
rather than falling back to a claim the content does not earn.

**An over-claim does not mean the declaration is wrong.** A class is declared iff
presence AND its content SHACL raises no Violation, so a *content* defect presents as
`DECLARED BUT NOT DETECTED: <profile>` — the same message a genuinely false claim
produces. Measured 2026-10-01 on `profile-provenance`: 12 of 17 examples reported an
over-claimed `provenance/1.1` while declaring it correctly; presence was true in every
one and a single `cdifProvActivity` `prov:used` Violation was suppressing the class.
Before editing a `conformsTo`, run the detection with `verbose=True` and read which
half failed — `presence False` is a declaration problem, `presence True` followed by
`-> N SHACL violation(s)` is a content problem, and fixing the declaration would then
delete a true claim to silence a real defect.

### Where `schema:subjectOf` may be attached

`cdifd:CDIFSubjectOfPlacementShape` (in `cdifCore/rules.shacl`) targets any node
carrying `schema:subjectOf` and requires that it be a documented resource: its
`rdf:type` includes one of twelve schema.org classes or `skos:ConceptScheme`, and it is
**not** itself a `dcat:CatalogRecord` — the catalog record is what `subjectOf` points
*at*, not a resource that has one. Without this, a bare `cdi:WideDataStructure`
fragment could carry a catalog record and assert that a structure fragment is a
documented resource.

The twelve were the `cdifCore` `@type` enum until PR #124 replaced it with a `contains`
on `schema:Dataset`. The list was kept on purpose (2026-12-02, review SH-2.1-placement):
other blocks carry `subjectOf` too, e.g. `instrument` on a `schema:Product`, so narrowing
it to `schema:Dataset` would flag their examples. What #124's `contains` claims is
`cdifd:CDIFRecordSubjectTypeShape`: a node whose `subjectOf` is a catalog record must be
a `schema:Dataset`.

`skos:ConceptScheme` was added to the list on 2026-12-03 (review SH-2.1-placement,
Recommendation 3), and `CDIFRecordSubjectTypeShape` leaves concept schemes out of its
target. A codelist may carry its own catalog record, standalone or embedded through
`cdifEnumerationDomain`. The schema accepts that, but in any bundle that includes
`cdifCore` both shapes raised a Violation on it.

**`cdifDataDescription` pins conditionally (2026-09-02).** Its `contains` on
`schema:subjectOf` → `dcterms:conformsTo` fires only when the record has a **non-empty**
`schema:variableMeasured`. The property itself stays required, but it may be `[]`: a record can
compose the data-description profile and describe no variables, and demanding the
`data_description/1.1` declaration from it asserts a description it does not carry. `geochemProduct`
already used this shape for `manifest/1.1`, whose pin fires only when a distribution contains a
`schema:Collection`.

This came out of the ADA corpus, where `detect_conformance.py` (CDIF/validation) withheld
`data_description/1.1` from exactly the 45 of 81 records whose `schema:variableMeasured` is empty,
while `geochemProduct` — which reaches this constraint by `$ref` — required it of all 81. Since
`allOf` is conjunctive, a downstream profile can only add constraints, so the fix had to be in the
module. Every other module still pins unconditionally: composing the module *is* the declaration.

**`xasOptional` pins nothing (removed 2026-09-08).** It is the only module that makes no
conformance claim, and the claim it used to make was broken in both of its forms at once.

The JSON Schema pin was a top-level `if`/`then` — *if* the record has `schema:variableMeasured`,
*then* `xasOptional/1.2` is required — intended to leave a record with no optional content
unaffected. But `cdifDataDescription` requires `schema:variableMeasured` **unconditionally**, so the
guard was always true: the "recommended" tier was mandatory for every `xasDocument`.

Its SHACL twin, `XasOptionalConformsToShape`, was broken the other way. Its SPARQL target selected
on `schema:additionalType` being the **string literal** `"dcat:CatalogRecord"`; once records carried
`{"@id": "dcat:CatalogRecord"}` — which expands to an IRI — the target matched nothing and the
advisory fired on no document at all. Nothing announced that it had stopped running.

Neither was worth repairing. `xasOptional` declares no `required` at all, so conformance to it is
satisfied vacuously by any document, and `detect_conformance` has no rule that can check the claim
— a profile with nothing to conform to cannot meaningfully be conformed to. The module remains
(it documents and permits the optional XAS fields, and `xasGeneratedBy` / `xasSample` reference it);
only the claim is gone, from the schema pin, from **both** copies of the shape — `xasDocument/rules.shacl`
carries its own duplicate, so removing it from the module alone would have left the advisory alive in
the composite — and from the examples that declared it.

**Profile rollup:** When building blocks are composed into profiles via `allOf`, the `contains` constraints combine — the conformsTo array must include URIs for all constituent building blocks. For example:

| Profile | Required conformsTo URIs |
|---|---|
| CDIFDiscoveryProfile | `core/1.1` + `discovery/1.1` |
| CDIFDataDescriptionProfile | `core/1.1` + `discovery/1.1` + `data_description/1.1` |
| CDIFDataStructureProfile | `core/1.1` + `data_description/1.1` + `data_structure/1.1` |
| CDIFcompleteProfile | `core/1.1` + `discovery/1.1` + `data_description/1.1` + `data_structure/1.1` + `manifest/1.1` + `provenance/1.1` |
| CDIFCodelistProfile | *(no conformsTo constraints — uses SKOS ConceptScheme, not dataset metadata)* |
| CDIFxasProfile (xasDocument) | `core/1.1` + `discovery/1.1` + `data_description/1.1` + `data_structure/1.1` + `xasCore/1.2` + `xasOptional/1.2` (conformance URI `xasDocument/1.2`) |

These conformance URIs are distinct from the OGC building block identifiers (`https://w3id.org/cdif/bbr/metadata/...`). Both may appear in a record's conformsTo array.

**JSON Schema pattern** (in each building block's `schema.yaml`):
```yaml
'schema:subjectOf':
  properties:
    'dcterms:conformsTo':
      type: array
      items:
        type: object
        properties:
          '@id':
            type: string
            description: uri for specifications that this metadata record conforms to
      minItems: 1
      contains:
        type: object
        properties:
          '@id':
            const: 'https://w3id.org/cdif/{component}/{version}'
```

For `cdifCore` (which already defines `schema:subjectOf` with a `$ref` to CdifCatalogRecord), the constraint is wrapped in `allOf` to preserve the base schema.

## Building Block Structure

Each building block directory contains:

| File | Required | Purpose |
|---|---|---|
| `bblock.json` | Yes | Metadata: name, status, tags, version, links, sources |
| `schema.yaml` | Yes | JSON Schema with `$ref` cross-references to other BBs |
| `context.jsonld` | Yes | JSON-LD namespace prefix mappings |
| `description.md` | Yes | Human-readable description |
| `examples.yaml` | No | Example snippets with `ref:` pointing to example JSON files |
| `tests/<property>-fail.json` | No | Negative cases: records that must NOT validate. Not referenced from `examples.yaml` (see below) |

**Auto-generated files** (do not edit manually — regenerate with the tools below):

| File | Generated By | Purpose |
|---|---|---|
| `*Schema.json` | `regenerate_schema_json.py` | JSON copy of `schema.yaml` with `$ref` paths rewritten to `.json` extensions |
| `resolvedSchema.json` | `resolve_schema.py --all` | Standalone JSON Schema in structured form (`$defs` + internal `$ref`); single resolved-form artifact |

For profiles, generated files use the full profile directory name (e.g., `CoreDiscoverySchema.json`).

**Regenerate in the same commit as the source edit.** CI enforces this:
`.github/workflows/check-schema-drift.yml` reruns both tools on every push
to `main` and every PR touching a `schema.yaml` or either tool, then fails
if the result differs from what is committed. It reports the drifted files
and the full diff; it does not commit a fix, because these artifacts are
inputs to the downstream release repos and a bot-authored regeneration
would be a schema change nobody reviewed.

The check exists because `a98330da3` edited `cdifProvActivity/schema.yaml`
so `schema:instrument` was always an array, without regenerating. For a
day the source and seven `resolvedSchema.json` files disagreed, and
anything validating against the resolved form enforced the old rule. It
was found by accident during unrelated work.

### `bblock.json` Required Fields

Every `bblock.json` must include all of these fields:

```json
{
  "$schema": "https://raw.githubusercontent.com/opengeospatial/bblocks-postprocess/refs/heads/master/ogc/bblocks/metadata-schema.yaml",
  "name": "Human-readable name",
  "abstract": "One-line description",
  "status": "under-development",
  "dateTimeAddition": "2026-01-01T00:00:00Z",
  "itemClass": "schema",
  "register": "ogc-building-block",
  "version": "0.1",
  "dateOfLastChange": "2026-01-01",
  "link": "https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks",
  "maturity": "development",
  "scope": "unstable",
  "tags": ["tag1", "tag2"],
  "sources": []
}
```

Missing `dateOfLastChange` or `link` will cause the validation workflow to fail.

### `schema.yaml` Cross-Reference Rules

Schemas reference other building blocks using relative `$ref` paths:

```yaml
$defs:
  Person:
    $ref: ../../schemaorgProperties/person/schema.yaml
  Identifier:
    $ref: ../../schemaorgProperties/identifier/schema.yaml
```

**Critical rules:**

1. **`@type` must always be an array of strings.** All building blocks use the array-only pattern with `contains: const:` to require specific types. Examples must also use array `@type` values (e.g. `["schema:Person"]`, not `"schema:Person"`).

   ```yaml
   # CORRECT
   '@type':
     type: array
     items:
       type: string
     contains:
       const: schema:Person
     minItems: 1

   # WRONG — do not use anyOf with string alternative
   '@type':
     anyOf:
     - type: string
       const: schema:Person
     - type: array
       ...
   ```

   **A class definition that declares `@type` also requires it.** `contains` is checked only when `@type` is present, so a class whose `required` omits `@type` accepts an untyped node and never applies its type constraint. `required: ['@type']` sits beside the `properties` that declare it, or in an `allOf` member of the same node. This covers inline classes inside a property (an action's `schema:target`, a catalog record's `schema:includedInDataCatalog`) and each `cdif:hasPhysicalMapping` item, which is typed `cdif:PhysicalMapping`, `cdif:TextMapping` or `cdif:LocatorMapping`. Not covered: a sealed `{@id}` reference; a typeless attribute mixin (`cdifTabularTextDataSet`, `cdifStructuredDataSet`, `bioschemasSample`), whose type token is on the composing node; a JSON-LD value object (`geosparql:asWKT`), whose `@type` names a datatype; and ODRL rules and constraints (`odrlRule`, `odrlConstraint`), which ODRL leaves untyped and SHACL selects by the property that holds them.

2. **Always reference `schema.yaml`, never standalone `.json` files.** The postprocess tool resolves `$ref` to GitHub Pages URLs. References to `.json` files cause 404 errors because only `schema.yaml` files are published to GitHub Pages.

   ```yaml
   # CORRECT
   $ref: ../../cdifProperties/cdifCatalogRecord/schema.yaml

   # WRONG — will cause 404 in validation
   $ref: ../../cdifProperties/cdifCatalogRecord/cdifCatalogRecordSchema.json
   ```

3. **Use correct relative paths.** Paths are relative to the current `schema.yaml` file. Building blocks in `xasProperties/` that reference `schemaorgProperties/` need `../../schemaorgProperties/...`, not `../...`.

4. **Reference `$defs` within another schema.yaml** using fragment syntax:
   ```yaml
   $ref: ../../schemaorgProperties/additionalProperty/schema.yaml#/$defs/propertyID_item
   ```

### `examples.yaml` Rules

1. **Provide minimal + complete examples.** Each building block and profile should have at least a minimal example (required properties only) and a complete example (exercising every property in the schema). Name them `example<Name>Minimal.json` and `example<Name>Complete.json`.

2. **`ref:` must match the actual filename** in the building block directory. Copy-paste errors referencing files from other BBs (e.g., `exampleWebAPI.json` in a non-webAPI BB) will cause validation failures.

3. **Schema prefix must use `http`, not `https`**, with a trailing slash:
   ```yaml
   # CORRECT
   prefixes:
     schema: http://schema.org/

   # WRONG
   prefixes:
     schema: https://schema.org
   ```

4. **Every `@id` must be a usable IRI reference — no spaces, no pipes.** A JSON-LD
   parser cannot resolve `"#input-Sn Foil"`, so it drops the node *and the incoming
   triple with it*, and **no layer here reports that**: the JSON Schema gate sees the
   key present and passes, the loss happening afterwards during RDF expansion. On
   `Paper_1_Pt3Sn.actions.cdifprov.json` 28 `prov:used` keys became 6 subjects in the
   graph, so 22 activities that named their inputs looked like activities naming none,
   and the SHACL `minCount` fired on all of them. Percent-encode (`%20`, `%7C`), and
   apply it to definitions and references alike — encoding one side breaks the join
   instead. The check that catches it is a graph-level one: parse the example and
   compare the triple count for a property against the number of keys in the JSON.

### Negative tests (`tests/*-fail.json`)

A negative case is a record that must **not** validate: a valid example of the block with one
deliberate defect. 162 cases across 81 of 86 blocks as of 2026-11-30.

**They are not referenced from `examples.yaml`, by design.** The OGC postprocessor discovers any
file in a block's `tests/` directory and treats one whose name ends `-fail` as required to fail
(`"type": "TEST_RESOURCE", "requireFail": true` in `build/tests/report.json`). Listing one under
`examples.yaml` would publish it as an example and make CI require it to *pass*. This is the OGC
convention unchanged; it is not one of the deltas in the table below.

**The postprocessor's check is weak on its own.** A case passes if *any* error is raised, from
JSON Schema or SHACL. On the 2026-11-30 run all 162 passed; 99 failed JSON Schema only, 63 failed
JSON Schema and SHACL. So a case that fails on a missing `@type` instead of the property it was
written for still reads green there. That is what the two local tools are for:

- `tools/test_fail_cases.py --strict` — the case must fail **JSON Schema on the property its
  filename names**. A hard gate in `check-examples.yml` since 2026-11-29 (#138), which also fails
  on a case the tool cannot load (`SKIP`). Section below.
- `tools/cross_check_fail_cases.py` — does **SHACL** flag the same defect? Report-only; see its
  section.

Authoring rules:

1. **One defect per case, in an otherwise valid record.** Start from a validating example of the
   same block. A second defect gives the case two reasons to fail, and the matcher cannot tell
   which one you meant.
2. **Name it `<property>-fail.json`**, after the property's local name: `name-fail.json` for
   `schema:name`, `has_Statistics-fail.json`. Where the local name alone is ambiguous or too short
   to match safely, keep the prefix with a hyphen: `cdi-for-fail.json` for `cdi:for`,
   `rdf-value-fail.json` for `rdf:value`. The two tools read the name differently, and both
   forms satisfy both. `test_fail_cases.py` lowercases the stem, keeps only letters and digits
   (`cdifor`), and looks for that in an error's path (strong evidence) or message (weak).
   `cross_check_fail_cases.py` takes the last `-`-separated segment (`for`) and matches it
   exactly to an IRI's local name.
3. **Break the property itself**: a wrong type, a value outside an `enum`, a required property
   removed, an empty array where `minItems: 1`. Not its `@type`: an error on `@type` is discounted,
   because every `anyOf` branch selection raises one.
4. **No copies across blocks.** `--strict` also reports byte-identical cases; until 2026-09 one
   `affiliation-fail.json` sat verbatim in eight blocks, including `spatialExtent`.
5. **A block that cannot have one is fine.** The five without `tests/` are `cdifConceptOrTerm`,
   `cdifConceptOrTermOrString`, `cdifStructuredDataSet` and `provProperties/derivedFrom` (pure
   unions: a mutation fails every branch and names no property) and `odrlTerms` (a `$defs`-only
   type library whose root accepts any document; its terms are exercised through `odrlAction`).
   `--coverage` lists them.

## Validation Workflow

A GitHub Actions workflow (`Validate and process Building Blocks`) runs on every push. It uses the `ogc/bblocks/postprocess` Docker container to:

1. Validate all `bblock.json` files have required fields
2. Resolve all `$ref` paths in `schema.yaml` files
3. Fetch resolved references from GitHub Pages URLs
4. Validate examples against their schemas
5. Generate annotated schemas and documentation

If the workflow fails, check the error log for:
- Missing `bblock.json` fields (especially `dateOfLastChange`, `link`)
- 404 errors fetching resolved `$ref` URLs (usually means a `.json` reference instead of `schema.yaml`)
- `FileNotFoundError` for example files (wrong `ref:` in `examples.yaml`)
- Date format errors (must be `YYYY-MM-DD`, not e.g. `2025-11=04`)

### Upstream tooling (OGC bblocks) and local reproduction

CI is a thin wrapper: `.github/workflows/process-bblocks.yml` calls the OGC reusable workflow `opengeospatial/bblocks-postprocess/.github/workflows/validate-and-process.yml@master` on push to `main`. It runs JSON Schema validation, JSON-LD uplift, and SHACL, then **auto-commits** `build/` + `register.json` (commits "Building blocks postprocessing" and "Generate JSON Forms schemas"). We pass `skip-pages: true` (the custom `deploy-viewer.yml` is the sole Pages deployer).

This postprocess — not the local Python tools — is the **authoritative** SHACL/uplift check. Reproduce it locally with Docker (no fork/CI needed):

```bash
# Full validate + build (writes build/, register.json)
docker run --pull=always --rm --workdir /workspace -v "$(pwd):/workspace" \
  ghcr.io/opengeospatial/bblocks-postprocess --clean true

# One block only
docker run ... ghcr.io/opengeospatial/bblocks-postprocess --clean true --filter <bblock-id>

# Preview the register in the viewer at http://localhost:9090
docker run --rm --pull=always -v "$(pwd):/register" -p 9090:9090 \
  ghcr.io/ogcincubator/bblocks-viewer
```

Per-example validation order in the postprocess: **1) JSON Schema → 2) JSON-LD uplift (JSON + `context.jsonld` → `.jsonld`/`.ttl`) → 3) SHACL.** `tools/validate_examples.py` covers only step 1; `tools/validate_shacl.py` approximates step 3 (it gathers rules from the `$ref` graph rather than the postprocessor's bundle, so confirm against the Docker run when it matters).

### Shape targets: what a rule is allowed to claim

A `rules.shacl` travels with the `$ref` graph and then applies to **every node in the consumer's
graph**, not only to nodes that validate against the block. So a shape's target decides the scope
of its claim, and two mistakes recur:

- **A target selected by the property under test cannot fail.** Every node that reaches the
  constraint already satisfies it (`xasFacility`, fixed 2026-09-27 by adding
  `cdifd:xasAnalysisLocationClassified`, which establishes context from `schema:location` instead).
- **A target selected by a schema.org TYPE claims the whole type.** `action/rules.shacl` required
  `schema:target` of every `schema:Action` and twelve subtypes until 2026-10-28; because
  `geochemBuildingBlocks` types each analytical workflow step as a `schema:Action` (a step is a
  `schema:HowToStep`), the rule demanded an endpoint URL from a sample-preparation step — 744
  violations, none a defect. A `FILTER NOT EXISTS` for the one complaining consumer had patched the
  symptom; a type list cannot enumerate the rest.

The convention that follows: **select on the context that makes the constraint true, not on the
type that happens to carry it, and split presence from content when they have different triggers.**
`action/rules.shacl` is the worked example —

| Shape | Target | Claims |
|---|---|---|
| `cdifd:CDIFWebServiceActionShape` | `sh:targetObjectsOf schema:potentialAction` | an operation a resource offers must say where to invoke it, and have a `schema:name` |
| `cdifd:CDIFActionTargetShape` | SPARQL: Action-typed **and** carries `schema:target` | that target must be an `EntryPoint` with a `urlTemplate` |
| `cdifd:CDIFActionQueryInputShape` | `sh:targetSubjectsOf schema:query-input` | declared parameters must be described |

Content is position-independent on purpose: the block's own two examples are root nodes, not
`potentialAction` objects, so a presence-only target would have stopped checking them while
reporting green. It stays scoped to Action types because `linkRole`'s `schema:target` is also an
`EntryPoint` and legitimately carries `schema:url` instead of a template —
`cdifd:CDIFEntryPointShape` is authoritative there and accepts either.

Note the division of labour with JSON Schema, which is what makes relaxing a shape safe:
`schema.yaml` still has `schema:target` in `required`, so the constraint is unchanged for every
consumer that actually uses the block. SHACL should only assert what is true of any graph.

When you change a target, prove the rule still rejects something — `validate_shacl.py <target>
--emit-shapes shapes.ttl` gives you the bundle to run cases against, and a case the rule must
*ignore* is as important as one it must reject.

### OGC conventions vs. this repo

The generic OGC docs (<https://ogcincubator.github.io/bblocks-docs/all-bblocks-docs.md>) describe options we deliberately do or don't use:

| Generic OGC convention | This repo |
|---|---|
| SHACL in `shapes.ttl`, or `shaclShapes`/`shaclClosures` in `bblock.json` | **`rules.shacl`** auto-detected per dir; no `shaclShapes` field |
| `$ref: bblocks://{id}` | **relative paths** (`../cdifCore/schema.yaml`) |
| `x-jsonld-context` / `x-jsonld-prefixes` schema keywords | auto-detected **`context.jsonld`** + inline `@context` blocks (no `x-jsonld-*`) |
| SHACL inheritance via `isProfileOf` | schema **`allOf` composition** (profiles compose BBs; rules bundle by dependency) |

**Where a generic OGC reference disagrees with this table, this table wins.** That includes the
`ogcincubator/ogc-llm-skills` collection — `bblocks-authoring`, `bblocks-consuming`,
`bblocks-schema-ontology` — which documents the generic column as the way to author a block.
`bblocks-consuming` is installed and safe, because it describes the *published* outputs, which are
standard postprocessor products; the authoring guidance is the part that conflicts.

The three right-hand cells are not partial preferences, they are total. Measured 2026-09-28:
**0 of 93 `schema.yaml` files use `x-jsonld-*`, and 0 use `bblocks://`.** So a "fix" that converts
`../cdifCore/schema.yaml` into a `bblocks://` ref, or adds an `x-jsonld-context` keyword, is a
regression with the shape of a conformance improvement — and `resolve_schema.py` resolves relative
paths off the filesystem, so a `bblocks://` ref does not resolve here at all.

One thing the collection is right about that this repo has not done: **CDIF mints `cdif:` terms and
defines none of them.** `cdif:PrimaryKey`, `cdif:hasPrimaryKey`, `cdif:TextMapping` and the rest bind to
`https://w3id.org/cdif/` in every context and are published in schemas, but the register holds 92
`itemClass: schema` + 1 `datatype` and no `model` block, and no `ontology.ttl`. Measured
2026-09-28: `https://w3id.org/cdif/` returns 200 while `https://w3id.org/cdif/Key` and
`https://w3id.org/cdif/has_PrimaryKey` return **404**. `bblocks-schema-ontology` describes the
retrofit workflow for exactly this; it is a real gap, not yet scheduled work, and it interacts with
the `cdi:`/`cdif:` namespace rule above.

### SHACL shape IRIs and severity

Settled 2026-12-02 (maintainer; review SH-1.5-namespaces, SH-3.5-targeting, SH-3.5-severity).

- **Shape IRIs are `cdifd:`** (`https://cdif.org/validation/0.1/shacl#`). The former
  `cdifds:` (`.../0.1/data-structure/shacl#`) and `skosv:` (`.../0.1/skos#`) shapes were folded
  into it; `soso:` stays on the shapes taken from science-on-schema.org, to credit them. No
  `rules.shacl` declares `@base` any more (64 did, all the OGC template base) and none uses a
  relative IRI: the one that did, `<#ConformsToInfo>` in `dataDownload`, is now
  `cdifd:dataDownloadConformsToRecommended`. A versioned w3id namespace for shapes is left for the
  unscheduled CDIF ontology work: it changes every result's `sh:sourceShape`, so it would be one
  sweep at a release.
- **Targeting styles stay mixed on purpose** — `sh:targetClass`, `sh:targetObjectsOf` and SPARQL
  each fit their case (see *Shape targets* above), and the `schema:name "example ..."` branches in
  the item-level SPARQL targets stay (CLAUDE.md: without them the standalone block examples select
  nothing).
- **Severity:** Violation for what the JSON Schema requires; **Warning for anything an
  implementation guide calls recommended**; Info only for "may" hints and for checks of a value
  form a guide offers as one option among several. Profile-conformance shapes are Violations (see
  *Building Block Conformance URIs*). Applying this rule raised only the distribution
  `dcterms:conformsTo` shape: every other Info shape checks something the guides call optional
  (Person `contactPoint`, variable `description`) or a form they merely suggest
  (`publishingPrinciples` as a LabeledLink, where a string is also allowed).

`bblock.json` allowed values: `status` ∈ {under-development, experimental, stable, superseded, retired, invalid, reserved, submitted}; `itemClass` ∈ {schema, datatype, path, parameter, header, cookie, response, api, model} (we use `schema`). `itemIdentifier` is auto-generated from the `_sources` path — never set it manually.

## Vocabulary Namespaces

**The shared prefixes are defined by `context/cdif-context-2.0.jsonld`**, the normative CDIF
context (16 prefixes: `schema`, `dcterms`, `dcat`, `prov`, `spdx`, `skos`, `time`, `xsd`, `rdf`,
`odrl`, `dqv`, `geosparql`, `sf`, `cdi`, `cdif`, `wd`). Read the file, not a copy of it here.

Records do **not** reference that file: a CDIF record spells its `@context` out inline, as an
object. The file states which IRI each prefix stands for, and the schemas enforce it with
`const` pins on `@context`:

- **Every profile module** (`profiles/cdifProfile/*`) pins the whole table, all optional. A
  composite merges its modules' pins, so it gets the table too, and so does a module validated
  on its own. The pins are written into each module rather than `$ref`d from one block, because
  `resolve_schema.py`'s `deep_merge` merges a `@context` only while it is a plain object of
  properties; a `$ref` there counts as a complete schema and is *replaced*, dropping the other
  modules' pins (the 2026-11-07 `@context` trap in CLAUDE.md).
- **Which prefixes a record must declare** stays per module: `cdifCore` requires `schema`,
  `dcterms`, `dcat`, `prov`; `cdifCodelist` and `cdifConceptScheme` require `skos`.
- `cdifCore` and the other modules that had a `@context` require the object form (#121).
  `cdifManifest` and `cdifProvenance` gained theirs on 2026-11-30 **without** `type: object`, so
  the RO-Crate and DDI-CDI source files in `profile-provenance/examples/`, which reference
  remote contexts by URL, keep validating as before; their pins apply wherever the context is an
  object.
- `tools/check_context_pins.py` keeps the repeats honest and runs in `check-examples.yml`: every
  pin equals the table, every module pins the whole table, and every profile pins each prefix it
  uses in a property name or `const`/`enum` value.

**Why the pins matter:** SHACL never sees `@context`, only the IRIs it expands to. A prefix
bound to the wrong IRI turns every term using it into an IRI no shape targets, and nothing
reports it -- `CDIF-XAS-Full.json` hid 2 Violations and 6 Warnings that way. On 2026-11-30 the
new `cdif` pin in `cdifCore` flagged 11 release documents still binding `cdif` to the draft
`https://cdif.org/0.1/` (10 ADA records in `doc-corediscovery/examples/adaMetadata/`, plus a
`profile-manifest` demo). None uses a `cdif:` term, so the binding was a dead leftover; three
more in `doc-discoverydatadescription` were already failing on Data Description's own pin.

Domain prefixes are pinned by the domain profiles, not the shared table:

| Prefix | URI | Pinned in |
|---|---|---|
| `xas` | `https://w3id.org/cdif/xas/` | `xasDocument` (ADA records bind `xas` to ADA's own namespace, so it cannot be shared) |
| `nxs` | `https://manual.nexusformat.org/classes/` | `xasDocument` |
| `bios` | `https://bioschemas.org/` | `cdifNIAID` |
| `nde`, `cdifniaid` | see `niaidDataset/schema.yaml` | `cdifNIAID` |
| `cdifa1` | `https://w3id.org/cdif/access/profile1/` | `cdifAccess` |
| `ada` | `https://ada.astromat.org/metadata/` | `geochemBuildingBlocks` |

`csvw` is no longer used by any schema (retired to `cdi:` delimited-file properties in
October 2026); some examples still declare it, harmlessly.

## Domain-Specific Building Blocks (Moved)

The following building block categories have been refactored into separate repositories. See their respective `agents.md` files for detailed documentation:

- **ADA (geochemistry)**: [geochemBuildingBlocks](https://github.com/usgin/geochemBuildingBlocks) — 30 property BBs + 36 technique profiles
- **DDE (geoscience)**: [ddeBuildingBlocks](https://github.com/usgin/ddeBuildingBlocks) — 7 property BBs + 11 resource type profiles
- **ECRR (EarthCube)**: [ecrrBuildingBlocks](https://github.com/usgin/ecrrBuildingBlocks) — 10 property BBs + 11 resource type profiles

These repos reference core building blocks in this repository via absolute URLs (`https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/...`).

---

# Schema Tools

## Schema Pipeline

Three tools transform modular YAML source schemas into JSON Forms-compatible Draft 7 schemas and augment the bblocks-viewer register:

```
schema.yaml → resolve_schema.py → resolvedSchema.json → convert_for_jsonforms.py → schema.json
                                → augment_register.py → register.json (adds resolvedSchema URLs)
```

## resolve_schema.py

Resolves all external `$ref` references from modular YAML/JSON source schemas into a single standalone JSON Schema in **structured form** — composing BBs are deep-merged into `properties` + `allOf`, type schemas used >2 times become named `$defs` with internal `$ref`s, and recursive types stay as `$ref` cycles (the canonical JSON Schema way). Output is written to `resolvedSchema.json` next to each `schema.yaml`. Typically 88–90% smaller than the older fully-inlined form, and recursion-safe.

**$ref patterns handled:**
1. Relative path: `$ref: ../cdifCatalogRecord/schema.yaml`
2. Fragment-only: `$ref: '#/$defs/Identifier'`
3. Cross-file fragment: `$ref: ../cdifCatalogRecord/schema.yaml#/$defs/conformsTo_item`
4. Both YAML and JSON file extensions

**Usage:**
```bash
# Resolve a profile by name (searches _sources/profiles/cdifProfiles/{name}/)
python tools/resolve_schema.py CDIFDiscoveryProfile

# Resolve an arbitrary schema file
python tools/resolve_schema.py --file path/to/any/schema.yaml -o resolvedSchema.json

# Resolve all building blocks with external $refs (writes each BB's resolvedSchema.json)
python tools/resolve_schema.py --all
```

**CLI options:** `profile` (positional, profile name), `--file` (arbitrary schema path), `--all`, `-o`/`--output` (redirect a single-target run), `--stdout` (print instead of writing). The legacy `--structured` flag is accepted but ignored — structured form is the only output mode.

**Writing in place is the default (2026-08).** It used to be printing, so `resolve_schema.py <name>` reported the `$defs` and byte count while leaving `resolvedSchema.json` stale — a source edit could reach the `schema.yaml` and nothing that validates against it. `--all` always wrote, so the tool had two opposite behaviours and the quiet one was the default.

**`--all` covers 92 blocks, not 79**: every BB with external `$ref`s *or* an existing `resolvedSchema.json`. The old external-refs-only test skipped 13 blocks that ship a resolved artifact, 6 already stale. It now also reports how many files it changed — `Resolved 92 schemas: 0 updated` — because a count of files processed reads the same whether it rewrote everything or nothing.

**Type libraries keep all their `$defs`.** A block flagged `isTypeLibrary: true` in `bblock.json` publishes definitions for *other* blocks to `$ref`, so nothing local references them: the merge never collects them and `inline_low_use_defs` drops anything used ≤2 times (a def used zero times is inlined into nothing and popped). Both steps are skipped for type libraries. Before this, `ddicdiDataTypes` declared 28 `$defs` and its published `resolvedSchema.json` contained none.

**Writes LF and compares bytes.** Text-mode writes produced CRLF on Windows against LF-stored files, so every run rewrote all 92 while the text-mode comparison reported "0 updated". Repeated runs are now byte-stable.

**`if`/`then`/`else` stay in one `allOf` entry (fixed 2026-09-02).** When `merge_profile_structured` folds a composing BB into a profile, top-level keys it can't merge into `properties` (`required`, `contains`, …) are each pushed out as their own `allOf` entry. A conditional is not independent that way: split across entries, `if` alone is a no-op and `then` alone is **ignored** under JSON Schema 2020-12, so the constraint silently evaluates to nothing. `_CONDITIONAL_KEYS` now travel together.

Only two blocks carry a top-level conditional — `cdifDataStructure` and `xasOptional` — so the damage was contained, but `cdifDataStructure`'s standalone-vs-dataset dispatch had been inert in **every** composite that includes it (`xasDocument`, `cdifComplete`, `DiscoveryDataDescriptionStructure`) despite a source comment describing how it behaves there. Nothing failed: a dead conditional passes everything. Worth checking after any change to how composing BBs are merged — `python -c "import json;print([sorted(b) for b in json.load(open('_sources/profiles/cdifCompositeProfile/xasDocument/resolvedSchema.json'))['allOf']])"` should never show `['if']` or `['then']` alone.

**An unresolvable `$ref` is fatal, and nothing is written (2026-08-15).** A failed fetch, a missing file, or a fragment that isn't in the target used to print a `WARNING` and emit a `$comment` placeholder where the content belonged — so the run still "succeeded" and a schema missing whole branches replaced a good one on disk. The tool now scans the *finished* output for those placeholders (`find_unresolved`), skips writing any schema that has them, lists what failed and where, and exits 1. Checking the output rather than each failure site matters: `unresolved fragment ref:` doubles as an internal sentinel that `_inline_unresolved_defs` replaces later in the inline path, so recording at the call site would report failures that get fixed moments later.

`--allow-unresolved` restores the old write-anyway behaviour. It exists for repairing a repo whose refs are *already* broken — you need to regenerate to see the damage — not for routine use.

This is not hypothetical. `ecrrBuildingBlocks` points every one of its 25 cross-repo `$ref`s at `https://usgin.github.io/metadataBuildingBlocks`, which does not exist; all 25 404. Its committed `resolvedSchema.json` were generated with every ref failing, so regeneration reproduces them exactly — zero drift, and the published schemas are missing all their cross-repo content. `ddeBuildingBlocks` has 3 refs still on the pre-reorg `_sources/cdifProperties/` path (now `cdifDataType/`); regenerating it today would collapse its artifacts from 98k lines to 10k.

**Emitted source locations never contain a local path.** A URL-fetched schema is cached under a per-run `tempfile.mkdtemp()`, and that absolute path was being written into `$comment` values — making output differ on every run and baking the local username into committed artifacts. `_display_source()` maps a cache path back to its URL, falls back to a repo-relative path, and never emits an absolute local path. `geochemBuildingBlocks` has 47 committed artifacts carrying 92 such paths; that alone made it "drift" on every regeneration, with two runs differing only in `resolve_schema_ktd_n0em` vs `resolve_schema_wv3kcf7_`.

**Requirements:** Python 3.6+ with `pyyaml`

**Key implementation details (tools/resolve_schema.py):**
- `deep_merge` with `_is_complete_schema` heuristic: when merging `properties` dicts, overlay properties with `type`/`oneOf`/`anyOf`/`allOf`/`$ref` **replace** the base entirely; partial constraint patches (no composition keywords) are deep-merged. Exception: where both define `items`, the two are kept as `items.allOf`, and the base's array-level keywords (`minItems`, `maxItems`, `uniqueItems`, `contains`, `minContains`, `maxContains`) survive unless the overlay states its own (`_ARRAY_CONSTRAINT_KEYS`). Before 2026-10-26 they were dropped, which silently removed xasCore's required analysis event from xasDocument when xasOptional's `prov:wasGeneratedBy` patch was merged over it. Two further exceptions since 2026-11-07, both so that a composite enforces what its modules declare: where both sides are **plain object schemas** (`type: object` with `properties` and none of `oneOf`/`anyOf`/`allOf`/`$ref`/`not`/`if`/`then`/`else`) they are merged rather than replaced, with `required` as the union (`_is_plain_object_schema`) -- without this only the last module's `@context` prefixes survived, so `cdifCore`'s five `const` pins and its four required prefixes reached no composite; and a `contains` the base carries, directly or accumulated as `allOf: [{contains: ...}]` entries, **survives a replacement** (`_contains_entries`), because it is a separate constraint rather than part of the shape -- without this `DiscoveryDataDescription` demanded `data_description/1.1` and forgot the core and discovery declarations it also composes Since 2026-12-03 a `required` list is the union in **every** merge, not only between plain object schemas: a partial patch (`{properties, required}`, no `type`) went through the generic path, which replaced the list, so `cdifDiscovery`'s `schema:subjectOf` patch (`required: [dcterms:conformsTo]`) erased `cdifCore`'s five and no composite required the catalog record's `@id`, `@type`, `schema:about` or `schema:additionalType`.
- Two-pass `$defs` resolution: pass 1 resolves external file refs with empty defs dict, pass 2 uses `_inline_unresolved_defs` to replace `$comment` placeholders left by forward cross-def fragment refs. `_inline_unresolved_defs` also handles direct `$ref: '#/$defs/X'` nodes encountered during placeholder resolution with the same cycle protection (`resolving` set), so self-recursive root-class refs (e.g. `cdi:isVariantOf` → StatisticalClassification on a StatisticalClassification BB) don't blow up.
- **Cycle handling:** local fragment refs to inline `$defs` are promoted to top-level `$defs` of the structured output (with disambiguated names if there's a collision with BB-level promotions); cross-file fragment refs to inline `$defs` are also promoted instead of falling through to whole-file resolution. `_resolve_promoted_defs` resolves each promoted entry, iterating until the promotion set is stable. Cycles are expressed as `$ref: #/$defs/<name>` — the canonical JSON Schema way to handle recursion. `inline_low_use_defs` collapses non-cyclic, low-use defs back inline; `_is_in_cycle` (graph-reachability check via `_has_ref_to`) excludes cyclic defs to avoid producing dangling self-refs.
- Strips metadata keys (`$id`, `x-jsonld-*`) from output
- **URL ref resolution with transitive fetch**: URL `$ref`s (e.g. to GitHub Pages) are fetched and cached in a directory tree mirroring the URL structure (`host/path/...`). When a fetched file contains relative `$ref`s to sibling files, the resolver reconstructs the URL from the cache path and fetches on demand (`_fetch_relative_in_cache`). This enables full resolution of cross-repo building block references without requiring local clones.
- **Draft 2020-12 `$ref` siblings:** when a `$ref` carries sibling keywords (e.g. `description`), they merge into the `$ref` node directly rather than being wrapped in `allOf [{$ref}, {siblings}]`. Draft 2020-12 evaluates sibling keywords alongside the referenced schema, so the allOf wrap is unnecessary and the merged shape is more compact and metaschema-clean.
- **`merge_profile_structured` keys handling:** top-level keys other than `properties`/`allOf`/identity (e.g. `required`, `contains`) on a composing BB become `allOf` constraint entries on the merged result rather than being inserted into the merged `properties` dict. Multiple BBs' `required` lists therefore compose by intersection (each is its own constraint) instead of clobbering each other or polluting `properties`.

**Key implementation details (`tools/resolve_schema.py`):**
- Flattens all `$defs` to a single global scope; `--inline-single-use` inlines defs referenced only once
- Tracks `source_file` through `process_schema()` so that internal `#/$defs/X` refs within externally-referenced files are resolved against the source file and promoted to global scope (fixes transitive internal ref resolution)
- Collapses alias `$defs` (e.g. `DefinedTerm_2: {$ref: "#/$defs/DefinedTerm"}`) that arise when multiple building blocks each declare a local `$defs` entry pointing to the same external schema — rewrites all references to point directly to the canonical def and removes the aliases
- Cycle detection via `processing_stack` set

## audit_cdif_vocabulary.py

Inventories every live `cdif:` term, as the input for authoring a CDIF ontology. Added 2026-09-28.

```bash
python tools/audit_cdif_vocabulary.py --self-test                    # run FIRST
python tools/audit_cdif_vocabulary.py -o cdif_ontology_register.json --md cdif_ontology_register.md
#   a reviewer writes into "definition"; re-running CARRIES THOSE FORWARD
```

Follows the `audit_ig_consistency.py` pattern: annotations are matched on **term name**, never on
position, and both outputs are gitignored — the register is a working document, the ontology it
feeds is what gets committed.

**Why it exists: `cdif:` terms do not resolve.** Measured 2026-09-28 — `https://w3id.org/cdif/`
returns 200 only because it redirects to the *book* (human HTML, not a namespace document), while
`https://w3id.org/cdif/Key` and `https://w3id.org/cdif/has_PrimaryKey` return **404**. The register
holds 92 `itemClass: schema` + 1 `datatype`, no `model` block, no `ontology.ttl`. So the terms are
minted, bound in every `@context`, published in schemas — and defined nowhere.

**47 live terms: 8 classes, 39 properties.** A grep finds 52; five of those are prose in comments
and descriptions, and walking the schema is what tells them apart. Every applicator is walked
(`allOf`/`anyOf`/`oneOf`/`if`/`then`/`else`/`items`/`contains`/`additionalProperties`/`not`/`$defs`) —
if you add an applicator keyword, check this walker handles it, the same hole that made `contains`
invisible to `audit_ig_consistency.py` across 76 files.

**Domain is inferred two ways, on purpose.** `domains` is the nearest enclosing `@type`;
`shacl_domains` is an independent read from `sh:targetClass`. Neither is authoritative, and where
they disagree the disagreement is the finding.

**Definitions are pulled from the release-repo implementation guides**, which carry what the schemas
mostly do not: 23 terms have an unambiguous `**Description:**` there. It reads them through
`audit_ig_consistency`'s own `read_guide`, so "what is a property block" cannot drift from the tool
that audits them, and it is **optional by design** — CI clones only this repo, so an absent sibling
checkout means "no guide definitions", never a failed run. Each term carries `definition_from`
(`guide` or `reviewer`), so extracted text stays distinguishable from authored text, and a
reviewer's value always outranks a guide's.

**Where guides disagree, nothing is settled automatically.** 8 terms are described differently in
different guides, and those differences are mostly per-class phrasings — picking one silently would
flatten a real distinction, which is the mistake that collapsed three senses of
`schema:additionalType`. They are surfaced in `guide_variants` instead. Most are cosmetic (`cdif:name`
differs across five variants, two of them only by the typo "liguistic" in
`doc-discoverydatadescriptionstructure`), but **`cdif:references` is a genuine modelling question**:
it means "the codelist whose notation values define the allowed values" on `cdif:EnumerationDomain`
and "object reference to the target of the foreign key" on `cdif:ForeignKey`. One property name, two
unrelated relations — an ontology must either give it a union range or split it.

**Guides define properties, never classes.** Every heading is a property (`### cdif:hasPrimaryKey`),
so all 8 classes remain undefined and are unavoidably authoring work.

Findings on the first run, worth knowing before the editorial pass:

- **8 properties have no description anywhere**, so their definitions must be written from scratch.
- **7 are described differently at different sites**, so those sites must be reconciled before one
  definition can be written.
- **Only 8 classes carry 39 properties** — most `cdif:` properties hang off `cdi:` classes, so an
  ontology cannot be self-contained: its `rdfs:domain` values point into the DDI-CDI namespace.
- **`cdif:isDefinedBy_Concept` is a dead rule.** `cdifRepresentedVariable`'s schema declares it
  under `$defs/ConceptSystem` while its SHACL advises it on `cdi:RepresentedVariable`, and that
  property shape carries `sh:path`, `sh:severity` and `sh:message` with **no constraint component** —
  so every value conforms and it can never produce a result. The sibling `cdif:name` shape has
  `sh:minCount 1` and does fire.
- **`cdifOpenApi/schema.yaml:48` points authors at a retired class**: "encode as a `cdif:Reference`",
  folded into `labeledLink` and archived 2026-09-23.

Note SKOS is the wrong model here, despite the XAS vocabularies using it: those are *concepts*
(values), while these are classes and predicates. `cdif:name a skos:Concept` then used as a
predicate is not valid RDF. RDFS-level (`rdfs:label`, `rdfs:comment`, `rdfs:domain`, `rdfs:range`,
`rdfs:isDefinedBy`) is enough and is the right shape.

## affected_blocks.py

Which blocks must be regenerated when a given set of files changes. Added 2026-09-28 so
`check-schema-drift.yml` can stop regenerating all 92 blocks (~11 min) on every pull request.

```bash
python tools/affected_blocks.py --base origin/main          # what this branch can move
python tools/affected_blocks.py --changed _sources/a/schema.yaml ...
python tools/affected_blocks.py --self-test --drift-test    # CI runs both on every PR
```

Prints repo-relative `schema.yaml` paths, one per line, or the single token `ALL`.

**A block's resolved output depends only on its own `$ref` closure**, which is what makes this
safe. Checked, not assumed: `inline_low_use_defs` counts via `count_def_refs(schema)` on one
in-memory schema, so there is no register-wide use count; and `_is_type_library` is evaluated on
the root `schema_path` only (`resolve_schema.py:1396`, `:1413`), so a dependency's `bblock.json`
cannot move a dependent's bytes. **If either grows cross-schema state this tool under-reports and
a PR goes green over real drift** — which is why `push` to `main` keeps the unconditional
`--all`. That backstop is the thing that would notice; do not make `main` incremental too.

**The saving is not uniform**, and the graph is why. Reverse-closure size as a fraction of
`--all`: `xasFacility` 4%, `cdifCodelist` 13%, `spatialExtent` 14%, `linkRole` 15%, but
`identifier` 63% and `skosConcept` 65%; `ddicdiDataTypes` has 22 direct dependents. A fast common
case, not a fast worst case. Measured for `xasFacility`: 4 blocks in 4.5 s.

**What propagates, and what does not.** A changed `schema.yaml` propagates to dependents. A
changed `resolvedSchema.json` or `bblock.json` affects that block alone — artifacts are outputs,
so nothing downstream reads them. Files outside `_sources/` cannot reach a generated schema, which
is why the 527-file `build/` auto-commits score zero blocks.

**`RESOLUTION_TOOLS` is the three tools the workflow runs plus their local imports**, and the
self-test derives it from the workflow and the import graph — add a tool to the workflow without
listing it and the test fails. The first version treated *every* `tools/` change as a full sweep,
which measured as useless against real history: a change to `audit_ig_consistency.py`, which
cannot write a schema at all, regenerated all 92 blocks, and most PRs here touch some tool.

**`--drift-test` is the guard that matters**, and it is the reason to trust the rest. It seeds a
property in `xasFacility` and proves it reaches `xasGeneratedBy`, `xasCore` and `xasDocument`
three `$ref`s downstream, in a throwaway copy of the tree; it also asserts `spatialExtent`
*outside* the closure is untouched, so it fails if the closure degenerates to "everything". It was
falsified before being trusted — stubbing the closure to the seed alone, and to direct dependents
only, both fail it. The one-hop stub is the dangerous one: it looks entirely plausible and a naive
test passes it.

`regenerate_schema_json.py` is **not** narrowed and runs fully on every event: 93 blocks in ~1.3 s,
and it reads `schema.yaml` rather than `resolvedSchema.json`, so there is nothing to gain. That
half of the drift check stays exhaustive.

## uml_to_schema.py (moved)

The UML/XMI → building-block schema generator now lives in the cdif-umlmodel repo as `../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py`, together with the modules it imports (`rst_augment.py`, `definition_lookup.py`, `rst_documentation.py`) and the cached `vocabularies/`. Its CLI, conventions and opt-in round-trip flags are documented in `cdif-umlmodel/cdifjsonxmi/uml_to_schema.md`. Run it from this repo's root as `python ../cdif-umlmodel/cdifjsonxmi/uml_to_schema.py --xmi ... --class ... --bb-name ... --out-dir _sources/ddiProperties/`; it reads `_sources/` here by default (`--sources-dir` overrides).

## convert_for_jsonforms.py

Reads a composite profile's `resolvedSchema.json` (from
`_sources/profiles/cdifCompositeProfile/{name}/`, located by `_find_resolved_schema`) and converts
it to JSON Forms-compatible Draft 7:
- Converts `$schema` from Draft 2020-12 to Draft 7
- Simplifies `anyOf` patterns for form rendering (single-item anyOf unwrapped, duplicate removal)
- Converts `contains` → `enum` and `const` → `default`, including a `contains` written as
  `{anyOf: [{const: A}, {const: B}]}`, and gives a list-valued `@type` a `default` so a layout with
  no control for it can still produce a conforming record
- Merges technique profile constraints into distribution `oneOf` branches
- Preserves `oneOf` in distribution (3 branches: single file, archive, WebAPI)
- Merges file-type `anyOf` (from `files/schema.yaml`) into flat hasPart item properties
- Removes `not` constraints and relaxes `minItems`
- **Last**, hoists repeated subtrees into `$defs` (`hoist_shared_subtrees`). Every earlier pass
  assumes a fully inlined tree, so this must not run before them.

**The output is NOT ref-free**, despite what this section said until 2026-11-23. Recursive `$defs`
were always kept as named `$refs` — inlining them cannot terminate — and shared shapes are now kept
too. A node that a uischema control resolves through is never hoisted, and that protection re-bases
through each `options.detail`, because a detail renderer resolves its inner scopes against the array
item rather than the schema root. See the CLAUDE.md trap for the measurements.

**Usage:**
```bash
python tools/convert_for_jsonforms.py --profile CoreDiscovery -v
python tools/convert_for_jsonforms.py --all -v
```

`--profile` or `--all` is required; there is no positional form. `ALL_PROFILES` is
`["CoreDiscovery", "xasDocument"]` — the only two with a hand-written layout under
`_sources/jsonforms/profiles/cdifProfiles/`.

**Output:** `build/jsonforms/profiles/{name}/schema.json`, plus `uischema.json` and `defaults.json`
copied verbatim. The `cdifProfiles/` segment appears only for a profile whose name begins with
`CDIF` (`_PROFILE_SUBDIR`), which neither live profile does. Output for profiles the converter no
longer generates was removed on 2026-11-23: `BasicDiscovery`, `XASdata`, 36 `adaProfiles/` and four
`cdifProfiles/CDIF*`, all frozen at whatever the converter emitted in May–July 2026.

## augment_register.py

Adds `resolvedSchema` URLs to `build/register.json` for each profile building block. Scans bblock identifiers for `.profiles.{name}` patterns and checks whether `_sources/profiles/cdifProfiles/{name}/resolvedSchema.json` exists. If so, adds the GitHub Pages URL as `bblock.resolvedSchema`.

**Usage:**
```bash
python tools/augment_register.py
```

**Why:** The bblocks-viewer fork has a "Resolved (JSON)" button in the JSON Schema tab that fetches the resolved schema from this URL. The OGC postprocessor doesn't know about `resolvedSchema.json`, so this script injects the URLs after the postprocessor generates `register.json`.

**Workflow integration:** The `generate-jsonforms` workflow runs this after `convert_for_jsonforms.py` and stages `build/register.json` alongside `build/jsonforms/`. It is also run by `deploy-viewer.yml` before the Pages upload (see below).

## deploy-viewer.yml Workflow

`process-bblocks.yml` (the "Validate and process Building Blocks" workflow) calls the OGC postprocessor reusable workflow with **`skip-pages: true`**, so the postprocessor validates, builds `build/`, and commits artifacts but does **not** deploy GitHub Pages. **`deploy-viewer.yml` is the sole Pages deployer.** (Previously both deployed Pages, which caused a ~30s window on every push where the custom pages — `bblocks-viewer.html`, the landing — 404'd, plus a cross-workflow Pages-deployment race; `skip-pages` removes both.)

`deploy-viewer.yml` builds and deploys the entire site:

1. **Runs `augment_register.py`** — injects `resolvedSchema` URLs into `build/register.json`
2. **Runs `tools/generate_custom_report.py`** — granular SHACL-severity `report.html`
3. **Generates `config.js`** — points `window.bblocksRegister` at the local register and sets `baseUrl: '/metadataBuildingBlocks/viewer/'` (the SPA router base)
4. **Generates `viewer/index.html`** — the SPA loader, loading JS/CSS assets from the CDIF-org fork `cross-domain-interoperability-framework.github.io/bblocks-viewer/`. Served at the **directory** path `/viewer/` so the Vue router base resolves to `/` (home). Carries a deep-link *restore* snippet.
5. **Generates `index.html`** — the custom landing page (two cards: JSON Schema viewer + UML model browser); copied to `404.html`, which carries a deep-link *redirect* snippet.
6. **Generates `bblocks-viewer.html`** — a redirect stub to `viewer/` so the pre-move URL still resolves.

**SPA deep links** (spa-github-pages technique): GitHub Pages serves the site `404.html` (the landing) for unknown paths, so a direct `/viewer/<route>` URL would never boot the SPA on its own. `404.html` redirects `/viewer/<route>` → `/viewer/?/<route>`; `viewer/index.html` rebuilds the route via `history.replaceState` before the app boots. Non-viewer 404s still render the landing.

**Trigger:** Runs after "Validate and process Building Blocks" completes successfully, or via `workflow_dispatch`.

**Workflow chain on push:**
```
push → "Validate and process Building Blocks" (postprocessor, skip-pages: true — no Pages deploy)
         ├──→ "Generate JSON Forms schemas" (convert + augment + commit build/)
         └──→ "Deploy custom bblocks-viewer" (sole Pages deployer: augment + report + config.js
                + viewer/index.html + index.html/404.html + bblocks-viewer.html → Pages)
```

**Custom validation report:** After augmenting the register, the workflow runs `tools/generate_custom_report.py` to replace the bblocks-postprocess `report.html` with a version that shows granular validation labels instead of binary PASS/FAIL. See [generate_custom_report.py](#generate_custom_reportpy) below for details.

**Key detail:** Both `generate-jsonforms` and `deploy-viewer` run `augment_register.py` independently. `generate-jsonforms` commits the augmented `register.json` to the repo (for future runs). `deploy-viewer` augments the checked-out copy before uploading to Pages (because it can't wait for the other workflow's commit).

**bblocks-viewer fork:** `Cross-Domain-Interoperability-Framework/bblocks-viewer` (forked from `smrgeoinfo/bblocks-viewer`, itself forked from upstream `ogcincubator/bblocks-viewer`). Its `gh-deploy.yml` builds the Vue app (`yarn build --base=https://<org>.github.io/<repo>/`) and deploys to `cross-domain-interoperability-framework.github.io/bblocks-viewer/`. The fork adds the "Resolved (JSON)" button to `JsonSchemaViewer.vue` and `resolvedSchema` to `COPY_PROPERTIES` in `bblock.service.js` — upstreamed via `ogcincubator/bblocks-viewer` PR #6.

## generate_custom_report.py

Reads `build/tests/report.json` (generated by the OGC bblocks-postprocess pipeline) and generates a custom `build/tests/report.html` with granular validation labels instead of binary PASS/FAIL.

**Labels:**
- **Passed** (green) — JSON Schema passes, no SHACL issues
- **JSON Schema Fail** (red) — JSON Schema validation failed
- **SHACL: N Violation, N Warning, N Info** — SHACL issues with severity counts, colored by highest severity (red for Violation, yellow for Warning, blue for Info)
- Both JSON Schema and SHACL badges appear if both have issues
- `requireFail` test resources show "Passed (expected fail)" as before

**Pass criteria at building block level:** JSON Schema passes AND no SHACL Violations. SHACL Warnings and Info are displayed but do not cause failure. This is explained in a note at the top of the report.

**Usage:**
```bash
python tools/generate_custom_report.py
python tools/generate_custom_report.py --input build/tests/report.json --output build/tests/report.html
```

**How it works:** Parses the SHACL Turtle graphs embedded in each `report.json` entry (the `graph` field contains the full `sh:ValidationReport` RDF), extracts `sh:resultSeverity` values, and counts them per severity level. The original bblocks-postprocess treats all SHACL non-conformance as failure (`sh:conforms false` → `isError: true`), regardless of whether the results are Violations, Warnings, or Info.

**Workflow integration:** Called by `deploy-viewer.yml` after `augment_register.py`, overwriting the bblocks-postprocess `report.html` before the Pages upload. The original `report.json` is preserved unchanged.

**Requirements:** Python 3.6+ (no additional dependencies — uses only `json`, `re`, `html`, `os`, `argparse`, `collections`)

## generate_property_table.py (in CDIF/Discovery repo)

Generates an Excel workbook (`<bbName>_properties.xlsx`) listing all properties from a building block or profile schema. For profiles, composing BB properties are merged into a single main worksheet; type schemas referenced via `$defs` get separate worksheets.

**Columns:** Field Name, Containing Class, CDIF Content Model (from crosswalk), Data Type(s), Cardinality, Enum/Const Values, Description.

**Type description logic:**
- Objects with a single `@id` property → `object reference`
- Objects with a single `@list` property (JSON-LD ordered list) → `list of <item types>`
- `anyOf`/`oneOf` unions → `Type1 | Type2 | ...`
- Arrays → `array of <item type>`

**Usage:**
```bash
# Generate property table for a building block
python generate_property_table.py path/to/_sources/profiles/cdifProfile/cdifCore/schema.yaml

# Generate property table for a profile
python generate_property_table.py path/to/_sources/profiles/cdifCompositeProfile/CoreDiscovery/schema.yaml
```

**Location:** `C:\Users\smrTu\OneDrive\Documents\GithubC\CDIF\Discovery\generate_property_table.py`

**Requirements:** `openpyxl`, `pyyaml`. Optionally uses `CDIF-metadata-crosswalks-merged.xlsx` for CDIF Content Model lookups.

## validate_examples.py

Validates all example JSON files against their resolved schemas.

**One resolver, not two.** Resolution uses `tools/resolve_schema.py`'s `resolve_structured` — the same code that writes `resolvedSchema.json` — so the gate validates the artifact that ships, falling back to that module's inline `resolve_file` for schemas whose recursion defeats structured resolution. It previously used the root `schema_resolver.py`, which resolved some schemas differently: an example could pass the gate and be invalid against the published block, or the reverse (a `ddicdiPhysicalDataSet` example did exactly that). That file is now in `archive/` — switching changed no result, 152 passed / 0 failed either way. The resolver narrates on **stderr** (24 print sites), so the call is wrapped in `redirect_stderr`/`redirect_stdout`; without it the pass/fail report is buried under ~30 KB of chatter.

**Usage:**
```bash
# Validate all examples
python tools/validate_examples.py

# Verbose output (shows pass/fail for each)
python tools/validate_examples.py --verbose

# Filter to specific building blocks
python tools/validate_examples.py --filter spatialExtent
```

**CLI options:** `--verbose`/`-v` (show pass/fail for each example), `--filter`/`-f` (only validate paths containing this string).

**Read the error count, not just the failure count.** The summary is
`N passed, N failed, N errors` — a file that cannot be read or parsed is an **error**, not a
**failure**, and is therefore invisible to the "anything but 0 failed is yours" convention. Two
`niaidDataset` examples sat in that blind spot until 2026-11-12, dropping out of the gate entirely
while it reported `159 passed, 0 failed`; they were valid, and the read was at fault. Current
expected output is `161 passed, 0 failed, 0 errors`.

**Requirements:** `pyyaml`, `jsonschema`

## validate_shacl.py

Standalone, opt-in SHACL validation for a single building block or profile — complements `validate_examples.py` (which is JSON-Schema-only). It resolves the target by name or path, gathers the target's `rules.shacl` **plus every transitively-composed BB's** `rules.shacl` (by walking `schema.yaml` `$ref` links), expands each `example*.json` from JSON-LD to RDF (injecting the BB's `context.jsonld` when an example has no inline `@context`), and runs `pyshacl` (advanced mode, `allow_warnings=True`).

**Report-only by default (always exits 0)** so it can serve as a non-fatal "warnings" check; `--strict` exits non-zero on any `sh:Violation`. The JSON-Schema `validate_examples.py` remains the default gate.

**Usage:**
```bash
# Validate one profile's examples against its (transitively gathered) SHACL rules
python tools/validate_shacl.py CDIFDataStructureProfile

# List every result (warnings + info), not just violations
python tools/validate_shacl.py CDIFDataStructureProfile --verbose

# Fail the run on any sh:Violation
python tools/validate_shacl.py _sources/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure --strict
```

**CLI options:** `--verbose`/`-v` (list every result, not just violations), `--strict` (exit non-zero on violations).

**Requirements:** `pyshacl` (pulls in `rdflib`, which also provides the JSON-LD parser). Install with `pip install --user pyshacl`.

**Caveat:** it reimplements rule-bundling from the `_sources` `$ref` graph rather than the OGC `build/` bundle, so it can drift from what CI validates — verify against a CI run before treating it as authoritative.

## test_fail_cases.py

The JSON Schema half of the negative tests (authoring rules under *Building Block Structure*).
For every `tests/*-fail.json` it validates the case against its **own** block's
`resolvedSchema.json` and gives one verdict:

- `ok`: it fails, and an error concerns the property the filename names.
- `MISDIRECTED`: it fails, but on something else, so it would fail the same way with that rule
  deleted.
- `DEAD`: it validates cleanly and asserts nothing.

```bash
python tools/test_fail_cases.py --strict      # exit 1 on any DEAD, MISDIRECTED or byte-identical case
python tools/test_fail_cases.py --coverage    # also list blocks with no tests/
```

The matcher (`mentions_subject`) walks every error, including the branch errors inside
`error.context` of an `anyOf`/`oneOf` failure (`all_errors`). It skips three kinds of evidence:
an error whose path ends `@type`, a message that prints the whole instance (an `anyOf` message
contains every token in the document), and "is not of type 'array'". A match in the error
**path** is the strong evidence. It is the CI gate in `check-examples.yml`, which also fails on
a `SKIP` (a case with no `resolvedSchema.json`, or not JSON), since a skipped case would
otherwise pass. **2026-11-30: 162 of 162 `ok`, 0 byte-identical.**

## cross_check_fail_cases.py

The SHACL half of the negative tests. `test_fail_cases.py --strict` proves each
`tests/*-fail.json` fails **JSON Schema** for the reason its filename names; this runs each one
through its block's SHACL bundle — built by `validate_shacl.py`'s own functions, so it is the
bundle `--emit-shapes` writes — with pyshacl `advanced=True`, and reports whether SHACL flags the
same defect. A disagreement is a finding to read, not a failure: **report-only, always exits 0**
(1 only if no case matched or `--self-test` fails).

```bash
python tools/cross_check_fail_cases.py --self-test   # run FIRST: proves the harness can see a flag
python tools/cross_check_fail_cases.py               # every case: table + counts
python tools/cross_check_fail_cases.py -f odrl -v    # substring filter; -v lists the new results
```

Verdicts: `agree` (a new Violation/Warning whose path, message or shape names the property),
`missed` (a shape that constrains the property selects the node carrying it, and nothing fired),
`untargeted` (a rule exists but no shape holding it selects that node — usually a standalone item
fragment whose shape targets it by position in a record), `no-rule` (no `sh:path` is the property),
`no-shapes` (empty bundle), `error`. "The property" is the last `-`-separated segment of the
filename stem, matched exactly to an IRI's local name.

Two things it does that a naive version gets wrong:

- **"New" is against the block's valid examples, keyed on the constraint component too.** One
  `sh:message` often sits above both a `minCount` and a `datatype`, so `schema:description: 42`
  is reported under *"A description of the resource is recommended"* — the same message a record
  lacking a description raises. Without the component in the key, that real flag was discarded
  as pre-existing and three composites read `missed`.
- **Targeting is measured, not assumed.** Each targeted shape gets a probe copy carrying its
  targets and an always-failing `sh:class`, so pyshacl lists exactly the nodes it selects. This is
  the "a harness that builds a node the shape cannot select reports clean on both sides" trap
  turned into a verdict (`untargeted`), rather than a silent pass.

**Result on 2026-11-30, 162 cases on `main`:** agree 77, missed 17, untargeted 18, no-rule 37,
no-shapes 13, error 0. On 2026-11-29 the 138 cases then on `main` gave agree 54, missed 27.
The shape fixes in #142 account for the change: value checks moved outside the identification
`sh:or`s, and Info value checks raised to Warning. The remaining `missed` and `no-rule` are mostly
expected. RDF cannot see an empty array, an array-versus-scalar difference, a sealed reference or
an `@context` prefix, and several JSON Schema constraints have no SHACL twin. The commit that
added the tool records the triage; re-run rather than trusting these numbers.

## cdif_record_to_html.py

Renders a CDIF JSON-LD metadata record as a **single self-contained HTML page** (inline CSS/JS, no
CDN, no network) with one tab per metadata profile section. Read-only — it never touches `_sources`.

**Layout is selected by the record, not by a flag.** The tool reads
`schema:subjectOf` → `dcterms:conformsTo`, maps each declared URI to a profile module, and gives
each matched module a tab holding the properties that module declares. A `cdifComplete` record
yields Core / Discovery / Data Description / Data Structure / Provenance / Manifest / Metadata
Record; an `xasDocument` record picks up XAS Core and XAS Optional with no domain-specific code.

**The profile registry is scanned, not hardcoded** — `_sources/profiles/cdifProfile/*` and
`_sources/xasProperties/*` are read at startup for the conformance URI each module pins, so a new
module or a version bump needs no change here. Two details that registry depends on:

- **URIs come from `schema.yaml`, never `resolvedSchema.json`.** A resolved schema inlines other
  blocks into `$defs`, and their conformance `const`s come with them — reading the resolved file
  makes a module claim URIs it does not own (`cdifDataStructure` picked up `codelist/1.1` this
  way). Descriptions are still taken from `resolvedSchema.json`, where `$ref`'d properties have them.
- **`rules.shacl` is scanned too**, for `sh:hasValue` pins. No module relies on this today —
  `xasOptional` was the one that pinned only in SHACL, and it now pins in its schema as well. The
  scan is kept because a SHACL-only pin is invisible to a `const` scan and the tool would silently
  file that profile's properties under "Additional" rather than reporting anything wrong.
- Namespace declarations under `@context` are skipped, and a conformance URI is required to have no
  trailing `/` (the convention above) — otherwise `xas:` → `https://w3id.org/cdif/xas/` registers
  as a profile.

**Nothing in the record is dropped.** A property no declared module defines still renders — at the
root in an "Additional" tab, marked as unvalidated by the declared profiles; nested, in place.
Verified across all 126 non-DDI examples in the repo: every root property lands in a tab.

**Property precedence:** a property declared by more than one selected module goes to the most
specific one (`MODULE_ORDER`), so `schema:variableMeasured` shows under Data Description rather
than Discovery when a record declares both.

**Usage:**
```bash
# Render a record (writes <record>.html next to it)
python tools/cdif_record_to_html.py _sources/profiles/cdifCompositeProfile/cdifComplete/exampleCDIFcomplete.json

# Choose the output path
python tools/cdif_record_to_html.py record.json -o /tmp/record.html

# Show the discovered conformance-URI registry (diagnose "unrecognised URI")
python tools/cdif_record_to_html.py --list-profiles
```

**CLI options:** `-o`/`--output`, `--title`, `--profile-dir` (repeatable, overrides the scanned
defaults), `--list-profiles`. Exit `2` on an unreadable or non-object record; unrecognised
conformance URIs are a stderr warning and are listed in the Metadata Record tab, not an error.

**Requirements:** `pyyaml` only (already in `requirements.txt`).

**Curated layout from the JSON Forms uischema.** When a record satisfies a profile that ships
`_sources/jsonforms/profiles/*/<profile>/uischema.json`, the tabs come from that file's
`Categorization → Category → Group → Control` tree rather than from one-tab-per-module: curated
section names (*Basic Info · Attribution · Access & Distribution · Coverage & Quality · Metadata
Record*), group headings, human labels (*Identifier (DOI)*, *Authors (ordered)*, *Grants*) and the
profile's own field order. This is the same categorisation the ADA metadata forms use.

**`uischema.json` is hand-authored source, not generated.** `convert_for_jsonforms.py` generates
only `schema.json`; it *copies* `uischema.json` and `defaults.json` from
`_sources/jsonforms/profiles/<group>/<profile>/` into `build/`. So a property missing from a form
layout is fixed by editing that file — there is no generator to re-run — and a new profile needs one
written by hand before it gets a curated layout. A record matches a
layout only when it declares **every** conformance URI that layout's composite profile requires;
the most specific match wins, and everything falls back to the module-derived tabs.

**Layout discovery requires a live composite** under `_sources/profiles/cdifCompositeProfile/`, not
just a uischema directory. A form layout can outlive its profile: `XASdata`'s composite was archived
in July 2026 in favour of `xasDocument`, yet its uischema sat under the old name for a year while
`xasDocument` — the profile that actually ships — had none, so `convert_for_jsonforms.py` silently
copied no form files for it. The directory has been renamed to `xasDocument` and extended to the
slices that composite adds over `XASdata` (data description, data structure, the full discovery
set), so it now covers all 6 conformance URIs. The composite check stays as the guard against the
next such orphan.

**Both uischemas now place every property their profile declares** (verified: compare a profile's
module properties against the scopes in its uischema). Five were missing from CoreDiscovery —
`schema:sameAs`, `schema:measurementTechnique`, `dqv:hasQualityMeasurement`, `prov:wasGeneratedBy`,
`prov:wasDerivedFrom` — and 15 from the renamed xasDocument. A property with no control still
renders, in "Additional", which is how the gap was visible at all.

**Version-tolerant profile matching.** A declared conformance URI is matched exactly first, then
by stem with the trailing version segment removed. Records in the wild declare the version they were
written against: the 81 ADA records in `amds-ldeo/metadata/testJSONMetadata` say
`https://w3id.org/cdif/core/1.0` where this repo pins `core/1.1`, and under exact matching every one
of them collapsed to a fallback Core tab plus "Additional". Matching on the stem gives them their
real Core / Data Description / Provenance / Manifest split (properties left unplaced across the 81:
243 -> 162). The version difference is reported in the Metadata Record tab as
`<declared> (laid out as <known>)` rather than hidden.

**`@graph` documents.** A CDIF document may be a named graph — `{"@context":…, "@graph":[…]}` —
carrying the dataset alongside the concept schemes or codelists it refers to. The dataset node
becomes the record and the remaining nodes are grouped by `@type` into their own tabs, so 60 concept
schemes are browsable rather than one blob. The document-level `@context` is carried onto the
primary node so its CURIEs still expand. Rendered as a single object these documents produced no
profile match at all — `schema:subjectOf` lives inside the dataset node, not at the document root —
and the whole graph landed in "Additional".

**The source file name is shown in the page header**, as a chip beside the `@id`. Both the CLI and
the picker app pass it through.

**Collapsible sections.** Property sections and nested node cards are `<details>`, open on arrival
so nothing is hidden, with `expand all` / `collapse all` in the tab bar acting on the visible tab.
Collapsed, a long record reads as a scannable list of headings; each node card shows its row count
so a collapsed card still says how much is inside. Nodes nested two or more levels deep, and all
companion graph nodes, start collapsed: a Dataverse survey record otherwise opened ~19,400
`<details>` on one 15 MB page. That is now ~1,700.

A **list-valued section with more than `COLLAPSE_OVER` (5) entries also starts collapsed**, with its
entry count in the heading — `schema:variableMeasured` and `schema:distribution` in practice, but
the rule is by shape rather than property name, so a new long property needs no change. This barely
moves the open-`<details>` count (those children were already collapsed by depth) and matters
visually: that survey's 863 variables sit behind one heading instead of 863 stacked cards.

The disclosure markers are drawn with CSS borders rather than a glyph. They were briefly a CSS
escape written into a non-raw Python string, where Python read `` as an **octal** escape and
emitted a NAK control character followed by the text "be" -- browsers drew tofu. The source looked
correct; only the rendered output was corrupt, so grepping the source for a control character found
nothing. Borders need no glyph, no font coverage and no escaping.

**Batch and catalogue.** Several records render in one run — pass multiple paths, or a directory
(its `*.json` minus the generated `*Schema.json` / `bblock.json`). With more than one record `-o` is
a directory. `--index PATH` additionally writes a catalogue page of cards linking each rendered
record with its name, identifier and profile badges, using relative hrefs when the pages sit beside
the index.

**Remote `@context` is fetched** (cached per run, `--offline` to skip) so a record whose context is
a bare URL still gets working CURIE links. A failed fetch is a stderr warning, not an error: the
page renders with unexpandable CURIEs as text.

**Nested unknown properties are marked in place** — a `not in profile` badge on the row. The claim
is deliberately weak: *no declared profile mentions this property name anywhere*. A stronger
per-`@type` check ("is this property allowed on a node of this type") was built and **withdrawn**,
because it cannot be derived from these schemas: CDIF modules are property bundles and only
`cdifCore` pins the root `@type`, so `cdifDiscovery`'s `schema:temporalCoverage` is never associated
with `schema:Dataset` in any single module — type-to-property association only becomes true once a
profile composes them, which `build_tabs` already does at the root. Measured across the profile
examples the per-type version flagged ~22% of nodes (310 of 1386) on valid content; the weak check
flags 6%, and spot-checking those found real defects rather than noise — `cdi:relatedLink`,
`cdi:linkRelationship`, `cdi:name`, `cdi:displayLabel`, `cdi:physicalDataType` where `cdif:` is
meant, and `cdi:intendedDataType` for `cdi:hasIntendedDataType`. These pass JSON Schema because
those levels are not sealed, so the badge catches a class of error validation does not.

**Known limits:** a record with no recognised `conformsTo` falls back to the Core profile, so a
building-block *fragment* renders as Core + Additional rather than failing. `cdifDataStructure`
declares no root properties — a structure attaches via `cdif:isStructuredBy` on a distribution, so
its tab explains that and the structure itself renders under the tab owning `schema:distribution`.

## cdif_viewer_app.py

A pick-and-render app for `cdif_record_to_html.py`. Renders whichever record you drop on the page,
choose with the file dialog, open by URL, or pick from the sample gallery. Rendering is the
renderer's own — this adds only the picker, so the two cannot drift.

Standard library only: no Flask, nothing to install.

**Three ways in.** A dropped or chosen file is read locally by the browser with `FileReader` and
POSTed as text, so there is no multipart parsing and the file itself never leaves the machine. A
**URL** is fetched by the *server*, and may be a JSON-LD record or an HTML page carrying an
embedded `application/ld+json` record whose `@type` is one of the root types `cdifCore` allows.
The **gallery** offers sixteen samples in three groups — profile examples from this repo, converter
output from `CDIF/validation`, and records harvested from live repositories via the `doc-*` repos
(branch `main` — since the 2026-09-10 release, `main` is the current release and the
`reviewRevision202606` branches were renamed `archive202609`; any gallery URL still naming
the old branch needs updating) — the remote ones fetched through the same path a pasted URL
takes.

**URL fetching is guarded**, because the server will fetch on a visitor's behalf: scheme allowlist,
DNS resolution with private / loopback / link-local / reserved addresses refused, a 20-second
timeout and a 32 MB cap.

**Deployment.** `render.yaml` runs it on Render as the service `cdif-record-viewer`, from
`requirements-viewer.txt` — **PyYAML and `pyshacl`**, because the viewer does validate: `validate`
defaults to True in the app and `--no-validate` turns it off. (This paragraph said "PyYAML only —
the viewer neither validates nor needs pyshacl" until 2026-11-06, which had stopped being true.)
`HOST`/`PORT` come from the environment, and the `buildFilter` names eight specific paths rather
than whole trees: the two viewer Python files, `_sources/profiles/**`, `_sources/xasProperties/**`,
`_sources/jsonforms/profiles/**`, every `_sources/**/*.shacl`, `requirements-viewer.txt` and
`render.yaml`. It has to be that narrow because CI auto-commits to `main` several times a day;
measured 2026-11-06, the last six of those touched only `build/` and matched nothing in the filter.
Bound to a non-loopback host the picker drops the "nothing leaves your machine" wording, which
would be untrue there.

**Page chrome.** `site_header(home_url=None)` renders the CDIF bar: the logo on the left links to
the handbook, and a **Home** link appears at the right end only when `home_url` is given.
`render_html` and `render_part_page` take it and pass it through; the app supplies `/` for served
pages and the picker gets none, being home itself. The CLI leaves it unset on purpose — a
hardcoded `/` inside a standalone file resolves against whatever later serves that file, which is
a filesystem root or somebody else's site.

**Large records.** A property with more than 100 items moves to its own companion page, paginated
at 100 per page, leaving a preview and a link in place. The MICS record — 1793 variables with a
physical mapping each — went from a 15 MB page to 1.8 MB. In-record anchors resolve to the right
companion page.

**Usage:**
```bash
python tools/cdif_viewer_app.py                  # opens the picker in your browser
python tools/cdif_viewer_app.py --port 8800      # a busy port falls back to a free one
python tools/cdif_viewer_app.py --no-browser
python tools/cdif_viewer_app.py --fetch-context  # allow remote @context fetches (off by default)
```

**CLI options:** `--port` (default 8765, falls back to any free port if taken), `--host` (default
`127.0.0.1`; `HOST`/`PORT` env vars override, for hosting), `--no-browser`, `--fetch-context`,
`--profile-dir` (repeatable — point it at another repo's `_sources` to resolve that repo's profiles
too, e.g. geochem's `ada:`/`geochem` URIs).

A malformed record is reported in the page rather than killing the server: non-JSON gives 400 with
the parse error, a non-object gives 400, a render failure gives 500 with the exception, and a body
over 32 MB gives 413. Each successful render logs one line with the count of declared and
unrecognised conformance URIs.

## audit_bb_descriptions.py

Checks each block's `description.md` against the schema it describes. Nothing did this before
2026-11-18, which is how `cdifValueDomain`'s Notes section came to say "this BB does not yet
expose a description pointer; add `cdif:isDescribedBy` if/when needed" while the schema had
carried `cdi:isDescribedBy` for a month, with the property absent from its table as well.

```bash
python tools/audit_bb_descriptions.py --self-test       # run FIRST: proves each check fires
python tools/audit_bb_descriptions.py                   # 7 checks, table to stdout
python tools/audit_bb_descriptions.py -o findings.json  # each finding carries an empty "fix"
python tools/audit_bb_descriptions.py -b cdifValueDomain -c dead-link
python tools/audit_bb_descriptions.py --include-omissions   # advisory, see below
```

Checks: `unknown-in-block` / `unknown-in-repo` (a backticked `prefix:name` the block, or the
repo, does not declare), `table-phantom`, `dead-link` (**case-sensitive** — a mis-cased link
resolves on Windows and 404s on Pages), `archived-target`, `stale-absence`, and
`table-omission`.

**`table-omission` is off by default and that is deliberate.** A property table here is usually
SELECTIVE rather than exhaustive — `niaidDataset`'s documents the portal's additions,
`niaidCreativeWork`'s the four `nde:` terms — so treating one as a complete enumeration reported
23 non-defects on the first run. No reliable signal separates "this table is the block's shape"
from "these are the extras", so the caller opts in.

**`unknown-in-block` is a triage aid, not a defect list.** A description legitimately names
properties defined in sibling blocks — `cdifTextMapping` explaining `cdif:hasPhysicalMapping`,
`niaidDefinedTerm` listing the properties whose items carry an annotation. Expect a majority of
these to be correct cross-references. `unknown-in-repo` and `dead-link` are the high-signal ones.

As with `audit_ig_consistency.py`: **a finding means the prose and the schema disagree, not which
one is wrong.** Three of the first batch were fixed on the *schema* side's behalf by flagging
rather than editing — `skosConcept` describes `skos:altLabel`, `skos:hiddenLabel` and
`skos:example`, which `skosConceptScheme` defines and it does not, and deleting those lines would
have hidden a likely schema gap.

## audit_building_blocks.py

Comprehensive audit tool for any OGC Building Block repository. Scans a `_sources/` directory and runs 6 checks on each building block:

1. **File completeness** — required files (schema.yaml, bblock.json), optional files (description.md, context.jsonld, rules.shacl), examples, generated files
2. **schema.yaml vs *Schema.json** — structural consistency (ignoring expected $ref extension diffs)
3. **resolvedSchema.json freshness** — re-resolves and compares property keys
4. **Example validation** — validates example*.json against resolved schema (prefers existing resolvedSchema.json)
5. **SHACL completeness** — checks for NodeShape/PropertyShape definitions, property coverage
6. **Example coverage** — identifies schema properties not exercised by any example

**Usage:**
```bash
# Audit current repo
python tools/audit_building_blocks.py

# Audit another repo
python tools/audit_building_blocks.py /path/to/geochemBuildingBlocks/_sources

# Filter and verbose
python tools/audit_building_blocks.py --filter cdifCore -v

# JSON report
python tools/audit_building_blocks.py --json -o report.json
```

**Requirements:** `pyyaml`, `jsonschema`. Imports `tools/resolve_schema.py`'s `resolve_structured` for re-resolution checks.

## audit_shacl_coverage.py

Compares schema.yaml properties against rules.shacl shapes for all building blocks. Reports missing shapes, severity mismatches, and extra SHACL shapes. Processes leaf BBs first (no external `$ref`), then composites, then profiles.

```bash
# Default: show required/anyOf gaps and severity mismatches
python tools/audit_shacl_coverage.py

# Verbose: also show optional property gaps and extra SHACL shapes
python tools/audit_shacl_coverage.py --verbose
```

**Known limitations:** The SHACL parser is regex-based and produces false positives for:
- Named property references (`cdifd:nameProperty` etc.) — can't follow the reference
- `sh:or` constructs (anyOf patterns for person/org/definedTerm)
- Nested property shapes within NodeShapes

Always manually verify MISSING_REQUIRED findings before acting on them.

**Requirements:** `pyyaml`

## generate_property_tree2.py

Generates `propertyTree_2` worksheets from resolved JSON Schemas. Walks the fully-resolved schema tree and produces a spreadsheet showing the complete property hierarchy following the CDIF property-tree convention.

**Worksheet layout:** Columns alternate between property and options. Column A holds the root object type (e.g., `schema:Dataset`, `skos:ConceptScheme`). Subsequent columns alternate property (odd) and options (even).

**Suffix conventions:**
| Suffix | Meaning |
|--------|---------|
| `-- string` | Literal string value |
| `-- string(uri)` | String with URI format |
| `-- string(date)` | String with date format |
| `-- boolean` / `-- number` | Literal boolean or number |
| `-- object reference` | JSON-LD `{@id: ...}` reference |
| `-- object` | Nested object (options column shows `@type` contains constraint) |
| `-- CHOICE` | `anyOf` with mixed types |
| `[brackets]` | Array cardinality (0..* or 1..*) |

**Recursion handling:** Types are expanded once per branch; revisiting a `@type` value in the same lineage stops expansion. Maximum nesting depth is 6 levels.

**Conditional rules:** properties declared in the `then` / `else` of an `allOf` member are
shown, merged with the unconditional ones. Where they sit beside a union, as
`schema:distribution` does in the composite profiles, each goes to the arm that already
declares it, otherwise to the first object arm (the data download). A union arm's own
`if` / `then` is read the same way (`nde:citedBy` in `cdifNIAID`), and a union nested inside an
object arm is split into its arms when one of them declares a property the outer object lacks
(the ODRL target and party unions; also `cdif:statistics`, which showed only
`object reference`). All since 2026-11-28; until then the sheets concerned omitted these
properties. To check a sheet, compare the property names the schema declares with the labels in
the sheet, matching both `name -- type` and `name (contains ...)`: a row count does not show a
missing property, and matching only the first form reports ones that are there.

**Usage:**
```bash
# Every profile block under _sources/profiles/ (both families), 15 as of 2026-11-25
python tools/generate_property_tree2.py --profile all

# One block, named by its directory — module or composite
python tools/generate_property_tree2.py --profile CoreDiscovery
python tools/generate_property_tree2.py --profile cdifCore

# A schema outside the tree, into a named workbook (release repos)
python tools/generate_property_tree2.py \
    --schema ../profile-core/cdifCoreStructuredSchema.json \
    --xlsx   ../profile-core/cdifCoreStructuredSchema_properties.xlsx
```

`--profile` takes a **profile block directory name**, or `all`. The targets are discovered
by scanning for `resolvedSchema.json` under *both* `cdifProfile/` and
`cdifCompositeProfile/`, not hardcoded: as of 2026-11-25 that is the 9 modules and the 6
composites. Until 2026-11-25 only `cdifCompositeProfile/` was walked, which left the three
module workbooks that already existed (`cdifCore`, `cdifDataDescription`,
`cdifProvenance`) outside the target list. An unrecognised name lists what is available.
The old `codelist` / `discovery` / `datadescription` aliases are gone — they named
directories (`BasicDiscovery`, `BasicDataDescription`,
`profiles/archive/CDIFCodelistProfile`) that two reorgs renamed away, which left the tool
exiting `FileNotFoundError` from 2026-05-28 until 2026-11-12.

`--schema` / `--xlsx` must be given together and bypass the tree walk entirely. This is how
the **release repos** get their spreadsheets: a release repo's `*StructuredSchema.json` is a
copy of a block's `resolvedSchema.json` taken at release time and **may lag mBB** — 11 to 26
differing lines across the 14 targets on 2026-11-25 — so generating from mBB's current schema
would describe properties that repo does not publish.

The workbook is located by globbing `*_properties.xlsx` in the block's directory rather than
assuming `<dirname>_properties.xlsx`, because the names in the tree do not follow that
pattern (`CDIFDiscovery_properties.xlsx`, `CDIFDataDescriptionProfile_properties.xlsx`). Two
matches in one directory is an error rather than a guess. The glob also excludes any
hand-maintained workbook whose name does not end `_properties.xlsx`; the three that did sit beside
these (`cdifCorePropertiesBrief.xlsx` and the two `*_schema_summary.xlsx`) were moved to
`archive/profiles/` on 2026-11-25, since no tool generated or read them. For an
existing workbook, `propertyTree_2` is replaced and every other sheet preserved; where none
exists, one is created as `<dirname>_properties.xlsx`.

Every run also writes a **`notes` sheet**: the source schema, the commit that last changed it
*in the repository holding it*, that repo's HEAD, the generator commit, the row count and the
suffix legend. For a release repo the recorded commit is the **release** commit, not mBB's —
citing mBB's HEAD there would be false provenance for a file mBB did not emit.

It also **flags every sheet the run did not write**, since those carry no provenance of their own
and nothing regenerates them: a sheet named exactly `propertyTree` as stale output of the retired
v1 generator (`archive/add_property_tree.py`), and any other as hand-maintained with its schema
vintage unrecorded. The section is omitted where there is nothing to flag, which is why the 14
release workbooks — two generated sheets and nothing else — are unaffected by it. 60 sheets are
flagged across the five mBB workbooks that have any (2026-11-25); the flag is a statement that
the sheet is unverified, **not** a claim that it is wrong.

**This writes committed `.xlsx` files**, so commit those artifacts separately from any code
change. Note what the write does *not* preserve: the whole workbook is round-tripped through
openpyxl, so content openpyxl does not model is lost from every sheet. Cell values survive
(measured: 60 of 60 hand-curated sheets identical), but **floating shapes do not** — a
drawing on the replaced sheet is deleted, and one on an untouched sheet survives with only
its first text run. Check `xl/drawings/`, `xl/media/` and `xl/charts/` in the zip before
pointing this at a workbook someone has formatted.

**Resolution.** The walker resolves three shapes that it used to abandon, all added 2026-11-12:

| Helper | Shape | Why it is needed |
|---|---|---|
| `deref()` | `{"$ref": "#/$defs/X"}` | `resolve_schema.py` resolves external refs into `$defs` and leaves internal ones, so a composite's resolved schema is full of them. No `type`, so they classified as `unknown`. |
| `expand_union()` | `anyOf` nested inside `anyOf` | the shared `$defs` nest — `cdifConceptOrTermOrString` wraps `cdifConceptOrTerm`'s union. Members are deduplicated, since flattening surfaces the same arm twice. |
| `merge_allof()` | a bare `allOf` | 18 properties across the six composites are an `allOf` of object members plus constraint-only members. **Display merge only** — first keyword wins, unions are never intersected; `resolve_schema.py` owns real composition. |
| `resolve_node()` | `properties` with no `type` | added 2026-11-25. `merge_allof` and `merge_refinement` already default such a node to an object; one reaching neither kept no type, and `emit_property` dispatches on `type == "object"`, so it fell to the bare-name fallback with children unexpanded. `cdifAccess` is a refinement module built this way: **6 → 148 rows**. |
| `collect_root_properties()` | root `if`/`then`/`else`/`anyOf`/`oneOf` | added 2026-11-25. Walking root `allOf` alone is sufficient for a **composite** only because `deep_merge` always lands a module's slice there. `cdifDataStructure` has root `if`/`then`/`else` and no `allOf`: **3 → 2034 rows**. |
| `contains_pin()` | `contains.properties.@id.const` | added 2026-11-25. The sealed-reference pin — the catalog record's `schema:additionalType` requires `dcat:CatalogRecord` this way, and only `contains.const` was read, so the pin appeared nowhere. |
| `type_option_label()` | an `enum` on a typed object's `@type` | added 2026-11-25. A typed object's `@type` is never a property row (the pin goes in the parent's options column and `@type` is dropped from the children), so an enum there had nowhere to appear. `Organization` permitted nine subtypes besides the pinned one until 2026-12-16, when its enum was removed and any token may sit beside `schema:Organization`; `xasCore`'s root `@type` is the remaining case. |

All six composites now generate with **0 `unknown` cells**. `schema:identifier` matches the
committed expansion exactly; the one delta is `schema:propertyID` rendering as a CHOICE, which is
a real schema change since May rather than a regression.

**The row counts are much larger now (2081–5244 against the committed 981) and that is expected.**
Judge the output by its duplication profile, not its total: the *committed* sheets are already
**78% identical rows** (981 rows, 213 distinct), because the tool re-expands shared shapes at every
use site down to `MAX_DEPTH`. Fresh output is 87–88% — the same character, larger because the
schema grew over 804 commits and the walker now reaches shapes it previously gave up on. Lower
`MAX_DEPTH` if a smaller sheet is wanted; that is a presentation choice, not a correctness one.

**Requirements:** `openpyxl`, `pyyaml`

## sync_resolve_schema.py

Syncs shared tool scripts (`resolve_schema.py`, `regenerate_schema_json.py`) from this canonical repo to all domain building block repositories (ddeBuildingBlocks, geochemBuildingBlocks, ecrrBuildingBlocks).

**Usage:**
```bash
# Dry-run (show what would be copied)
python tools/sync_resolve_schema.py

# Actually copy the files
python tools/sync_resolve_schema.py --apply
```

Looks for sibling repos relative to this repo's parent directory. **Note:** this does NOT touch the published CDIF release profile repos (below) — it only distributes tool scripts to the usgin/dde/ecrr/geochem BB repos.

## Release profile repos & sync (downstream)

The **published release repos** (GitHub org `Cross-Domain-Interoperability-Framework`) consume this one. As of the 2026-05 reorg they split into **profile (module) repos** (`profile-*`) and **composite-profile repos** (`doc-*`), each sourced from a profile under `_sources/profiles/`:

| release repo | mbb source profile |
|---|---|
| `profile-core` | `cdifProfile/cdifCore` |
| `profile-discovery` | `cdifProfile/cdifDiscovery` |
| `profile-datadescription` | `cdifProfile/cdifDataDescription` |
| `profile-datastructure` | `cdifProfile/cdifDataStructure` |
| `profile-provenance` | `cdifProfile/cdifProvenance` |
| `profile-manifest` | `cdifProfile/cdifManifest` |
| `profile-codelist` | `cdifProfile/cdifCodelist` |
| `profile-conceptscheme` | `cdifProfile/cdifConceptScheme` |
| `doc-corediscovery` | `cdifCompositeProfile/CoreDiscovery` |
| `doc-discoverydatadescription` | `cdifCompositeProfile/DiscoveryDataDescription` |
| `doc-discoverydatadescriptionstructure` | `cdifCompositeProfile/DiscoveryDataDescriptionStructure` |
| `XAS-CDIF/release` | `cdifCompositeProfile/xasDocument` |

`XAS-CDIF` is the twelfth target and the odd one: it lives in the `smrgeoinfo` org, its
publishable artifacts sit under `release/` rather than at the repo root, and its examples are named
`.jsonld` where mBB uses `.json`. It was absent from `tools/sync_release_repos.py` until 2026-09-08
and was being copied by hand — the first tuple field is joined onto `CDIF_ROOT`, so naming the
subdirectory there is the whole of the path handling, and an `EXAMPLE_RENAMES` map carries the one
per-file extension difference (`CDIFXASDocumentImplementationGuide.md` cites
`example_dds_framed.jsonld` as the profile-canonical reference, so that name is load-bearing).
`tools/sync_release_repos.py --check` now reports 12.

**The published schema carries a root `$id`; mBB's does not (since 2026-11-29).** For the repos in
`SCHEMA_IDS` (the seven 2.0 modules and `profile-niaid`), the sync inserts
`"$id": "https://w3id.org/cdif/<profile>/<version>/schema"` after `"$schema"` in the copy it writes,
so the release file differs from `resolvedSchema.json` by that one line, and `--check` compares
against the stamped text, not the raw file. An entry is allowed only where that w3id URL redirects
to the repo's own published file, so the `$id` is also its fetch address; that is why the doc-*
composites (no conformance URI), `profile-provenance` and `profile-access` (no `/schema` rule yet)
and `XAS-CDIF` (`xasCore/1.2/schema` resolves to the `xasCore` source) have none. **When a
profile version changes, change its `SCHEMA_IDS` entry and its w3id rule together.** Adding the
`$id` is safe only while no resolved schema has a `$ref` outside its own document (checked: none
does), because `$id` sets the base URI relative references resolve against.

**Release model (from v1.1.0, 2026-09-10).** `main` in each release repo is the **current
release**; GitHub Pages serves it, so the published URLs always show the newest release. New
work goes on an `updates` branch and reaches `main` by pull request — `main` is protected
(PR required, admins included), so the merge *is* the release, and Pages republishes at merge
time, before the tag exists. Each release is tagged `v1.1.n` (annotated) with a GitHub Release.
The old `reviewRevision202606` branches are retained as `archive202609`.

`.github/workflows/check-release-drift.yml` compares mBB against each release repo's **`updates`**
branch (since 2026-10-26), because that is where `sync_release_repos.py` lands. Against `main` it was
red on every run between releases (2026-09-11 to 2026-10-26) while `updates` matched exactly, so it
could not show a missed sync. To preview what a release would carry, dispatch it with
`release_branch: main` (and `--ref` the branch you are on: `gh workflow run` defaults to `main`).

Two consequences worth holding onto:

**Implementation guides drift from the schemas they describe, and nothing used to notice.**
Each release repo ships a `*ImplementationGuide.md` documenting properties as
`**Cardinality:** / **Content:** / **Description:**` bullets. `tools/generate_ig_draft.py`
wrote those guides once, from a resolved schema; every one has been hand-edited since and no
tool has connected them back. Measured 2026-09-24 across the 12 guides: 58 properties
documented that the profile schema does not declare, 35 cardinality claims the schema
contradicts, and 120 depth divergences (the same property documented at very different length
in two guides, or a Cardinality bullet with no Description at all).

**Those 213 are now 0** (2026-09-27), worked through in three annotate-and-implement rounds.
The process, which is the reusable part:

```bash
python tools/audit_ig_consistency.py -o ig_audit.json   # findings, each with an empty "fix"
#   ... a reviewer writes into the "fix" field of the rows they have decided ...
#   ... the fixes are implemented in the guides and/or the source schemas ...
python tools/audit_ig_consistency.py -o ig_audit.json   # re-run: annotations CARRY FORWARD
```

A re-run preserves whatever is in `fix`, matched on `(check, guide, property)` and deliberately
**not** on `line` — line numbers move as soon as anything above them is edited, so matching on
them would drop every annotation in a guide after the first edit. The run reports how many
fixes carried and how many no longer have a finding; the second number is the useful one, since
a fix without a finding has either been implemented or gone stale. `ig_audit.json` and
`ig_audit.md` are gitignored (as is `ig_audit.*.json`, for an archived annotated copy).

Direction is not inferable. A mismatch says the guide and the schema disagree, not which is
wrong: of the cardinality findings settled in that pass, `DimensionComponent`'s
`cdif:isDefinedByRepresentedVariable` and `cdifEnumerationDomain`'s `cdif:references` were both fixed on
the **schema** side, and `cdif:name` on `cdifDescriptorVariable` gained a `required` entry
because `minItems: 1` had been mistaken for requiredness — it constrains an array's length if
present, not its presence.

`tools/audit_ig_consistency.py` detects all three; it never rewrites a guide. Run
`--self-test` first — it proves each check still rejects a case it must, because a check that
has stopped matching reports zero findings and looks exactly like a clean run. Four traps are
baked into its own history and covered by that fixture:

- A branch may carry `required` with **no `properties` of its own** — `cdifCore`'s real
  required list lives in `allOf[1]` exactly that way. Keying requiredness off `properties`
  makes every such requirement invisible.
- `anyOf: [{required: [license]}, {required: [conditionsOfAccess]}]` is a **choice**: neither
  is required on its own. Counting both as mandatory turns every choice group into a phantom
  finding.
- But `anyOf: [inline class, sealed {@id} reference]` is a **content alternative**, not a
  choice — the inline branch's `required` is the class's real contract. Treating it as
  conditional makes every class behind the idiom (GeoCoordinates, the DDI-CDI components)
  look like it requires nothing.
- A property required in one branch of a subclass union is genuinely required *for that
  subclass*, and the guides document per class. So only a property required **nowhere**
  contradicts a Required claim.

Four more were found on 2026-09-26/27, each of which had been giving confidently wrong answers,
and each now has a self-test case that fails without its fix:

- **A guide is judged against its COMPOSITE, not its module.** A release guide describes a
  conforming record, and `profile-datastructure` documents the catalog record because a reader of
  that profile needs it — but `schema:about`, `schema:sdDatePublished` and
  `schema:encodingFormat` come from `cdifCore` and `dataDownload`. Measured: a record whose
  catalog record omits `schema:about` **fails the composite and passes the module**. Each module
  now resolves against the narrowest composite containing it, mapped from the composites' own
  `allOf` so it cannot go stale. Narrowest keeps it honest the other way: `cdifDataDescription`
  is not in `CoreDiscovery`, so one of its properties documented in `profile-core` is still
  reported.
- **`contains` was never walked**, and it appears in 76 of the register's schema files — every
  `@type` token check is one. It hid because a *root* schema's `$defs` are enumerated directly,
  so anything reachable only through `contains` was still indexed while that file was the root
  and vanished the moment it became a `$ref` target. Composite resolution alone therefore made
  `cdi:isStructuredBy` look *not* required, inverting the finding it was meant to clear. Walked
  conditionally, like an `anyOf` branch.
- **Block line numbers are recorded by `parse_blocks`, never recovered by re-scanning.**
  `read_guide` used to re-run `HEADING_RE` over the raw text, which has no fence tracking, so one
  `#` comment inside a code fence in `CDIFDiscoveryImplementationGuide.md` shifted all 23 property
  blocks below it onto the **previous** heading. The wrong line still landed on *a* heading, so
  nothing in the output revealed it; it misplaced three rounds of guide edits.
- **A correctly-stated choice is not a flat Required.** `states_choice` accepts
  `"Choice-at least one of a, b is required"`, which contains the word "required" and used to trip
  `states_required` — so correcting a guide swapped one finding for another instead of clearing it.

Two tolerances were added deliberately, and both are guarded. `DIVERGENCE_ACCEPTED` records the
property names a reviewer has looked at and judged correctly context-dependent (`schema:name`,
`schema:identifier`, `schema:propertyID`, `skos:definition`, and `cdif:references`, which is two
properties sharing one name). A shared opening of
`DIVERGENCE_PREFIX_MIN` (60) normalised characters counts as agreement, because `result`,
`spatialCoverage` and `variableMeasured` stayed flagged after every guide carried the agreed
text — the document-level guides continue into a profile-comparison table and
physical-realization detail, and the only other way to clear them was to delete that.

Since the divergence check now reports nothing on the register — the same output a broken check
produces — `--self-test` disables both tolerances and asserts it still fires (it reports 9), and
fails if a name in the accepted list stops being documented in two guides.

It deliberately does not check the free-text `**Content:**` bullet: the guides use a prose
vocabulary ("string, object reference, or DefinedTerm") that does not map onto JSON Schema
types without a translation table, and a check that guesses reports noise, not defects.

No CI workflow runs it yet, but the blocker is gone: the register reports **0 findings** as of
2026-09-27, so a `--strict` gate would pass today and would catch the next guide edit that
contradicts a schema. Worth wiring. Note the tool reads the 12 release-repo guides from sibling
checkouts under `CDIF/`, so a CI job has to clone them — that, not the finding count, is what
remains in the way.

- `sync_release_repos.py --apply` writes into whatever branch the local clone has checked
  out. The clones are on `updates`; check before syncing, or a sync lands on the wrong branch.
- `w3id.org/cdif/<profile>/<version>/*` points at Pages **only while that version is current**.
  When a newer minor ships, the outgoing version's rules must be repointed to its release tag,
  or the URI silently serves the newer spec. Repoint to the **last** patch tag of the outgoing
  series, not the first. A patch release needs no `.htaccess` edit: the rules target Pages, and
  Pages serves `main`. Guarded by `validation/tools/check_w3id_redirects.py` and a weekly
  workflow; the checklist is in `w3id.org/ids/cdif/CLAUDE.md`.
- The CDIF book (`CDIF/cdifbook`) links release artifacts **by tag**, so each patch release
  leaves those links a version behind — and a stale tag serves a plausible page for a
  superseded release rather than a 404. The same checker scans the book's sources and reports
  `STALE` / `MIXED`; sweep the links to the new tag as part of the release.

`profile-provenance` is deliberately outside all of this — still in review, no `v1.1.0`, still
on `reviewRevision202606` with Pages sourced from it.

(Pre-2026-05 there were only 4 repos — `core`/`discovery`/`datadescription`/`codelist` — renamed + expanded in the reorg. `profile-discovery`, `profile-datadescription`, and `doc-discoverydatadescriptionstructure` are newly created and not yet populated.) Each holds `*StructuredSchema.json`, `*Rules.shacl`, `*ImplementationGuide.md` (+`.docx`), `*-frame.jsonld`, `examples/`, and a `FrameAndValidate.py`. The sync from this repo is **manual** (there is no automation for it):

- **StructuredSchema** ← `python tools/resolve_schema.py <Profile> --structured -o <release>/<file>StructuredSchema.json`. The `<Profile>` is the source dir name from the table above (e.g. `CoreDiscovery`, `DiscoveryDataDescription`, `cdifCore`, `cdifManifest`); for a bare module schema use `--file _sources/profiles/cdifProfile/<module>/schema.yaml`. The `-o` is required (otherwise it prints to stdout).
- **SHACL** — `coreRules.shacl` is a byte-copy of `cdifCore/rules.shacl`; the profile `*Rules.shacl` are **merged** from the ~15 composing BB `rules.shacl` (no merge script lives in those repos). Only re-sync when a `rules.shacl` actually changed.
- **Implementation guides** — hand-maintained `.md`; regenerate `.docx` with `pandoc <md> --reference-doc=<copy of prior .docx> -o <docx>`.
- **Examples** — validate with `python FrameAndValidate.py <ex> --validate --schema <S> --frame <F>` (frames the JSON-LD, array-wraps its `ARRAY_PROPERTIES`, then validates). Open-world, so unknown props pass.

Conventions that bit us (keep examples + schema consistent): `schema:contentSize` is a **string**, and is also the file size on an archive part (`cdifManifest`'s `schema:size` QuantitativeValue was replaced by it on 2026-11-30, review F1); `cdif:fileSize`/`fileSizeUofM` are **removed**; a WebAPI action result is the **actionResult** BB (`name`/`description`/`encodingFormat`/`conformsTo`, no `contentUrl`/`contentSize`); a **labeledLink** may include `dcat:Relationship` in `@type` but is not required to (that co-type was mandatory on the former `cdifReference` block until 2026-09-08, alongside labeledLink's `schema:CreativeWork`, which made it unsatisfiable for an ordinary labeled link — the very form `schema:license` recommends; `cdifReference` was folded into `labeledLink` on 2026-09-23, since it added only `dcat:hadRole` and `dcterms:relation`, both optional); codelist `@context` is an **object**, `skos:notation` is a single **string** required on every `CdifCodelistConcept` (do not array-wrap it). The May/June 2026 re-sync lived on a `reviewRevision202606` branch in each repo; on
2026-09-10 that was merged to `main`, tagged `v1.1.0`, and the branch renamed
`archive202609`. New work goes on `updates` and reaches `main` by PR — see the release-repo
table above. `profile-provenance` is the exception: still in review, still on the old branch.

## generate_pv_comparison.py

Generates a Word document (`PropertyValue_Comparison.docx`) comparing `schema:PropertyValue` implementations across building blocks. Shows how different BBs use PropertyValue as a property type, with a comparison table.

**Usage:**
```bash
python tools/generate_pv_comparison.py
```

**Requirements:** `python-docx`

## Verification

```bash
# Verify all schemas resolve without errors
python tools/resolve_schema.py --all --flatten-allof

# Verify all examples validate against their schemas
python tools/validate_examples.py --verbose

# Full audit
python tools/audit_building_blocks.py -v
```

## License

This material is based upon work supported by the National Science Foundation (NSF) under awards 2012893, 2012748, and 2012593.
