# Aligning the CDIF metadata building blocks with OGC community blocks

29 December 2026 · Stephen M Richard

## Summary

CDIF can reuse OGC community building blocks at the ontology and SHACL layer. It cannot import their JSON schemas by `$ref`. The community schemas bind plain JSON keys (`used`, `prefLabel`) and CDIF records are JSON-LD with compact-IRI keys (`prov:used`, `skos:prefLabel`), so a `$ref` between the two would check none of a CDIF record’s content. A community schema can still check a CDIF record that is first re-compacted with that schema’s JSON-LD context.

Two trials support this. OGC’s PROV-O shapes passed 16 of the 17 CDIF examples that carry PROV statements. The OGC PROV schema passed 1 of the same 17 examples after re-compaction, and 16 once each node carried one PROV type and an identifier. The failures show what adopting a community model would require of CDIF records.

The proposal has three parts:

- Add an imported model layer beneath CDIF’s existing blocks.
- Declare the profile relationships CDIF already has in practice.
- Offer upstream the blocks where CDIF is ahead: ODRL, DQV and a JSON-LD binding of PROV.

This rests on a review of about 25 of the roughly 160 repositories in [ogcincubator](https://github.com/ogcincubator), read on 29 December 2026.

## Community blocks come in two kinds

Model blocks are reusable from CDIF directly, because they constrain RDF, not a JSON spelling. Schema blocks are reusable only on a record converted to their spelling.

| Kind | Holds | Examples | Reusable from CDIF |
| --- | --- | --- | --- |
| Model block (`itemClass: model`) | An ontology and SHACL shapes, with no JSON shape | `ogc.model.cross-domain.prov`, `ogc.model.cross-domain.prov-strict`, `ogc.model.cross-domain.dcterms`, `ogc.geo.geodcat.dcat` | Yes. Shapes and ontology apply to any RDF graph |
| Schema block (`itemClass: schema`) | A JSON Schema over plain keys, plus a JSON-LD context that maps those keys to a vocabulary | `ogc.ogc-utils.prov-activity`, `ogc.skos.concept`, the ODRL 2.2 policy block | Not by `$ref`, because the keys differ. Yes for a record re-compacted with the block’s context |

The two spellings produce the same RDF after JSON-LD expansion, which is why the RDF layer can be shared directly. The JSON Schema layer can be shared only by converting a record from one spelling to the other.

| Concept | OGC schema block key | CDIF record key |
| --- | --- | --- |
| Node identifier | `id` (PROV, SKOS), `uid` (ODRL) | `@id` |
| Type | `provType`, `skosType`, `type` | `@type` |
| PROV usage | `used` | `prov:used` |
| SKOS preferred label | `prefLabel` | `skos:prefLabel` |

A CDIF schema that referenced `bblocks://ogc.ogc-utils.prov-activity` would constrain `used` and `provType`. No CDIF record carries those keys, and the schema requires two of them, so every record would fail on the missing keys and none of its content would be checked.

CDIF today uses none of the framework’s relationship features:

- All 85 blocks are `itemClass: schema`.
- No `bblock.json` declares `isProfileOf`, `isDescribedBy`, `dependsOn` or `ontology`. The postprocessor derives `dependsOn` from relative `$ref` paths.
- No schema uses a `bblocks://` reference, and the register imports only the default OGC register.

## What each candidate repository offers

The strongest import candidate is the PROV model block in `cross-domain-model`. For ODRL and DQV, reuse would run from CDIF to the community.

| Repository | What it holds | Use for CDIF |
| --- | --- | --- |
| [cross-domain-model](https://github.com/ogcincubator/cross-domain-model) | PROV-O shapes generated from the ontology’s domain and range axioms (status stable), a strict-typing profile, and context-only blocks for schema.org and DCTERMS | Best import candidate |
| [bblock-prov-schema](https://github.com/ogcincubator/bblock-prov-schema) | A plain-key PROV JSON schema at version 0.1, under development, with no SHACL of its own | Not importable by `$ref`. It can check a re-compacted record, as the second trial shows |
| [bblocks-prov-jsonld-alt](https://github.com/ogcincubator/bblocks-prov-jsonld-alt) | Alternative PROV serialisations, each declared a profile of one shared base block | A natural home for CDIF’s compact-IRI PROV binding |
| [geodcat-ogcapi-records](https://github.com/ogcincubator/geodcat-ogcapi-records) | DCAT 3 as an ontology wrapper, DCAT-AP SHACL referenced by URL, and bindings onto OGC API Records GeoJSON | No DCAT JSON schema to reuse. The mappings are useful to the DCAT converter |
| [bblocks-skos](https://github.com/ogcincubator/bblocks-skos) | Plain-key schemas and a few SKOS integrity shapes | Shapes only |
| [usage-licensing](https://github.com/ogcincubator/usage-licensing) | Four ODRL 2.2 schema blocks in a project register, with no SHACL or tests | CDIF’s eight ODRL blocks carry SHACL and negative tests |
| [bblocks-ro-crate](https://github.com/ogcincubator/bblocks-ro-crate) | The RO-Crate context rebuilt from one context-only block per vocabulary | A pattern for assembling CDIF’s published context. It would not replace the per-module prefix pins |
| [dcat-ddi-cdif](https://github.com/ogcincubator/dcat-ddi-cdif) | An unedited template with placeholder text | Nothing yet |
| [bblocks-spec](https://github.com/ogcincubator/bblocks-spec) | Register governance: each block as an ISO 19135 register item. Self-described as design stubs | Not authoring rules. Its semantic JSON Schema profile bears on the `cdif:` ontology |

No general DQV block exists anywhere in the organisation. DQV terms appear only inside project blocks in [bblocks-focal](https://github.com/ogcincubator/bblocks-focal) and [iliad-apis-features](https://github.com/ogcincubator/iliad-apis-features).

## Trial: OGC PROV shapes against CDIF examples

OGC’s base PROV-O shapes pass 16 of the 17 CDIF examples that carry PROV statements. Adding the strict-typing profile raises the violation count from 4 to 13.

The shapes came from `ogc.model.cross-domain.prov` and `ogc.model.cross-domain.prov-strict`. Each CDIF example was parsed as JSON-LD and validated with pyshacl, with PROV-O as the ontology graph. Of CDIF’s 168 examples, 17 carry PROV statements.

| Shapes | Violations | What fails |
| --- | --- | --- |
| Base | 4, all in the `provActivity` example | `prov:startedAtTime` and `prov:endedAtTime` are plain strings, not `xsd:dateTime` (2). A `schema:Person` is the value of `prov:wasAssociatedWith` (1). A `schema:Place` is the value of `prov:atLocation` (1) |
| Base plus strict | 13 | The 4 above. The same Person and Place again under the strict shapes (2). `prov:wasDerivedFrom` targets typed `schema:CreativeWork` and not `prov:Entity` (7) |

Three things follow.

- **Typing.** CDIF types nodes with schema.org classes, and the PROV shapes expect PROV classes. Passing the strict profile needs dual typing, such as `"@type": ["schema:Person", "prov:Agent"]`, or an RDFS entailment step before validation. The OGC block ships that step as a transform.
- **Datatypes.** A CDIF record’s inline context declares prefixes only, so dates reach RDF as plain strings. Community shapes expect `xsd:dateTime`.
- **The pass rate overstates the fit.** Three properties (`prov:wasGeneratedBy`, `prov:used`, `prov:wasDerivedFrom`) account for 35 of the 41 PROV statements in the examples. The base shapes also exempt any value identified by an IRI.

This ran in local pyshacl, not in the OGC postprocessor, so the result needs confirming there.

## Trial: the OGC PROV schema against re-compacted CDIF records

The published OGC PROV schema can check a CDIF record once the record is re-compacted with the OGC context. Rewriting the schema’s keys to compact IRIs is not enough. As re-compacted, 1 of the 17 examples passes, and most rejections concern how nodes are typed and identified.

The schema is four building blocks in [ogcincubator/bblock-prov-schema](https://github.com/ogcincubator/bblock-prov-schema), each at version 0.1 and marked under development. Both tests read the source files from a clone at commit `bebe60b` (30 November 2026). The paths below are relative to that repository.

| Block identifier | Source file | What the trial uses from it |
| --- | --- | --- |
| `ogc.ogc-utils.prov` | `_sources/prov/schema.json` | The root, which accepts an entity, an activity, an agent or an array of them, and the shared reference types such as `objectref` |
| `ogc.ogc-utils.prov-entity` | `_sources/prov-entity/schema.json` | `Entity`, with `provType` fixed to `Entity` and both `id` and `provType` required |
| `ogc.ogc-utils.prov-activity` | `_sources/prov-activity/schema.json` | `Activity`, with `provType` fixed to `Activity` and both `id` and `provType` required |
| `ogc.ogc-utils.prov-agent` | `_sources/prov-agent/schema.json` | `Agent`, with `provType` fixed to `Agent`, `provType` required, and one of `name` or `id` required |

The OGC context is `_sources/prov/context.jsonld`. The schema also references `ogc.ogc-utils.iri-or-curie` and `ogc.ogc-utils.json-link`, which were fetched from the OGC register at `opengeospatial.github.io/bblocks`. A fifth block in the repository, `ogc.ogc-utils.prov-bundled`, collects the definitions into one file and was not used.

### Four routes on one record

The first test used one record, the `provActivity` example, against the `Activity` definition in `ogc.ogc-utils.prov-activity`. It ran in pyld and the Python jsonschema library, with the `bblocks://` references resolved by hand.

| Route | What it converts | Failing paths | What fails |
| --- | --- | --- | --- |
| Schema as published, record unchanged | Nothing | 1 | The required keys `id` and `provType` are missing. No content is checked |
| Schema keys rewritten to compact IRIs | 61 property names, each taken from the `x-jsonld-id` annotation the schema already carries | 14 | Mostly value shape: `{"@id": …}` where the schema expects a string, and an array where it expects one value |
| Record re-compacted with the OGC context | Keys and value shapes | 6 | Model disagreements. Values under three keys are not checked |
| The same, with the OGC context’s type coercions applied on expansion | Keys, value shapes and datatypes | 7 | Model disagreements. Every value is checked |

Four things follow.

- **Compaction converts values as well as keys.** The JSON-LD processor turns `{"@id": x}` into a string, a one-item array into a single value and `prov:Activity` into `Activity`. A key rename leaves all three as CDIF wrote them, so the renamed schema rejects correct CDIF values.
- **A value the context cannot match escapes the schema.** The OGC context declares a datatype for most terms, which JSON-LD calls a type coercion. A value without that datatype keeps its compact-IRI key, and the schema does not constrain that key. CDIF dates are untyped strings, so `prov:startedAtTime` kept its key and a date of “last Tuesday” passed. Copying the context’s 65 coercions onto the `prov:` keys before expansion closes the gap, and the bad date then fails.
- **The remaining failures are model disagreements.** The OGC schema rejects five things in the example: free text in `prov:used`; an inline `schema:Place` at `prov:atLocation`, where it allows only a reference; an agent typed `schema:Person`; an agent named by `schema:name` with no identifier or `rdfs:label`; and an entity carrying two types. With all five changed the record validates.
- **The schema and the shapes disagree about dual typing.** The schema pins `provType` to a single PROV class and carries any further type under a separate property, `prov:type`. Dual typing, as in `["prov:Entity", "schema:CreativeWork"]`, is the simplest way to satisfy the strict shapes in the first trial, and the schema rejects it.

CDIF’s `FrameAndValidate` tool already performs this conversion with CDIF’s own context, so a community-schema check would go there. The OGC framework has a `jsonld-frame` transform type that could express the conversion upstream. Whether the postprocessor validates a transform’s output was not checked.

### All 17 examples

As re-compacted, 1 of the 17 examples passes the schema. Sixteen pass after two further conversions, and those conversions change the record’s RDF.

The fourth route was run on every example that carries PROV statements. A dataset record was checked as an `Entity`, because `prov:wasGeneratedBy` and `prov:wasDerivedFrom` describe an entity. An activity record was checked as an `Activity`. Each nested node was checked against the class the schema names for its property. The 17 records hold 38 such nodes: 23 entities, 14 activities and 1 agent.

| Conversion | Records passing | Findings |
| --- | --- | --- |
| Re-compaction with the context’s coercions (the fourth route) | 1 of 17 | 47 |
| Plus one PROV class per node, with other types moved to `prov:type` | 4 of 17 | 15 |
| Plus an identifier for each unnamed node | 16 of 17 | 2 |

The 47 findings on the re-compacted records fall into six kinds.

| What the schema rejects | Nodes | Records |
| --- | --- | --- |
| No PROV class among the node’s types | 23 | 16 |
| A PROV class with a second type beside it | 9 | 7 |
| An entity or activity with no identifier | 12 | 12 |
| An agent with neither an identifier nor an `rdfs:label` | 1 | 1 |
| Free text where a reference is expected | 1 | 1 |
| An inline description where a reference is expected | 1 | 1 |

Six things follow.

- **Typing accounts for 32 of the 47 findings.** The schema expects `provType` to hold exactly one PROV class on every node it checks, the dataset included. All 15 dataset records fail at the root, where CDIF states `schema:Dataset`. The other nodes with no PROV class are 7 derivation sources typed `schema:CreativeWork` and 1 agent typed `schema:Person`. Eight activities typed `prov:Activity` together with `schema:Action`, and 1 entity, fail for the second type.
- **The schema requires an identifier that CDIF often omits.** Every entity and activity must carry `id`. CDIF describes 7 derivation sources and 5 activities inline with no `@id`. A blank-node label is enough to satisfy the schema.
- **Both gaps close mechanically, but the result is a different graph.** The conversion sets each node’s PROV class from its position, moves its other types to `prov:type` and labels unnamed nodes. A dataset’s `rdf:type schema:Dataset` becomes `prov:type schema:Dataset`, and `rdf:type prov:Entity` is asserted. The schema then judges the converted record, not the record CDIF wrote.
- **`prov:type` is not a PROV-O property.** The schema’s context maps `entityType`, `activityType` and `agentType` to `http://www.w3.org/ns/prov#type`. In the PROV data model `prov:type` is an attribute that gives further typing for any construct, and PROV-O states that `rdf:type` expresses it. The PROV-O ontology file declares no term of that name, so the predicate has no domain, no range and no stated relation to `rdf:type`. A type moved there is no longer a type: a dataset carrying `prov:type schema:Dataset` is not selected by a shape that targets `schema:Dataset`. By contrast, `schema:additionalType`, which CDIF already uses for a second classification, is declared a subproperty of `rdf:type`.
- **Two findings concern content, both in the `provActivity` example.** They are the free text in `prov:used` and the inline `schema:Place` at `prov:atLocation`. The free text is caught only because it contains spaces. The coercion reads a string as a relative IRI, so a one-word value passed as a reference.
- **The schema asks for more than the shapes do.** OGC’s base shapes passed 16 of these 17 records and the schema passes 1. Neither shape set reported a dataset without a PROV type, a second type or a missing identifier. The strict shapes and the schema reject the same 8 nodes for typing: the 7 derivation sources and the agent.

Three checks support the harness. Three of OGC’s own passing test records pass as written and after expansion and re-compaction, and two of its failing records fail. A bad date planted in an activity was reported in all 12 records that describe one, at each stage, and a bad date in an inline derivation source in all 6 records where one was planted. No key kept its compact-IRI form.

This ran in pyld and the Python jsonschema library, not in the OGC postprocessor. Each nested node was validated on its own against its class, because the schema reaches it through a `oneOf` whose failure names no property.

## Proposed restructuring

Add an imported model layer beneath CDIF’s existing blocks, and leave the CDIF JSON Schemas where they are.

```mermaid
flowchart TB
    composites["<b>CDIF composites</b><br/>6 profiles, each an allOf over modules"]
    modules["<b>CDIF modules</b><br/>9 slices such as core, discovery and provenance"]
    bindings["<b>CDIF binding blocks</b><br/>JSON-LD schemas for PROV, SKOS, ODRL, DQV and schema.org"]
    models["<b>Imported community model blocks (new)</b><br/>Ontology and SHACL for PROV-O, DCTERMS, DCAT and SKOS"]
    registers["<b>Community registers</b><br/>ODRL, DQV and the PROV binding<br/>offered upstream"]
    composites -->|"allOf today; add isProfileOf"| modules
    modules -->|"relative $ref, unchanged"| bindings
    bindings -->|"add isDescribedBy"| models
    bindings -->|"publish"| registers
    style models stroke-width:2px
```

*Figure: CDIF blocks would rest on imported community models.*

The three upper layers exist today. Only the bottom layer and the outward link are new.

1. **Import model blocks.** Add the cross-domain-model register to `imports`. Each block in `provProperties` then declares `isDescribedBy` towards `ogc.model.cross-domain.prov`, and the postprocessor inherits its shapes and ontology. DCTERMS, DCAT and the SKOS integrity shapes follow the same route.
2. **Declare the relationships CDIF already has.** A composite is an `allOf` over modules, and `cdifProvActivity` narrows `generatedBy`. Both are profiles in practice, and `isProfileOf` records that without changing a schema.
3. **Publish outward where CDIF is ahead.** Offer the ODRL and DQV blocks to a community register, and the compact-IRI PROV binding to `bblocks-prov-jsonld-alt`. Register CDIF in the OGC meta-register, which has 40 entries and none for CDIF. An alias there lets the domain repositories import CDIF by name, not by absolute URL.
4. **Give the `cdif:` terms an ontology.** The terms are minted and defined nowhere. The `bblocks-spec` semantic JSON Schema profile requires a block to declare an ontology or depend on a block that does.

A community-schema check is a further option, not a fifth step. `FrameAndValidate` could re-compact a record with a community context and validate it against the community schema, which gives a second verdict from a schema CDIF does not maintain. It should wait for the answer to question 2. As CDIF writes them, 1 of the 17 examples passes the PROV schema, and the rest pass only after a conversion that changes their types.

A deeper option is to split the generic bindings (PROV, SKOS, ODRL, DQV and the general schema.org property blocks) into their own register, which the CDIF register would import. Other communities could then reuse them without taking CDIF’s profiles. It changes block URLs that three domain repositories reference, so it should wait until steps 1 to 3 show demand.

## Costs and risks

The largest cost is that imported registers carry no version, so a pin is needed before any CDIF release depends on one.

| Risk | What happens | Mitigation |
| --- | --- | --- |
| No version pin | An imported register serves whatever is on its `master` branch. An upstream edit changes CDIF validation results without a CDIF commit | Reference shapes by commit URL in `shaclShapes`, or vendor them with a lock file |
| Local tools do not see imports | CDIF’s local SHACL validator, the shape bundles emitted for the release repositories, and the domain repositories gather shapes from relative `$ref` paths only | Teach the tools to fetch imported shapes before any release bundle relies on them |
| Type-selected targets | The PROV shapes target every `prov:Activity` in the graph. Domain repositories that build on CDIF would inherit them for nodes CDIF never modelled | Run the import against the domain corpora before adopting it |
| Build-time network dependency | An imported register is fetched during the build, and it may bring its own imports with it | Local URL mappings for offline builds |
| File naming | The framework now treats `shapes.shacl` as canonical and `rules.shacl` as a legacy fallback. CDIF has 69 `rules.shacl` files | No rename until the fallback is at risk |
| Unchecked values after re-compaction | A value that lacks the datatype the community context declares keeps its CDIF key, and the community schema does not check it | Apply the context’s type coercions on expansion, and report any key the conversion left unchanged |
| A community schema judges a converted record | Passing the PROV schema needs each node’s types rewritten and identifiers added. The verdict is then about the converted graph, not the record as CDIF wrote it | Settle the typing convention first (question 2), and report the conversion beside the verdict |

## Open questions and next steps

Eight questions for the OGC building blocks maintainers decide how far the proposal can go.

1. Is `ogc.model.cross-domain.prov` the intended stable import point for PROV, and will registers gain versioned URLs?
2. For schema.org-typed nodes used with PROV, does the community expect dual typing or an entailment step? The PROV schema pins `provType` to one PROV class and carries any other type under `prov:type`, so it rejects dual typing. PROV-O declares no `prov:type` property and expresses that attribute as `rdf:type`, so is `prov:type` the intended predicate?
3. Would a compact-IRI JSON-LD binding of PROV be welcome as a profile in `bblocks-prov-jsonld-alt`, or should it stay in CDIF’s register and link across with `hasFormat`?
4. Is there a planned community home for ODRL and DQV blocks that CDIF’s could move to?
5. What is the intent for the `dcat-ddi-cdif` repository, which is still a template?
6. Under what alias should the CDIF register enter the meta-register?
7. Does the postprocessor validate a transform’s output against the schema of the block it converts to?
8. Does the PROV schema mean to require an identifier on every entity and activity, including one described inline?

Suggested next steps, in order:

- [ ] Pilot the PROV import on a branch: add the register to `imports`, declare `isDescribedBy` on the three `provProperties` blocks, and run the OGC postprocessor
- [ ] Compare the postprocessor’s result with the local trial reported here
- [ ] Run the same shapes over the domain repositories’ examples
- [ ] Decide the typing and datatype approach from questions 1 and 2
- [x] Extend the schema trial from one record to all 17, including PROV statements nested inside a dataset record
- [ ] Add `isProfileOf` to the composites and to `cdifProvActivity`
