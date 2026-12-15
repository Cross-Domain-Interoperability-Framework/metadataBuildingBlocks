
# DDI-CDI Represented Variable (Schema)

`cdif.bbr.metadata.cdifDataType.cdifRepresentedVariable` *v0.1*

Conceptual variable with a substantive value domain specified.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### Represented variable with a unit, a definition, and a concept link.
A cdi:RepresentedVariable for systolic blood pressure. cdif:usesConcept
names the concept the variable expresses, by reference to a term defined
in an external vocabulary rather than inline -- the common case, and what
the cdifRepresentedVariable SHACL advisory recommends.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:RepresentedVariable"
  ],
  "@id": "ex:rv/systolicBP",
  "schema:name": "systolic_bp",
  "cdif:simpleUnitOfMeasure": "mmHg",
  "cdif:definition": "Systolic blood pressure of the patient at the time of measurement.",
  "cdif:usesConcept": [
    {
      "@id": "http://loinc.org/rdf/8480-6"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifRepresentedVariable/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:RepresentedVariable"
  ],
  "@id": "ex:rv/systolicBP",
  "schema:name": "systolic_bp",
  "cdif:simpleUnitOfMeasure": "mmHg",
  "cdif:definition": "Systolic blood pressure of the patient at the time of measurement.",
  "cdif:usesConcept": [
    {
      "@id": "http://loinc.org/rdf/8480-6"
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/rv/systolicBP> a cdi:RepresentedVariable ;
    schema1:name "systolic_bp" ;
    cdif:definition "Systolic blood pressure of the patient at the time of measurement." ;
    cdif:simpleUnitOfMeasure "mmHg" ;
    cdif:usesConcept <http://loinc.org/rdf/8480-6> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: DDI-CDI Represented Variable
description: Conceptual variable with a substantive value domain specified.
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: cdi:RepresentedVariable
    minItems: 1
  '@id':
    type: string
    description: Identifier for this RepresentedVariable node
  cdif:describedUnitOfMeasure:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: The unit in which the data values are measured (kg, pound, euro),
      expressed as a value from a controlled system of entries (i.e., QDT). Supports
      the provision of an identifier for the entry in the authoritative source (a
      URI, etc.), and the specific vocabulary.
    x-jsonld-id: https://w3id.org/cdif/describedUnitOfMeasure
  cdif:hasIntendedDataType:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: The data type intended to be used by this variable. Supports the
      optional use of an external controlled vocabulary.
    x-jsonld-id: https://w3id.org/cdif/hasIntendedDataType
  cdif:takesSentinelValuesFrom:
    type: array
    items:
      anyOf:
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifValueDomain/schema.yaml#/$defs/SentinelValueDomain
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    minItems: 1
    description: Sentinel (missing / not-applicable) value domain(s) for this RepresentedVariable
      (RepresentedVariable.takesSentinelValuesFrom).
    x-jsonld-id: https://w3id.org/cdif/takesSentinelValuesFrom
  cdif:takesSubstantiveValuesFrom:
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifValueDomain/schema.yaml#/$defs/SubstantiveValueDomain
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    description: The substantive value domain for this RepresentedVariable - the set
      of valid, meaningful values (RepresentedVariable.takesSubstantiveValuesFrom).
    x-jsonld-id: https://w3id.org/cdif/takesSubstantiveValuesFrom
  cdif:simpleUnitOfMeasure:
    type: string
    description: 'The unit in which the data values are measured (kg, pound, euro),
      expressed as a simple string, in cases where no additional information is available
      (in the legacy system) or needed (as in the case of broad agreement within the
      community of use [i.e., ISO country codes, currencies, etc. in SDMX]). This
      is a RepresentedVariable''s unit property: schema:unitText / schema:unitCode
      belong to variables also typed schema:PropertyValue (review F3).'
    x-jsonld-id: https://w3id.org/cdif/simpleUnitOfMeasure
  cdif:descriptiveText:
    type: string
    description: A short natural language account of the characteristics of the object.
    x-jsonld-id: https://w3id.org/cdif/descriptiveText
  cdif:measures:
    anyOf:
    - $ref: '#/$defs/UnitType'
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/measures
  cdif:unitOfMeasureKind:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: Kind of unit of measure, so that it may be prone to translation to
      equivalent UOMs. Example values include "acceleration," "temperature," "salinity",
      etc. This description exists at the conceptual level, indicating a limitation
      on the type of representations which may be used for the variable as it is made
      more concrete.
    x-jsonld-id: https://w3id.org/cdif/unitOfMeasureKind
  cdif:definition:
    type: string
    description: Natural language statement conveying the meaning of a concept, differentiating
      it from other concepts. Supports the use of multiple languages and structured
      text. May be given together with cdif:externalDefinition (review IG-1.5-rvDefExclusive).
    x-jsonld-id: https://w3id.org/cdif/definition
  cdif:displayLabel:
    type: array
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/skosProperties/skosConcept/schema.yaml#/$defs/LanguageTaggedValue
    minItems: 1
    description: 'A human-readable display label for the object, for when the one
      plain-string schema:name is not enough. Supports the use of multiple languages:
      each label is a plain string or a language-tagged value ({"@value", "@language"},
      accepted since 2026-12-14). Repeat for labels with different content, for example,
      labels with differing length limitations.'
    x-jsonld-id: https://w3id.org/cdif/displayLabel
  cdif:externalDefinition:
    $ref: '#/$defs/Reference'
    description: A reference to an external definition of a concept (that is, a concept
      which is described outside the content of the DDI-CDI metadata description).
      An example is a SKOS concept. The definition property is assumed to duplicate
      the external one referenced if externalDefinition is used. Other corresponding
      properties are assumed to be included unchanged if used.
    x-jsonld-id: https://w3id.org/cdif/externalDefinition
  schema:identifier:
    anyOf:
    - type: string
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
    description: Identifier for objects requiring short- or long-lasting referencing
      and management.
  schema:name:
    type: string
    description: 'Human understandable name (linguistic signifier, word, phrase, or
      mnemonic): one plain string. May follow ISO/IEC 11179-5 naming principles, and
      have context provided to specify usage. Was cdif:name (a string or an array)
      until 2026-12-14; use cdif:displayLabel for further or language-tagged labels.'
  cdif:usesConcept:
    description: 'Specifies the concept(s) that this variable expresses or aligns
      with: a string, an @id reference, a schema:DefinedTerm or an inline skos:Concept,
      as on an InstanceVariable. Until 2026-12-14 a string and a DefinedTerm were
      rejected here.'
    type: array
    items:
      $ref: '#/$defs/cdifConceptOrTermOrString'
    minItems: 1
    x-jsonld-id: https://w3id.org/cdif/usesConcept
required:
- '@type'
$defs:
  cdifConceptOrTermOrString:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
  cdifConceptOrTerm:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTerm/schema.yaml
  Reference:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
  UnitType:
    type: object
    description: Unit type is a type or class of objects of interest (units).
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdi:UnitType
        minItems: 1
      '@id':
        type: string
        description: Identifier for this UnitType node
      cdif:descriptiveText:
        type: string
        description: A short natural language account of the characteristics of the
          object.
        x-jsonld-id: https://w3id.org/cdif/descriptiveText
      cdif:definition:
        type: string
        description: Natural language statement conveying the meaning of a concept,
          differentiating it from other concepts. Supports the use of multiple languages
          and structured text. May be given together with cdif:externalDefinition.
        x-jsonld-id: https://w3id.org/cdif/definition
      cdif:displayLabel:
        type: array
        items:
          anyOf:
          - type: string
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/skosProperties/skosConcept/schema.yaml#/$defs/LanguageTaggedValue
        minItems: 1
        description: 'A human-readable display label for the object, for when the
          one plain-string schema:name is not enough. Supports the use of multiple
          languages: each label is a plain string or a language-tagged value ({"@value",
          "@language"}, accepted since 2026-12-14). Repeat for labels with different
          content, for example, labels with differing length limitations.'
        x-jsonld-id: https://w3id.org/cdif/displayLabel
      cdif:externalDefinition:
        $ref: '#/$defs/Reference'
        description: A reference to an external definition of a concept (that is,
          a concept which is described outside the content of the DDI-CDI metadata
          description). An example is a SKOS concept. The definition property is assumed
          to duplicate the external one referenced if externalDefinition is used.
          Other corresponding properties are assumed to be included unchanged if used.
        x-jsonld-id: https://w3id.org/cdif/externalDefinition
      schema:identifier:
        anyOf:
        - type: string
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
        description: Identifier for objects requiring short- or long-lasting referencing
          and management.
      schema:name:
        type: string
        description: 'Human understandable name (linguistic signifier, word, phrase,
          or mnemonic): one plain string. May follow ISO/IEC 11179-5 naming principles,
          and have context provided to specify usage. Was cdif:name (a string or an
          array) until 2026-12-14; use cdif:displayLabel for further or language-tagged
          labels.'
      cdif:usesConcept:
        description: 'Specifies the concept(s) that this unit type expresses or aligns
          with: a string, an @id reference, a schema:DefinedTerm or an inline skos:Concept.
          Until 2026-12-14 a string and a DefinedTerm were rejected here.'
        type: array
        items:
          $ref: '#/$defs/cdifConceptOrTermOrString'
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/usesConcept
    required:
    - '@type'
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifRepresentedVariable
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-15'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifRepresentedVariable/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifRepresentedVariable/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "cdif": "https://w3id.org/cdif/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifRepresentedVariable/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifRepresentedVariable`

