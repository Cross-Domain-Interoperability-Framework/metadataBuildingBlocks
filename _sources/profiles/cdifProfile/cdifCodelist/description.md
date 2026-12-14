# CDIF Codelist

A controlled-vocabulary **codelist** modeled as a `skos:ConceptScheme` constrained for CDIF use.

The scheme carries a resolvable `@id`, a `skos:prefLabel`, and identifies its top concepts via `skos:hasTopConcept`. Each member concept is a `CdifCodelistConcept`:

- **Required:** `@id`, `skos:inScheme`, `skos:prefLabel`, `skos:notation`
- **Optional:** `skos:definition` and any other SKOS properties (JSON-LD is open-world)
- **Hierarchy:** where it exists, both `skos:narrower` (for JSON tree traversal) and `skos:broader` (for upward navigation) must be explicit; an inline narrower concept must declare `skos:broader` back to its parent.

The properties a codelist shares with `cdifCore` are optional in this module: `schema:identifier`, `schema:dateModified`, `schema:url`, `schema:license` or `schema:conditionsOfAccess`, and the `schema:subjectOf` catalog record. Where given, they take precedence over the equivalent `dcterms:` properties from the base `skos:ConceptScheme`, and a catalog record must declare `https://w3id.org/cdif/codelist/2.0`. A codelist published as a CDIF resource document composes this module with `cdifCore`, which requires them. For a standalone codelist that leaves one out, `conformance.shacl` reports it at Info severity: "If the semantic resource is a stand alone object, the cdifCore properties should be specified".

## Consumers

- **`CDIFCodelistProfile`** — the codelist profile composes this building block.
- **`cdifEnumerationDomain`** — references a codelist (by value or by `@id`) via `cdif:references` to define the allowed values of an enumerated value domain.
