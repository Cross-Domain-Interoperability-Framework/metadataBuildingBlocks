
# CDIF TabularTextDataSet building block (Schema)

`cdif.bbr.metadata.cdifDataType.cdifTabularTextDataSet` *v0.1*

Dataset-level physical layout of a delimited or fixed-width text dataset (CSV, TSV, fixed-width). A subclass of cdi:PhysicalDataSet carried on a schema:DataDownload distribution dual-typed cdi:TabularTextDataSet. Defines cdif:delimiter, cdif:hasHeader, cdif:headerRowCount, cdif:quoteCharacter, cdif:lineTerminator, cdif:isDelimited, cdif:isFixedWidth, cdif:skipRows, cdif:trim, cdif:tableDirection, cdif:textDirection (enumerations modeled as string+enum, matching the canonical ddicdiPhysicalDataSet), and the other DDI-CDI TabularTextDataSet attributes. Per-field mappings are cdifTextMapping.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# CDIF TabularTextDataSet

Dataset-level physical layout of a delimited or fixed-width **text** dataset (CSV, TSV,
fixed-width). A subclass of DDI-CDI `PhysicalDataSet`; in CDIF it is carried on a
`schema:DataDownload` distribution dual-typed `cdi:TabularTextDataSet`.

This building block is an **attribute mixin** (no `@type` of its own) — the
`cdi:TabularTextDataSet` token lives on the distribution. The CDIF Data Description
profile merges these attributes onto a distribution via an `if @type contains
cdi:TabularTextDataSet then …` branch.

Defines the DDI-CDI `TabularTextDataSet` attributes (`cdif:delimiter`, `cdif:hasHeader`,
`cdif:headerRowCount`, `cdif:quoteCharacter`, `cdif:lineTerminator`, `cdif:isDelimited`,
`cdif:isFixedWidth`, `cdif:skipRows`, `cdif:trim`, etc.). Per-field physical mappings for a
tabular text dataset are [`cdifTextMapping`](../cdifTextMapping/) values of
`cdif:hasPhysicalMapping`.

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tabular Text DataSet
description: Dataset-level physical layout properties of a delimited or fixed-width
  text dataset (CSV, TSV, fixed-width). A subclass of cdi:PhysicalDataSet, carried
  on a schema:DataDownload distribution dual-typed cdi:TabularTextDataSet. DDI-CDI
  TabularTextDataSet. This is an attribute mixin (no @type of its own); the @type
  token is carried by the distribution. Per-field mappings are cdifTextMapping (on
  cdif:hasPhysicalMapping).
type: object
properties:
  cdif:arrayBase:
    type: integer
    default: 1
    description: Index of the first element/column (TabularTextDataSet.arrayBase).
    x-jsonld-id: https://w3id.org/cdif/arrayBase
  cdif:commentPrefix:
    type: string
    description: Character(s) that mark a line as a comment.
    x-jsonld-id: https://w3id.org/cdif/commentPrefix
  cdif:delimiter:
    type: string
    description: Field delimiter (e.g., "," or tab).
    x-jsonld-id: https://w3id.org/cdif/delimiter
  cdif:escapeCharacter:
    type: string
    description: The character used to escape special characters in the data. From
      DDI-CDI PhysicalSegmentLayout.escapeCharacter.
    x-jsonld-id: https://w3id.org/cdif/escapeCharacter
  cdif:hasHeader:
    type: boolean
    default: true
    x-jsonld-id: https://w3id.org/cdif/hasHeader
  cdif:headerIsCaseSensitive:
    type: boolean
    default: false
    description: Whether column header names are case-sensitive. From DDI-CDI PhysicalSegmentLayout.headerIsCaseSensitive.
    x-jsonld-id: https://w3id.org/cdif/headerIsCaseSensitive
  cdif:headerRowCount:
    type: integer
    default: 1
    x-jsonld-id: https://w3id.org/cdif/headerRowCount
  cdif:isDelimited:
    type: boolean
    default: true
    x-jsonld-id: https://w3id.org/cdif/isDelimited
  cdif:isFixedWidth:
    type: boolean
    default: false
    x-jsonld-id: https://w3id.org/cdif/isFixedWidth
  cdif:lineTerminator:
    type: array
    items:
      type: string
    description: Allowed line terminators, in order. No default -- the [CRLF, LF]
      this description named until 2026-12-01 came from CSVW and DDI-CDI defines none
      (review G6).
    x-jsonld-id: https://w3id.org/cdif/lineTerminator
  cdif:nullSequence:
    type: string
    description: Value interpreted as null at the dataset level.
    x-jsonld-id: https://w3id.org/cdif/nullSequence
  cdif:quoteCharacter:
    type: string
    default: '"'
    x-jsonld-id: https://w3id.org/cdif/quoteCharacter
  cdif:skipBlankRows:
    type: boolean
    default: false
    x-jsonld-id: https://w3id.org/cdif/skipBlankRows
  cdif:skipDataColumns:
    type: integer
    default: 0
    x-jsonld-id: https://w3id.org/cdif/skipDataColumns
  cdif:skipInitialSpace:
    type: boolean
    description: Whether whitespace at the start of a value is ignored. No default
      -- DDI-CDI defines none and quotes two sources that disagree (CSVW false, Frictionless
      CSV Dialect true); the default of true this carried until 2026-12-01 picked
      one silently (review G6).
    x-jsonld-id: https://w3id.org/cdif/skipInitialSpace
  cdif:skipRows:
    type: integer
    default: 0
    x-jsonld-id: https://w3id.org/cdif/skipRows
  cdif:tableDirection:
    type: string
    enum:
    - Auto
    - Ltr
    - Rtl
    description: Direction in which columns are arranged in each row (DDI-CDI TabularTextDataSet.tableDirection,
      TableDirectionValues enumeration). No default; the Auto this carried until 2026-12-01
      is not defined by DDI-CDI (review G6).
    x-jsonld-id: https://w3id.org/cdif/tableDirection
  cdif:textDirection:
    type: string
    enum:
    - Auto
    - Inherit
    - Ltr
    - Rtl
    description: Reading order of text within cells (DDI-CDI TabularTextDataSet.textDirection,
      TextDirectionValues enumeration).
    x-jsonld-id: https://w3id.org/cdif/textDirection
  cdif:treatConsecutiveDelimitersAsOne:
    type: boolean
    default: false
    description: Whether consecutive delimiters should be treated as a single delimiter.
      From DDI-CDI PhysicalSegmentLayout.treatConsecutiveDelimitersAsOne.
    x-jsonld-id: https://w3id.org/cdif/treatConsecutiveDelimitersAsOne
  cdif:trim:
    type: string
    enum:
    - Both
    - End
    - Neither
    - Start
    description: Which spaces to remove from a data value (DDI-CDI TabularTextDataSet.trim,
      TrimValues enumeration).
    x-jsonld-id: https://w3id.org/cdif/trim
required:
- cdif:hasPhysicalMapping
oneOf:
- properties:
    cdif:isDelimited:
      const: true
      x-jsonld-id: https://w3id.org/cdif/isDelimited
    cdif:isFixedWidth:
      const: false
      x-jsonld-id: https://w3id.org/cdif/isFixedWidth
  required:
  - cdif:isDelimited
- properties:
    cdif:isDelimited:
      const: false
      x-jsonld-id: https://w3id.org/cdif/isDelimited
    cdif:isFixedWidth:
      const: true
      x-jsonld-id: https://w3id.org/cdif/isFixedWidth
  required:
  - cdif:isFixedWidth
x-jsonld-prefixes:
  schema: http://schema.org/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
  cdif: https://w3id.org/cdif/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifTabularTextDataSet
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-07'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularTextDataSet/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularTextDataSet/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularTextDataSet/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifTabularTextDataSet`

