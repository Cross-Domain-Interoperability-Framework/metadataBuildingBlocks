
# Simple quality measurement properties (Schema)

`cdif.bbr.metadata.qualityProperties.qualityMeasure` *v0.1*

Schema defining properties for documenting a quality measuremenet associated with a resource. Defines properties: @type, dqv:isMeasurementOf, dqv:value. Uses building blocks: definedTerm (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Quality measure properties

Defines a set of properties for use describing a data quality measurement for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.

A quality measurement pairs the measure that was applied (`dqv:isMeasurementOf`) with the result it produced (`dqv:value`). The measure is one value: a name string, an IRI reference, a `schema:DefinedTerm` or a `skos:Concept` from a quality-measure vocabulary such as ISO 19157. The result (`dqv:value`) is one value: a string, or an IRI reference, a `schema:DefinedTerm` or a `skos:Concept` for a result taken from a vocabulary. It is not a number.

## Examples

### Example quality measure.
Example quality measure
#### json
```json
{
  "@type": [
    "dqv:QualityMeasurement"
  ],
  "dqv:isMeasurementOf": {
    "@type": [
      "schema:DefinedTerm"
    ],
    "schema:name": "Positional Accuracy",
    "schema:identifier": "https://standards.iso.org/iso/19157/qualityMeasure/28",
    "schema:inDefinedTermSet": "https://standards.iso.org/iso/19157",
    "schema:termCode": "DQ_AbsoluteExternalPositionalAccuracy"
  },
  "dqv:value": "Pass"
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/qualityProperties/qualityMeasure/context.jsonld"
  ],
  "@type": [
    "dqv:QualityMeasurement"
  ],
  "dqv:isMeasurementOf": {
    "@type": [
      "schema:DefinedTerm"
    ],
    "schema:name": "Positional Accuracy",
    "schema:identifier": "https://standards.iso.org/iso/19157/qualityMeasure/28",
    "schema:inDefinedTermSet": "https://standards.iso.org/iso/19157",
    "schema:termCode": "DQ_AbsoluteExternalPositionalAccuracy"
  },
  "dqv:value": "Pass"
}
```

#### ttl
```ttl
@prefix ns1: <dqv:> .
@prefix schema1: <http://schema.org/> .

[] a ns1:QualityMeasurement ;
    ns1:isMeasurementOf [ a schema1:DefinedTerm ;
            schema1:identifier "https://standards.iso.org/iso/19157/qualityMeasure/28" ;
            schema1:inDefinedTermSet "https://standards.iso.org/iso/19157" ;
            schema1:name "Positional Accuracy" ;
            schema1:termCode "DQ_AbsoluteExternalPositionalAccuracy" ] ;
    ns1:value "Pass" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: definitions for simple quality measure property
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: dqv:QualityMeasurement
    minItems: 1
  dqv:isMeasurementOf:
    description: 'specify the quality measure that is reported: ONE value -- a name,
      an ID ref, a Defined Term or an inline skos:Concept (the shared cdifConceptOrTermOrString
      union). A quality measurement reports the result of ONE measure, which is what
      pairs it with the single dqv:value below -- two measures in one measurement
      would leave the result ambiguous between them.'
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
  dqv:value:
    description: 'The reported result of the quality measure: a string, or an @id
      reference, a schema:DefinedTerm or an inline skos:Concept for a result taken
      from a vocabulary (the shared cdifConceptOrTermOrString union since 2026-12-14).
      Not a number (review S49). The measure itself is identified in dqv:isMeasurementOf.'
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
required:
- '@type'
- dqv:isMeasurementOf
- dqv:value
x-jsonld-prefixes:
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.qualityProperties.qualityMeasure
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/qualityProperties/qualityMeasure/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/qualityProperties/qualityMeasure/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/qualityProperties/qualityMeasure/context.jsonld)

## Sources

* 

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/qualityProperties/qualityMeasure`

