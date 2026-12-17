
# CDIF PhysicalMapping bulding block (Schema)

`cdif.bbr.metadata.cdifDataType.cdifPhysicalMapping` *v0.1*

Base physical mapping: metadata to document the physical serialization of a variable in a data structure. Defines properties: cdif:index, cdif:format, cdif:physicalDataType, cdif:numberPattern, cdif:nullSequence, cdif:defaultValue, cdif:scale, cdif:decimalPositions, cdif:minimumLength, cdif:maximumLength, cdif:isRequired, cdif:formatsInstanceVariable. Text-format specifics (cdif:length and number separators) are in cdifTextMapping; structured-document location is in cdifLocatorMapping.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Physical mapping

Describes how one variable is physically represented in a dataset. A mapping is an item of `cdif:hasPhysicalMapping` on a distribution, and names its variable with `cdif:formatsInstanceVariable`, a reference to an item of `schema:variableMeasured`. It is typed `cdif:PhysicalMapping`, or with one of the specializations that compose this block: `cdif:TextMapping` (cdifTextMapping), which must carry `cdif:index`, and `cdif:LocatorMapping` (cdifLocatorMapping), which must carry `cdif:locator`. The base properties give the field's position (`cdif:index`), format, physical data type, number pattern, null sequence, default value, scale, decimal positions and length limits.

## Examples

### Minimal Physical Mapping
Date column mapping with index, format, physical data type, null sequence,
isRequired flag, and a single formatsInstanceVariable reference.
#### json
```json
{
    "@context": {
        "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
        "cdif": "https://w3id.org/cdif/",
        "ex": "https://example.org/"
    },
    "@type": ["cdif:PhysicalMapping"],
    "cdif:index": 0,
    "cdif:format": "YYYY-MM-DD",
    "cdif:physicalDataType": "Date",
    "cdif:nullSequence": "NA",
    "cdif:isRequired": true,
    "cdif:formatsInstanceVariable": {
        "@id": "ex:var-collection-date"
    }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/context.jsonld",
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdif:PhysicalMapping"
  ],
  "cdif:index": 0,
  "cdif:format": "YYYY-MM-DD",
  "cdif:physicalDataType": "Date",
  "cdif:nullSequence": "NA",
  "cdif:isRequired": true,
  "cdif:formatsInstanceVariable": {
    "@id": "ex:var-collection-date"
  }
}
```

#### ttl
```ttl
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdif:PhysicalMapping ;
    cdif:format "YYYY-MM-DD" ;
    cdif:formatsInstanceVariable ex:var-collection-date ;
    cdif:index 0 ;
    cdif:isRequired true ;
    cdif:nullSequence "NA" ;
    cdif:physicalDataType "Date" .


```


### Complete Physical Mapping
Numeric column mapping exercising every CSVW-aligned property: index,
format, physicalDataType, length (with min/max), scale, decimalPositions,
nullSequence, defaultValue, isRequired, and formatsInstanceVariable.
#### json
```json
{
  "@context": {
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": ["cdif:TextMapping"],
  "cdif:index": 3,
  "cdif:format": "#,##0.00",
  "cdif:physicalDataType": "Numeric",
  "cdif:length": 12,
  "cdif:minimumLength": 1,
  "cdif:maximumLength": 12,
  "cdif:scale": 1,
  "cdif:decimalPositions": 2,
  "cdif:nullSequence": "NA",
  "cdif:defaultValue": "",
  "cdif:isRequired": true,
  "cdif:formatsInstanceVariable": {
    "@id": "ex:var-temperature"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/context.jsonld",
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdif:TextMapping"
  ],
  "cdif:index": 3,
  "cdif:format": "#,##0.00",
  "cdif:physicalDataType": "Numeric",
  "cdif:length": 12,
  "cdif:minimumLength": 1,
  "cdif:maximumLength": 12,
  "cdif:scale": 1,
  "cdif:decimalPositions": 2,
  "cdif:nullSequence": "NA",
  "cdif:defaultValue": "",
  "cdif:isRequired": true,
  "cdif:formatsInstanceVariable": {
    "@id": "ex:var-temperature"
  }
}
```

#### ttl
```ttl
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdif:TextMapping ;
    cdif:decimalPositions 2 ;
    cdif:defaultValue "" ;
    cdif:format "#,##0.00" ;
    cdif:formatsInstanceVariable ex:var-temperature ;
    cdif:index 3 ;
    cdif:isRequired true ;
    cdif:length 12 ;
    cdif:maximumLength 12 ;
    cdif:minimumLength 1 ;
    cdif:nullSequence "NA" ;
    cdif:physicalDataType "Numeric" ;
    cdif:scale 1 .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Physical Mapping Type
description: Defines implementation-specific properties for the representation of
  a variable in a dataset. Aligned with CDIF 2026 schema using DDI-CDI flat per-column
  mapping structure.
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      enum:
      - cdif:PhysicalMapping
      - cdif:TextMapping
      - cdif:LocatorMapping
    minItems: 1
    description: Must include a physical-mapping family type. A plain physical mapping
      uses cdif:PhysicalMapping; the cdifTextMapping / cdifLocatorMapping specializations
      narrow this to cdif:TextMapping / cdif:LocatorMapping respectively (they compose
      this schema via allOf, so the base accepts any of the family rather than requiring
      the cdif:PhysicalMapping token).
  cdif:index:
    type: integer
    minimum: 0
    description: Non-negative integer that orders the fields in the data structure
      (column number).
    x-jsonld-id: https://w3id.org/cdif/index
  cdif:format:
    type: string
    description: A format for number expressed as a string, or date format like YYYY/MM
      or MM-DD-YY.
    x-jsonld-id: https://w3id.org/cdif/format
  cdif:physicalDataType:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: identifier or name for the data type concept.
    x-jsonld-id: https://w3id.org/cdif/physicalDataType
  cdif:numberPattern:
    type: string
    description: Number format pattern for the field (PhysicalMapping.numberPattern).
      Text-format properties (column width, decimal/digit-group separators, display
      label) live on cdifTextMapping.
    x-jsonld-id: https://w3id.org/cdif/numberPattern
  cdif:nullSequence:
    type: string
    description: The value of this property becomes the null annotation for the described
      column.
    x-jsonld-id: https://w3id.org/cdif/nullSequence
  cdif:defaultValue:
    type: string
    description: A default string indicating the value to substitute for an empty
      string.
    x-jsonld-id: https://w3id.org/cdif/defaultValue
  cdif:scale:
    type: integer
    x-jsonld-id: https://w3id.org/cdif/scale
  cdif:decimalPositions:
    type: integer
    x-jsonld-id: https://w3id.org/cdif/decimalPositions
  cdif:minimumLength:
    type: integer
    x-jsonld-id: https://w3id.org/cdif/minimumLength
  cdif:maximumLength:
    type: integer
    x-jsonld-id: https://w3id.org/cdif/maximumLength
  cdif:isRequired:
    type: boolean
    default: false
    x-jsonld-id: https://w3id.org/cdif/isRequired
  cdif:formatsInstanceVariable:
    description: Reference to a variable defined in schema:variableMeasured.
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/formatsInstanceVariable
required:
- '@type'
allOf:
- if:
    required:
    - '@type'
    properties:
      '@type':
        contains:
          const: cdif:TextMapping
  then:
    required:
    - cdif:index
- if:
    required:
    - '@type'
    properties:
      '@type':
        contains:
          const: cdif:LocatorMapping
  then:
    required:
    - cdif:locator
$defs:
  cdifConceptOrTermOrString:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
  cdifConceptOrTerm:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTerm/schema.yaml
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifPhysicalMapping
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "cdif": "https://w3id.org/cdif/",
    "schema": "http://schema.org/",
    "ada": "https://ada.astromat.org/metadata/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifPhysicalMapping`

