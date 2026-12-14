# CDIF Concept Scheme

Profile module for SKOS concept schemes used as controlled vocabularies in
CDIF metadata.

## Status

Placeholder. Currently composes `skosConceptScheme` (skosProperties) via
`allOf`; reserved for concept-scheme-specific extensions and conformance
rules.

## cdifCore properties

The properties a concept scheme shares with `cdifCore` are optional in this
module: `schema:url`, `schema:license` or `schema:conditionsOfAccess`, and the
`schema:subjectOf` catalog record, which where given must declare
`https://w3id.org/cdif/conceptscheme/2.0`. A concept scheme published as a CDIF
resource document composes this module with `cdifCore`, which requires them
along with `schema:name`, `schema:identifier` and `schema:dateModified`. For a
standalone concept scheme that leaves one out, `conformance.shacl` reports it at
Info severity: "If the semantic resource is a stand alone object, the cdifCore
properties should be specified".

## Interprofile dependencies

None. Depends only on `skosConceptScheme` (skosProperties, treated as a
data-type-level building block).
