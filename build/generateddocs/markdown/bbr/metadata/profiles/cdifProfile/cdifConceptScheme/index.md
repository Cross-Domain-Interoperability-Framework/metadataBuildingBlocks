
# CDIF Concept Scheme (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifConceptScheme` *v0.1*

Profile module for SKOS concept schemes used as controlled vocabularies in CDIF metadata. A self-contained SKOS concept scheme schema (inlines the SKOS Concept and language-tagged-value definitions); reserved for concept-scheme-specific extensions and conformance rules.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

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

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Concept Scheme
description: Profile module for SKOS concept schemes used as controlled vocabularies
  in CDIF metadata. A self-contained schema that declares the scheme and its concepts.
type: object
properties:
  '@context':
    description: JSON-LD context (an object) declaring the skos namespace prefix and
      any additional prefixes used in concept URIs.
    type: object
    properties:
      schema:
        const: http://schema.org/
      dcterms:
        const: http://purl.org/dc/terms/
      dcat:
        const: http://www.w3.org/ns/dcat#
      prov:
        const: http://www.w3.org/ns/prov#
      spdx:
        const: http://spdx.org/rdf/terms#
      skos:
        const: http://www.w3.org/2004/02/skos/core#
      time:
        const: http://www.w3.org/2006/time#
      xsd:
        const: http://www.w3.org/2001/XMLSchema#
      rdf:
        const: http://www.w3.org/1999/02/22-rdf-syntax-ns#
      odrl:
        const: http://www.w3.org/ns/odrl/2/
      dqv:
        const: http://www.w3.org/ns/dqv#
      geosparql:
        const: http://www.opengis.net/ont/geosparql#
      sf:
        const: http://www.opengis.net/ont/sf#
      cdi:
        const: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
      cdif:
        const: https://w3id.org/cdif/
      wd:
        const: https://www.wikidata.org/entity/
    required:
    - skos
  '@id':
    type: string
    description: URI identifier for this concept scheme.
  '@type':
    type: array
    items:
      type: string
    contains:
      const: skos:ConceptScheme
    minItems: 1
  skos:prefLabel:
    description: Preferred lexical label for the concept scheme. A single string,
      a single language-tagged value, or an array of language-tagged values. Each
      language should appear at most once.
    anyOf:
    - type: string
    - $ref: '#/$defs/LanguageTaggedValue'
    - type: array
      items:
        $ref: '#/$defs/LanguageTaggedValue'
  skos:altLabel:
    description: Alternative lexical labels (acronyms, abbreviations, spelling variants).
    $ref: '#/$defs/LangStringOrString'
  skos:definition:
    description: Formal explanation of the meaning or purpose of this concept scheme.
    $ref: '#/$defs/LangStringOrString'
  skos:notation:
    description: Classification code or notation for this concept scheme. One value
      or an array.
    anyOf:
    - type: string
    - type: array
      items:
        type: string
  skos:note:
    description: General note about the concept scheme.
    $ref: '#/$defs/LangStringOrString'
  skos:hasTopConcept:
    description: Top-level concepts in this scheme. Each is an embedded skos:Concept,
      never an @id reference, because the scheme document lists its concepts here
      rather than in a @graph. One concept or an array.
    anyOf:
    - $ref: '#/$defs/cdifConcept'
    - type: array
      minItems: 1
      items:
        $ref: '#/$defs/cdifConcept'
  schema:version:
    description: Version identifier for the concept scheme.
    type:
    - string
    - number
  schema:url:
    type: string
    format: uri
    pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
    description: Web location of a page describing the concept scheme.
  schema:creator:
    description: Author or originator of the vocabulary. An array of agents, also
      for one agent; where the order of authors matters, a JSON-LD @list object holding
      the agents (a plain array is unordered in RDF). The same two forms as cdifCore,
      so the module composes with it.
    anyOf:
    - type: array
      minItems: 1
      items:
        $ref: '#/$defs/creatorAgent'
    - type: object
      properties:
        '@list':
          type: array
          minItems: 1
          items:
            $ref: '#/$defs/creatorAgent'
      required:
      - '@list'
      additionalProperties: false
  schema:license:
    description: License for the concept scheme. An array; each item a string, an
      @id reference or a labeled link (as on a Dataset).
    type: array
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
  schema:conditionsOfAccess:
    description: Access conditions for the concept scheme. An array; each item a text
      statement, an @id reference or a labeled link (as on a Dataset).
    type: array
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
  schema:subjectOf:
    description: Catalog record describing this concept scheme as CDIF-conformant
      metadata. Optional; cdifCore requires it of a CDIF resource document. Where
      given, it must declare conformance to the cdifConceptScheme profile via dcterms:conformsTo
      and be typed as schema:Dataset with schema:additionalType including dcat:CatalogRecord.
    type: object
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:Dataset
        not:
          contains:
            enum:
            - dcat:CatalogRecord
            - http://www.w3.org/ns/dcat#CatalogRecord
        minItems: 1
      schema:additionalType:
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        contains:
          type: object
          additionalProperties: false
          required:
          - '@id'
          properties:
            '@id':
              const: dcat:CatalogRecord
        minItems: 1
      dcterms:conformsTo:
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        contains:
          type: object
          required:
          - '@id'
          additionalProperties: false
          properties:
            '@id':
              const: https://w3id.org/cdif/conceptscheme/2.0
        minItems: 1
      '@id':
        type: string
        description: Identifier for the catalog record.
      schema:about:
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    required:
    - '@type'
    - schema:additionalType
    - dcterms:conformsTo
required:
- '@type'
- skos:prefLabel
- skos:definition
- skos:hasTopConcept
$defs:
  cdifConcept:
    type: object
    properties:
      '@context':
        description: JSON-LD context (an object) declaring the skos namespace prefix.
        type: object
        properties:
          skos:
            const: http://www.w3.org/2004/02/skos/core#
        required:
        - skos
      '@id':
        type: string
        description: URI identifier for this concept.
      '@type':
        type: array
        items:
          type: string
        contains:
          const: skos:Concept
        minItems: 1
      skos:prefLabel:
        description: Preferred lexical label for this concept. A single string, a
          single language-tagged value, or an array of language-tagged values. Each
          language should appear at most once.
        anyOf:
        - type: string
        - $ref: '#/$defs/LanguageTaggedValue'
        - type: array
          items:
            $ref: '#/$defs/LanguageTaggedValue'
      skos:altLabel:
        description: Alternative lexical labels (acronyms, abbreviations, spelling
          variants).
        $ref: '#/$defs/LangStringOrString'
      skos:notation:
        description: Classification code(s) for this concept within a scheme.
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      skos:definition:
        description: Formal explanation of the meaning of this concept.
        $ref: '#/$defs/LangStringOrString'
      skos:note:
        description: General note about this concept.
        $ref: '#/$defs/LangStringOrString'
      skos:inScheme:
        description: Concept scheme(s) this concept belongs to.
        anyOf:
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        - type: array
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      skos:topConceptOf:
        description: Concept scheme(s) for which this is a top concept, by @id.
        anyOf:
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        - type: array
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      skos:broader:
        description: Broader (parent) concepts in the hierarchy. Items are inline
          concept objects or @id references. One value or an array.
        anyOf:
        - $ref: '#/$defs/ConceptRef'
        - $ref: '#/$defs/cdifConcept'
        - type: array
          items:
            anyOf:
            - $ref: '#/$defs/ConceptRef'
            - $ref: '#/$defs/cdifConcept'
      skos:narrower:
        description: Narrower (child) concepts in the hierarchy. Items are inline
          concept objects or @id references. One value or an array.
        anyOf:
        - $ref: '#/$defs/ConceptRef'
        - $ref: '#/$defs/cdifConcept'
        - type: array
          items:
            anyOf:
            - $ref: '#/$defs/ConceptRef'
            - $ref: '#/$defs/cdifConcept'
    required:
    - '@type'
    - skos:prefLabel
    - skos:definition
    - skos:inScheme
  ConceptRef:
    description: Reference (by URI) to a skos:Concept defined elsewhere. Used inside
      skos:broader / skos:narrower as the @id-reference alternative to an inline Concept.
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
  LanguageTaggedValue:
    type: object
    description: An RDF literal value with a language tag, serialized as a JSON-LD
      value object. Inlined from skosConcept (the resolver does not preserve cross-file
      '#/$defs/...' fragment refs).
    properties:
      '@value':
        type: string
        description: The text content.
      '@language':
        type: string
        description: BCP 47 language tag (e.g. en, en-GB, zh-Hant-TW).
        pattern: ^[A-Za-z]{2,3}(-[A-Za-z0-9]{1,8})*$
    required:
    - '@value'
    - '@language'
    additionalProperties: false
  LangStringOrString:
    description: Text, plain or language-tagged. One value, or an array of values
      (for example one per language).
    anyOf:
    - type: string
    - $ref: '#/$defs/LanguageTaggedValue'
    - type: array
      items:
        anyOf:
        - type: string
        - $ref: '#/$defs/LanguageTaggedValue'
  creatorAgent:
    description: One creator, a Person, an Organization or an @id reference.
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/person/schema.yaml
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifConceptScheme
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifConceptScheme/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifConceptScheme/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifConceptScheme/context.jsonld)

## Sources

* [W3C SKOS](https://www.w3.org/TR/skos-reference/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifConceptScheme`

