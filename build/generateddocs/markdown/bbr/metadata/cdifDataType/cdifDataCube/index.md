
# CDIF Data Cube structure (Schema)

`cdif.bbr.metadata.cdifDataType.cdifDataCube` *v0.1*

metadata to document physical data structure for data cube or hierarchical data. Defines properties: @type, cdif:hasPhysicalMapping. Uses building blocks: cdifPhysicalMapping (cdifDataType).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Data structure description

Describes structured data files-- hierarchical datastructures like JSON, and multidimensional data array structures serialized in data cube format like hdf5 or netCDF. T

## Examples

### Minimal Data Cube
A cdi:StructuredDataSet with the one thing the schema requires besides
its type: a physical mapping, here locating one variable by path.
#### json
```json
{
  "@context": {
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": ["cdi:StructuredDataSet"],
  "cdif:hasPhysicalMapping": [
    {
      "@type": ["cdif:LocatorMapping"],
      "cdif:formatsInstanceVariable": { "@id": "ex:var-temperature" },
      "cdif:locator": "/temperature"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/context.jsonld",
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:StructuredDataSet"
  ],
  "cdif:hasPhysicalMapping": [
    {
      "@type": [
        "cdif:LocatorMapping"
      ],
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-temperature"
      },
      "cdif:locator": "/temperature"
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .

[] a cdi:StructuredDataSet ;
    cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
            cdif:formatsInstanceVariable ex:var-temperature ;
            cdif:locator "/temperature" ] .


```


### Complete Data Cube
Multi-dimensional data cube with cdif:hasPhysicalMapping entries that
use cdif:locator HDF5-style paths for each variable.
#### json
```json
{
    "@context": {
        "schema": "http://schema.org/",
        "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
        "cdif": "https://w3id.org/cdif/",
        "ex": "https://example.org/"
    },
    "@type": ["cdi:StructuredDataSet"],
    "cdif:hasPhysicalMapping": [
        {
            "@type": ["cdif:LocatorMapping"],
            "cdif:index": 0,
            "cdif:format": "float64",
            "cdif:physicalDataType": "Numeric",
            "cdif:formatsInstanceVariable": {
                "@id": "ex:var-temperature"
            },
            "cdif:locator": "/temperature[*][*]"
        },
        {
            "@type": ["cdif:LocatorMapping"],
            "cdif:index": 1,
            "cdif:format": "float64",
            "cdif:physicalDataType": "Numeric",
            "cdif:formatsInstanceVariable": {
                "@id": "ex:var-pressure"
            },
            "cdif:locator": "/pressure[*][*]"
        }
    ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:StructuredDataSet"
  ],
  "cdif:hasPhysicalMapping": [
    {
      "@type": [
        "cdif:LocatorMapping"
      ],
      "cdif:index": 0,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-temperature"
      },
      "cdif:locator": "/temperature[*][*]"
    },
    {
      "@type": [
        "cdif:LocatorMapping"
      ],
      "cdif:index": 1,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-pressure"
      },
      "cdif:locator": "/pressure[*][*]"
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdi:StructuredDataSet ;
    cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
            cdif:format "float64" ;
            cdif:formatsInstanceVariable ex:var-pressure ;
            cdif:index 1 ;
            cdif:locator "/pressure[*][*]" ;
            cdif:physicalDataType "Numeric" ],
        [ a cdif:LocatorMapping ;
            cdif:format "float64" ;
            cdif:formatsInstanceVariable ex:var-temperature ;
            cdif:index 0 ;
            cdif:locator "/temperature[*][*]" ;
            cdif:physicalDataType "Numeric" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Data Cube Type
description: Multi-dimensional data cube structure using DDI-CDI. Typed as cdi:StructuredDataSet
  per CDIF 2026 alignment.
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: cdi:StructuredDataSet
  cdif:hasPhysicalMapping:
    type: array
    minItems: 1
    description: Links variables to their physical representation in this dataset.
      Required, with at least one mapping.
    items:
      allOf:
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/schema.yaml
      - type: object
        properties:
          cdif:locator:
            type: string
            description: String that can be used by software to locate values of the
              variable in this physical dataset (DDI-CDI LocatorMapping.locator).
            x-jsonld-id: https://w3id.org/cdif/locator
      - if:
          required:
          - '@type'
          properties:
            '@type':
              contains:
                const: cdif:TextMapping
        then:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTextMapping/schema.yaml
      - if:
          required:
          - '@type'
          properties:
            '@type':
              contains:
                const: cdif:LocatorMapping
        then:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifLocatorMapping/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/hasPhysicalMapping
required:
- '@type'
- cdif:hasPhysicalMapping
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifDataCube
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/schema.yaml)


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
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifDataCube`

