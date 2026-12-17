# CDIF Concept Scheme

Profile module for SKOS concept schemes used as controlled vocabularies in
CDIF metadata.

## Content

A self-contained schema: the scheme and its concepts are declared in this
module, which does not compose `skosConceptScheme` (skosProperties). The scheme
requires `@type` including `skos:ConceptScheme`, `skos:prefLabel`,
`skos:definition` and `skos:hasTopConcept`, whose concepts are embedded, never
`@id` references. Each concept requires `@type` including `skos:Concept`,
`skos:prefLabel`, `skos:definition` and `skos:inScheme`.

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

None. Depends only on shared building blocks: `objectReference`,
`labeledLink`, `person` and `organization`.
