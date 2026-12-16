
# CDIF Codelist (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifCodelist` *v0.1*

A controlled-vocabulary codelist as a skos:ConceptScheme constrained for CDIF use: resolvable @id, @type skos:ConceptScheme, schema:identifier and schema:dateModified, schema:license or schema:conditionsOfAccess, and skos:hasTopConcept whose items are CdifCodelistConcept (each requiring @id, @type skos:Concept, skos:inScheme, skos:prefLabel, skos:notation; hierarchy expressed via paired skos:narrower/skos:broader). Referenced by CDIFCodelistProfile and by cdifEnumerationDomain (cdif:references).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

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

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
title: CDIF Codelist
description: A controlled-vocabulary codelist implemented as a skos:ConceptScheme
  constrained for CDIF use. The scheme must have a resolvable @id and identify its
  top concepts via skos:hasTopConcept; scheme and concepts are typed skos:ConceptScheme
  and skos:Concept. Each concept (CdifCodelistConcept) must have a resolvable @id,
  skos:inScheme, skos:prefLabel, and skos:notation. Hierarchical concepts must declare
  both skos:narrower (for JSON tree traversal) and skos:broader (for upward navigation)
  where hierarchy exists. The properties a codelist shares with cdifCore (schema:identifier,
  schema:dateModified, schema:url, schema:license or schema:conditionsOfAccess, and
  the schema:subjectOf catalog record) are optional here; where given they take precedence
  over the equivalent dcterms properties from the base skos:ConceptScheme. A codelist
  published as a CDIF resource document composes this module with cdifCore, which
  is what requires them.
allOf:
- $ref: '#/$defs/Codelist'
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
$defs:
  Codelist:
    type: object
    properties:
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
      schema:identifier:
        description: Primary identifier for the codelist. May be a string URI or a
          structured PropertyValue.
        anyOf:
        - type: string
        - type: object
          properties:
            '@type':
              type: array
              items:
                type: string
              contains:
                const: schema:PropertyValue
            schema:propertyID:
              anyOf:
              - type: string
              - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
              x-jsonld-id: http://schema.org/propertyID
            schema:value:
              type: string
              x-jsonld-id: http://schema.org/value
            schema:url:
              type: string
              format: uri
              pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
              x-jsonld-id: http://schema.org/url
        x-jsonld-id: http://schema.org/identifier
      schema:dateModified:
        type: string
        description: ISO 8601 date when the codelist was last modified; YYYY, YYYY-MM,
          YYYY-MM-DD, or a date-time such as 2024-05-17T13:45:00Z.
        pattern: ^[0-9]{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12][0-9]|3[01])(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9](\.[0-9]+)?)?(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])?)?)?)?$
        x-jsonld-id: http://schema.org/dateModified
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        description: Web location of a page describing the codelist. Where there is
          none, use the OGC nil URI http://www.opengis.net/def/nil/OGC/0/missing,
          the default.
        default: http://www.opengis.net/def/nil/OGC/0/missing
        x-jsonld-id: http://schema.org/url
      schema:creator:
        description: Author or originator of the vocabulary. An array of agents, also
          for one agent; where the order of authors matters, a JSON-LD @list object
          holding the agents (a plain array is unordered in RDF). The same two forms
          as cdifCore, so the module composes with it; a single agent object was accepted
          until 2026-12-14.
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
        x-jsonld-id: http://schema.org/creator
      schema:license:
        description: License for the codelist. An array; each item a string, an @id
          reference or a labeled link (as on a Dataset).
        type: array
        items:
          anyOf:
          - type: string
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
        x-jsonld-id: http://schema.org/license
      schema:conditionsOfAccess:
        description: Access conditions for the codelist. An array; each item a text
          statement, an @id reference or a labeled link (as on a Dataset).
        type: array
        items:
          anyOf:
          - type: string
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
        x-jsonld-id: http://schema.org/conditionsOfAccess
      skos:prefLabel:
        description: "Preferred lexical label for the concept scheme. Required. A
          single\nstring, a single language-tagged value, or an array of language-tagged\nvalues.\n\n**Uniqueness
          rule.** Each language should appear at most once in the\nset of prefLabel
          values. Two prefLabel values with duplicate `@language`\ntags are non-conformant.
          Consumers may reject or arbitrarily pick one.\n\n**Multilinguality.** For
          codelists intended for multilingual use,\nsupply an array of language-tagged
          values \u2014 one per supported locale.\nWhen a bare string is supplied
          (no `@language` tag), consumers treat\nit as untagged and MAY infer the
          language from the enclosing document's\n`@context` or from `schema:inLanguage`
          on the codelist itself.\n\n**Relationship to skos:altLabel.** Alternate
          labels (acronyms,\nspelling variants, obsolete names) go on `skos:altLabel`,
          NOT on\n`prefLabel`. A concept scheme has exactly one preferred label per\nlanguage.\n"
        anyOf:
        - type: string
        - $ref: '#/$defs/LanguageTaggedValue'
        - type: array
          minItems: 1
          items:
            $ref: '#/$defs/LanguageTaggedValue'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#prefLabel
      skos:altLabel:
        description: Alternative lexical labels (acronyms, abbreviations, spelling
          variants).
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#altLabel
      skos:definition:
        description: Formal explanation of the meaning or purpose of this concept
          scheme.
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#definition
      skos:note:
        description: General note about the concept scheme.
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#note
      skos:hasTopConcept:
        description: Top-level concepts that have no skos:broader in this scheme.
          Required for hierarchical codelists. One concept or an array.
        anyOf:
        - $ref: '#/$defs/CdifCodelistConcept'
        - type: array
          minItems: 1
          items:
            $ref: '#/$defs/CdifCodelistConcept'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#hasTopConcept
      schema:subjectOf:
        description: Catalog record describing this codelist as CDIF-conformant metadata.
          Optional; cdifCore requires it of a CDIF resource document. Where given,
          it must declare conformance to the cdifCodelist profile via dcterms:conformsTo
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
            x-jsonld-id: http://schema.org/additionalType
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
                  const: https://w3id.org/cdif/codelist/2.0
            minItems: 1
            x-jsonld-id: http://purl.org/dc/terms/conformsTo
          '@id':
            type: string
            description: Identifier for the catalog record.
          schema:about:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
            x-jsonld-id: http://schema.org/about
        required:
        - '@type'
        - schema:additionalType
        - dcterms:conformsTo
        x-jsonld-id: http://schema.org/subjectOf
    required:
    - '@id'
    - '@type'
    - skos:prefLabel
    - skos:hasTopConcept
  CdifCodelistConcept:
    description: A SKOS Concept constrained for CDIF codelist use. Must be typed skos:Concept
      and have a resolvable @id, skos:inScheme, skos:notation, and skos:prefLabel.
      Because JSON-LD is an open-world implementation, any other skos properties may
      be included.
    type: object
    properties:
      '@id':
        type: string
        description: Globally unique, resolvable URI for this concept.
      '@type':
        type: array
        items:
          type: string
        contains:
          const: skos:Concept
        minItems: 1
        description: Must include skos:Concept. Required (review G2, 2026-12-01),
          as the scheme's skos:ConceptScheme is; until then an untyped concept validated.
      skos:inScheme:
        description: The concept scheme this concept belongs to. Required for CDIF
          codelist concepts.
        anyOf:
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        - type: array
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#inScheme
      skos:prefLabel:
        description: 'Preferred lexical label for this concept. A single string,

          a single language-tagged value, or an array of language-tagged values.

          Each language should appear at most once.


          **Uniqueness rule.** Each language should appear at most once in the

          set of prefLabel values. Two prefLabel values with duplicate `@language`

          tags are non-conformant. Consumers may reject or arbitrarily pick one.


          **Relationship to skos:altLabel.** Alternate labels (acronyms,

          spelling variants, obsolete names) go on `skos:altLabel`, NOT on

          `prefLabel`. A concept has exactly one preferred label per language.

          '
        anyOf:
        - type: string
        - $ref: '#/$defs/LanguageTaggedValue'
        - type: array
          minItems: 1
          items:
            $ref: '#/$defs/LanguageTaggedValue'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#prefLabel
      skos:notation:
        description: Classification code for this concept within a scheme.
        type: string
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#notation
      skos:altLabel:
        description: Alternative lexical labels (acronyms, abbreviations, spelling
          variants).
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#altLabel
      skos:definition:
        description: Formal definition of this concept. Optional for CDIF codelist
          concepts.
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#definition
      skos:note:
        description: General note about this concept.
        $ref: '#/$defs/LangStringOrString'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#note
      skos:topConceptOf:
        description: Concept scheme(s) for which this is a top concept, by @id.
        anyOf:
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        - type: array
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#topConceptOf
      skos:narrower:
        description: Narrower (child) concepts. If present, each inline concept must
          also declare skos:broader pointing back to the parent concept. Both skos:narrower
          and skos:broader must be explicit in CDIF codelists.
        anyOf:
        - $ref: '#/$defs/CdifNarrowerConcept'
        - type: array
          items:
            $ref: '#/$defs/CdifNarrowerConcept'
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#narrower
      skos:broader:
        description: Broader (parent) concepts. Required on any concept that appears
          as a skos:narrower value of another concept. CDIF requires both directions
          to be explicit for hierarchy traversal.
        anyOf:
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        - type: array
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://www.w3.org/2004/02/skos/core#broader
    required:
    - '@id'
    - '@type'
    - skos:inScheme
    - skos:prefLabel
    - skos:notation
  LanguageTaggedValue:
    type: object
    description: An RDF literal value with a language tag, serialized as a JSON-LD
      value object.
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
  CdifNarrowerConcept:
    description: A skos:narrower value, a reference or an inline concept that declares
      skos:broader.
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    - allOf:
      - $ref: '#/$defs/CdifCodelistConcept'
      - required:
        - skos:broader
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
x-jsonld-prefixes:
  skos: http://www.w3.org/2004/02/skos/core#
  dcterms: http://purl.org/dc/terms/
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifCodelist
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCodelist/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCodelist/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "schema": "http://schema.org/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCodelist/context.jsonld)

## Sources

* [SKOS Reference](https://www.w3.org/TR/skos-reference/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifCodelist`

