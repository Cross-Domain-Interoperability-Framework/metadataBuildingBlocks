
# CDIF Data Description (Schema)

`cdif.bbr.metadata.cdifDataType.cdifTabularData` *v0.1*

metadata to document physical data structure, mapping DDI/CDI instance variable to implementation  in a particualr serializtion. This extension plugs into the description of a particular file in a distribution, e.g. schema:DataDownload. Defines properties: @type, cdi:arrayBase, cdi:commentPrefix, cdi:delimiter, cdi:hasHeader, cdi:headerRowCount, cdi:isDelimited, cdi:isFixedWidth, cdi:lineTerminator, cdi:quoteCharacter, cdi:skipBlankRows, cdi:skipDataColumns, cdi:skipInitialSpace, cdi:skipRows, cdi:escapeCharacter, cdi:headerIsCaseSensitive, cdi:treatConsecutiveDelimitersAsOne, cdi:tableDirection, cdi:textDirection, cdi:trim, cdif:hasPhysicalMapping, countRows, countColumns. Uses building blocks: cdifTabularTextDataSet (layout properties, by allOf), cdifPhysicalMapping (cdifDataType).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Data structure description

Describes tabular/structured data files. Typed as `cdi:PhysicalDataSet` and `ada:tabularData`. Supports DDI-CDI WideDataStructure for column layout description, spatial registration, and various analytical technique-specific component types, hierarchical datastructures like JSON, and multidimensional data array structures serialized in data cube format like hdf5 or netCDF.

## Examples

### Minimal Tabular Data
Bare cdi:TabularTextDataSet + schema:Dataset typing with cdi:isDelimited
(the oneOf branch requires either isDelimited or isFixedWidth = true).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdi:isDelimited": true,
  "cdi:delimiter": ",",
  "cdi:hasHeader": true,
  "cdi:headerRowCount": 1,
  "cdi:commentPrefix": "#",
  "cdi:skipBlankRows": false,
  "cdi:skipInitialSpace": true,
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"}
      ],
      "schema:name": "countRows",
      "schema:value": 1500
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"}
      ],
      "schema:name": "countColumns",
      "schema:value": 5
    }
  ],
  "cdif:hasPhysicalMapping": [
    {
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "cdif:index": 1,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdi:isDelimited": true,
  "cdi:delimiter": ",",
  "cdi:hasHeader": true,
  "cdi:headerRowCount": 1,
  "cdi:commentPrefix": "#",
  "cdi:skipBlankRows": false,
  "cdi:skipInitialSpace": true,
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"
        }
      ],
      "schema:name": "countRows",
      "schema:value": 1500
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"
        }
      ],
      "schema:name": "countColumns",
      "schema:value": 5
    }
  ],
  "cdif:hasPhysicalMapping": [
    {
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "cdif:index": 1,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdi:TabularTextDataSet,
        schema1:Dataset ;
    cdi:commentPrefix "#" ;
    cdi:delimiter "," ;
    cdi:hasHeader true ;
    cdi:headerRowCount 1 ;
    cdi:isDelimited true ;
    cdi:skipBlankRows false ;
    cdi:skipInitialSpace true ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "countColumns" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
            schema1:value 5 ],
        [ a schema1:PropertyValue ;
            schema1:name "countRows" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
            schema1:value 1500 ] ;
    cdif:hasPhysicalMapping [ cdif:formats_InstanceVariable ex:var-station-id ;
            cdif:index 0 ;
            cdif:physicalDataType "String" ],
        [ cdif:format "float64" ;
            cdif:formats_InstanceVariable ex:var-temperature ;
            cdif:index 1 ;
            cdif:physicalDataType "Numeric" ] .


```


### Complete Tabular Data
Delimited tabular dataset exercising every CSVW dialect property
(delimiter, quote/escape, header, lineTerminators, skipBlankRows/
skipColumns/skipRows, table/text direction, trim), plus arrayBase,
headerIsCaseSensitive, treatConsecutiveDelimitersAsOne, the row and column
counts as DDI Discovery-identified schema:additionalProperty entries,
and three physical-mapping entries.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdi:isDelimited": true,
  "cdi:isFixedWidth": false,
  "cdi:arrayBase": 1,
  "cdi:delimiter": ",",
  "cdi:quoteCharacter": "\"",
  "cdi:escapeCharacter": "\"",
  "cdi:hasHeader": true,
  "cdi:headerRowCount": 1,
  "cdi:commentPrefix": "#",
  "cdi:lineTerminator": [
    "CRLF"
  ],
  "cdi:skipBlankRows": false,
  "cdi:skipDataColumns": 0,
  "cdi:skipInitialSpace": true,
  "cdi:skipRows": 0,
  "cdi:headerIsCaseSensitive": false,
  "cdi:treatConsecutiveDelimitersAsOne": false,
  "cdi:tableDirection": "Ltr",
  "cdi:textDirection": "Inherit",
  "cdi:trim": "Both",
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"}
      ],
      "schema:name": "countRows",
      "schema:value": 1500
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"}
      ],
      "schema:name": "countColumns",
      "schema:value": 3
    }
  ],
  "cdif:hasPhysicalMapping": [
    {
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdi:length": 16,
      "cdi:isRequired": true,
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "cdif:index": 1,
      "cdif:format": "YYYY-MM-DD",
      "cdif:physicalDataType": "Date",
      "cdi:nullSequence": "NA",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-date"
      }
    },
    {
      "cdif:index": 2,
      "cdif:format": "#,##0.00",
      "cdif:physicalDataType": "Numeric",
      "cdi:length": 12,
      "cdi:scale": 1,
      "cdi:decimalPositions": 2,
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdi:isDelimited": true,
  "cdi:isFixedWidth": false,
  "cdi:arrayBase": 1,
  "cdi:delimiter": ",",
  "cdi:quoteCharacter": "\"",
  "cdi:escapeCharacter": "\"",
  "cdi:hasHeader": true,
  "cdi:headerRowCount": 1,
  "cdi:commentPrefix": "#",
  "cdi:lineTerminator": [
    "CRLF"
  ],
  "cdi:skipBlankRows": false,
  "cdi:skipDataColumns": 0,
  "cdi:skipInitialSpace": true,
  "cdi:skipRows": 0,
  "cdi:headerIsCaseSensitive": false,
  "cdi:treatConsecutiveDelimitersAsOne": false,
  "cdi:tableDirection": "Ltr",
  "cdi:textDirection": "Inherit",
  "cdi:trim": "Both",
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"
        }
      ],
      "schema:name": "countRows",
      "schema:value": 1500
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"
        }
      ],
      "schema:name": "countColumns",
      "schema:value": 3
    }
  ],
  "cdif:hasPhysicalMapping": [
    {
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdi:length": 16,
      "cdi:isRequired": true,
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "cdif:index": 1,
      "cdif:format": "YYYY-MM-DD",
      "cdif:physicalDataType": "Date",
      "cdi:nullSequence": "NA",
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-date"
      }
    },
    {
      "cdif:index": 2,
      "cdif:format": "#,##0.00",
      "cdif:physicalDataType": "Numeric",
      "cdi:length": 12,
      "cdi:scale": 1,
      "cdi:decimalPositions": 2,
      "cdif:formats_InstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdi:TabularTextDataSet,
        schema1:Dataset ;
    cdi:arrayBase 1 ;
    cdi:commentPrefix "#" ;
    cdi:delimiter "," ;
    cdi:escapeCharacter "\"" ;
    cdi:hasHeader true ;
    cdi:headerIsCaseSensitive false ;
    cdi:headerRowCount 1 ;
    cdi:isDelimited true ;
    cdi:isFixedWidth false ;
    cdi:lineTerminator "CRLF" ;
    cdi:quoteCharacter "\"" ;
    cdi:skipBlankRows false ;
    cdi:skipDataColumns 0 ;
    cdi:skipInitialSpace true ;
    cdi:skipRows 0 ;
    cdi:tableDirection "Ltr" ;
    cdi:textDirection "Inherit" ;
    cdi:treatConsecutiveDelimitersAsOne false ;
    cdi:trim "Both" ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "countRows" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
            schema1:value 1500 ],
        [ a schema1:PropertyValue ;
            schema1:name "countColumns" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
            schema1:value 3 ] ;
    cdif:hasPhysicalMapping [ cdi:isRequired true ;
            cdi:length 16 ;
            cdif:formats_InstanceVariable ex:var-station-id ;
            cdif:index 0 ;
            cdif:physicalDataType "String" ],
        [ cdi:nullSequence "NA" ;
            cdif:format "YYYY-MM-DD" ;
            cdif:formats_InstanceVariable ex:var-date ;
            cdif:index 1 ;
            cdif:physicalDataType "Date" ],
        [ cdi:decimalPositions 2 ;
            cdi:length 12 ;
            cdi:scale 1 ;
            cdif:format "#,##0.00" ;
            cdif:formats_InstanceVariable ex:var-temperature ;
            cdif:index 2 ;
            cdif:physicalDataType "Numeric" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
title: Tabular Data Type
description: Tabular data type aligned with CDIF 2026 schema using DDI-CDI and CSVW
  properties. Typed as cdi:TabularTextDataSet. The layout properties (delimiter, header,
  quoting, skips, directions, trim, ...) are cdifTabularTextDataSet's, composed by
  allOf; this block adds the @type, the per-field mappings, the row/column counts
  and the delimited-xor-fixed-width rule.
allOf:
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularTextDataSet/schema.yaml
properties:
  '@type':
    type: array
    items:
      type: string
    minItems: 2
    contains:
      const: cdi:TabularTextDataSet
  cdif:hasPhysicalMapping:
    type: array
    description: Links variables to their physical representation in this dataset.
      An item typed cdif:TextMapping or cdif:LocatorMapping is also held to that specialization
      (review K2, 2026-12-01); before, only the base was applied and a TextMapping's
      own properties went unchecked.
    items:
      allOf:
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/schema.yaml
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
  schema:additionalProperty:
    description: Soft-typed extension properties. The row and column counts live here
      rather than as bare properties, so that each carries a schema:propertyID identifying
      the concept it quantifies - DDI Discovery caseQuantity for the row count and
      variableQuantity for the column count. As bare unprefixed `countRows`/`countColumns`
      they were the only two properties on this class with no namespace and no definition,
      so nothing said what they meant or tied them to a vocabulary.
    type: array
    items:
      $ref: '#/$defs/AdditionalProperty'
    x-jsonld-id: http://schema.org/additionalProperty
oneOf:
- properties:
    cdi:isDelimited:
      const: true
      x-jsonld-id: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/isDelimited
    cdi:isFixedWidth:
      const: false
      x-jsonld-id: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/isFixedWidth
  required:
  - cdi:isDelimited
- properties:
    cdi:isDelimited:
      const: false
      x-jsonld-id: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/isDelimited
    cdi:isFixedWidth:
      const: true
      x-jsonld-id: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/isFixedWidth
  required:
  - cdi:isFixedWidth
required:
- '@type'
- cdif:hasPhysicalMapping
$defs:
  AdditionalProperty:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/additionalProperty/schema.yaml
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  schema: http://schema.org/
  ada: https://ada.astromat.org/metadata/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifTabularData
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ada": "https://ada.astromat.org/metadata/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "nxs": "https://manual.nexusformat.org/classes/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/context.jsonld)

## Sources

* [ADA Metadata Schema v3](https://github.com/amds-ldeo/metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifTabularData`

