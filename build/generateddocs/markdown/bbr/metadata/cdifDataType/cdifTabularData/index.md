
# CDIF Data Description (Schema)

`cdif.bbr.metadata.cdifDataType.cdifTabularData` *v0.1*

metadata to document physical data structure, mapping DDI/CDI instance variable to implementation  in a particualr serializtion. This extension plugs into the description of a particular file in a distribution, e.g. schema:DataDownload. Defines properties: @type, cdif:arrayBase, cdif:commentPrefix, cdif:delimiter, cdif:hasHeader, cdif:headerRowCount, cdif:isDelimited, cdif:isFixedWidth, cdif:lineTerminator, cdif:quoteCharacter, cdif:skipBlankRows, cdif:skipDataColumns, cdif:skipInitialSpace, cdif:skipRows, cdif:escapeCharacter, cdif:headerIsCaseSensitive, cdif:treatConsecutiveDelimitersAsOne, cdif:tableDirection, cdif:textDirection, cdif:trim, cdif:hasPhysicalMapping, countRows, countColumns. Uses building blocks: cdifTabularTextDataSet (layout properties, by allOf), cdifPhysicalMapping (cdifDataType).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Tabular data description

Describes a delimited or fixed-width tabular text file. Typed as `cdi:TabularTextDataSet` together with at least one other type. The layout properties (delimiter, header, quoting and so on) and the rule that a file is either delimited or fixed-width are those of cdifTabularTextDataSet, which this block composes. This block adds the required `cdif:hasPhysicalMapping`, linking each variable to its column, and the row and column counts as `schema:additionalProperty` items. cdifManifest uses it to describe a tabular file inside an archive.

## Examples

### Minimal Tabular Data
Bare cdi:TabularTextDataSet + schema:Dataset typing with cdif:isDelimited
(the oneOf branch requires either isDelimited or isFixedWidth = true).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdif:isDelimited": true,
  "cdif:delimiter": ",",
  "cdif:hasHeader": true,
  "cdif:headerRowCount": 1,
  "cdif:commentPrefix": "#",
  "cdif:skipBlankRows": false,
  "cdif:skipInitialSpace": true,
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
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 1,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formatsInstanceVariable": {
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdif:isDelimited": true,
  "cdif:delimiter": ",",
  "cdif:hasHeader": true,
  "cdif:headerRowCount": 1,
  "cdif:commentPrefix": "#",
  "cdif:skipBlankRows": false,
  "cdif:skipInitialSpace": true,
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
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 1,
      "cdif:format": "float64",
      "cdif:physicalDataType": "Numeric",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdi:TabularTextDataSet,
        schema1:Dataset ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "countColumns" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
            schema1:value 5 ],
        [ a schema1:PropertyValue ;
            schema1:name "countRows" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
            schema1:value 1500 ] ;
    cdif:commentPrefix "#" ;
    cdif:delimiter "," ;
    cdif:hasHeader true ;
    cdif:hasPhysicalMapping [ a cdif:TextMapping ;
            cdif:format "float64" ;
            cdif:formatsInstanceVariable ex:var-temperature ;
            cdif:index 1 ;
            cdif:physicalDataType "Numeric" ],
        [ a cdif:TextMapping ;
            cdif:formatsInstanceVariable ex:var-station-id ;
            cdif:index 0 ;
            cdif:physicalDataType "String" ] ;
    cdif:headerRowCount 1 ;
    cdif:isDelimited true ;
    cdif:skipBlankRows false ;
    cdif:skipInitialSpace true .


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
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdif:isDelimited": true,
  "cdif:isFixedWidth": false,
  "cdif:arrayBase": 1,
  "cdif:delimiter": ",",
  "cdif:quoteCharacter": "\"",
  "cdif:escapeCharacter": "\"",
  "cdif:hasHeader": true,
  "cdif:headerRowCount": 1,
  "cdif:commentPrefix": "#",
  "cdif:lineTerminator": [
    "CRLF"
  ],
  "cdif:skipBlankRows": false,
  "cdif:skipDataColumns": 0,
  "cdif:skipInitialSpace": true,
  "cdif:skipRows": 0,
  "cdif:headerIsCaseSensitive": false,
  "cdif:treatConsecutiveDelimitersAsOne": false,
  "cdif:tableDirection": "Ltr",
  "cdif:textDirection": "Inherit",
  "cdif:trim": "Both",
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
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:length": 16,
      "cdif:isRequired": true,
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 1,
      "cdif:format": "YYYY-MM-DD",
      "cdif:physicalDataType": "Date",
      "cdif:nullSequence": "NA",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-date"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 2,
      "cdif:format": "#,##0.00",
      "cdif:physicalDataType": "Numeric",
      "cdif:length": 12,
      "cdif:scale": 1,
      "cdif:decimalPositions": 2,
      "cdif:formatsInstanceVariable": {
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:TabularTextDataSet",
    "schema:Dataset"
  ],
  "cdif:isDelimited": true,
  "cdif:isFixedWidth": false,
  "cdif:arrayBase": 1,
  "cdif:delimiter": ",",
  "cdif:quoteCharacter": "\"",
  "cdif:escapeCharacter": "\"",
  "cdif:hasHeader": true,
  "cdif:headerRowCount": 1,
  "cdif:commentPrefix": "#",
  "cdif:lineTerminator": [
    "CRLF"
  ],
  "cdif:skipBlankRows": false,
  "cdif:skipDataColumns": 0,
  "cdif:skipInitialSpace": true,
  "cdif:skipRows": 0,
  "cdif:headerIsCaseSensitive": false,
  "cdif:treatConsecutiveDelimitersAsOne": false,
  "cdif:tableDirection": "Ltr",
  "cdif:textDirection": "Inherit",
  "cdif:trim": "Both",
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
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 0,
      "cdif:physicalDataType": "String",
      "cdif:length": 16,
      "cdif:isRequired": true,
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-station-id"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 1,
      "cdif:format": "YYYY-MM-DD",
      "cdif:physicalDataType": "Date",
      "cdif:nullSequence": "NA",
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-date"
      }
    },
    {
      "@type": [
        "cdif:TextMapping"
      ],
      "cdif:index": 2,
      "cdif:format": "#,##0.00",
      "cdif:physicalDataType": "Numeric",
      "cdif:length": 12,
      "cdif:scale": 1,
      "cdif:decimalPositions": 2,
      "cdif:formatsInstanceVariable": {
        "@id": "ex:var-temperature"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a cdi:TabularTextDataSet,
        schema1:Dataset ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "countColumns" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
            schema1:value 3 ],
        [ a schema1:PropertyValue ;
            schema1:name "countRows" ;
            schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
            schema1:value 1500 ] ;
    cdif:arrayBase 1 ;
    cdif:commentPrefix "#" ;
    cdif:delimiter "," ;
    cdif:escapeCharacter "\"" ;
    cdif:hasHeader true ;
    cdif:hasPhysicalMapping [ a cdif:TextMapping ;
            cdif:decimalPositions 2 ;
            cdif:format "#,##0.00" ;
            cdif:formatsInstanceVariable ex:var-temperature ;
            cdif:index 2 ;
            cdif:length 12 ;
            cdif:physicalDataType "Numeric" ;
            cdif:scale 1 ],
        [ a cdif:TextMapping ;
            cdif:format "YYYY-MM-DD" ;
            cdif:formatsInstanceVariable ex:var-date ;
            cdif:index 1 ;
            cdif:nullSequence "NA" ;
            cdif:physicalDataType "Date" ],
        [ a cdif:TextMapping ;
            cdif:formatsInstanceVariable ex:var-station-id ;
            cdif:index 0 ;
            cdif:isRequired true ;
            cdif:length 16 ;
            cdif:physicalDataType "String" ] ;
    cdif:headerIsCaseSensitive false ;
    cdif:headerRowCount 1 ;
    cdif:isDelimited true ;
    cdif:isFixedWidth false ;
    cdif:lineTerminator "CRLF" ;
    cdif:quoteCharacter "\"" ;
    cdif:skipBlankRows false ;
    cdif:skipDataColumns 0 ;
    cdif:skipInitialSpace true ;
    cdif:skipRows 0 ;
    cdif:tableDirection "Ltr" ;
    cdif:textDirection "Inherit" ;
    cdif:treatConsecutiveDelimitersAsOne false ;
    cdif:trim "Both" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
title: Tabular Data Type
description: Tabular data type aligned with CDIF 2026 schema using DDI-CDI and CSVW
  properties. Typed as cdi:TabularTextDataSet. The layout properties (delimiter, header,
  quoting, skips, directions, trim, ...) are cdifTabularTextDataSet's, composed by
  allOf; this block adds the @type, the per-field mappings and the row/column counts.
  The delimited-xor-fixed-width rule is cdifTabularTextDataSet's too.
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
      An item typed cdif:TextMapping or cdif:LocatorMapping is also held to that specialization.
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
      variableQuantity for the column count.
    type: array
    items:
      $ref: '#/$defs/AdditionalProperty'
    x-jsonld-id: http://schema.org/additionalProperty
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
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifTabularData
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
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

