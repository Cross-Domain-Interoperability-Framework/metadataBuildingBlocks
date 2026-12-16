
# CDIF TextMapping building block (Schema)

`cdif.bbr.metadata.cdifDataType.cdifTextMapping` *v0.1*

Physical mapping for a variable in a delimited or fixed-width text dataset. Extends cdifPhysicalMapping with cdif:length, cdif:defaultDecimalSeparator, cdif:defaultDigitGroupSeparator, and cdif:displayLabel (cdif: because LabelForDisplay is simplified to plain or language-tagged strings). DDI-CDI TextMapping (a specialization of PhysicalMapping).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# CDIF TextMapping

Physical mapping for a variable in a delimited or fixed-width **text** dataset. Extends
[`cdifPhysicalMapping`](../cdifPhysicalMapping/) (via `allOf`) with the text-format
properties from DDI-CDI `TextMapping`:

- `cdif:length` — column width for fixed-width text
- `cdif:defaultDecimalSeparator`
- `cdif:defaultDigitGroupSeparator`
- `cdif:displayLabel` (cdif: — LabelForDisplay simplified to an array of plain or language-tagged strings)

Used as the item type for `cdif:hasPhysicalMapping` on a distribution typed
`cdi:TabularTextDataSet`. The base `cdifPhysicalMapping` carries the
serialization-agnostic properties (index, format, physical data type, scale, lengths,
null sequence, default value, number pattern); structured-document location is in
`cdifLocatorMapping`.

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Text Mapping Type
description: Physical mapping for a variable in a delimited or fixed-width text dataset.
  Extends cdifPhysicalMapping with text-format properties (column width and number
  formatting). DDI-CDI TextMapping.
allOf:
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifPhysicalMapping/schema.yaml
- type: object
  properties:
    '@type':
      type: array
      items:
        type: string
      contains:
        const: cdif:TextMapping
      minItems: 1
      description: A cdifTextMapping instance must be typed cdif:TextMapping (not
        the base cdif:PhysicalMapping). It composes cdifPhysicalMapping via allOf
        for its properties; the base @type accepts the physical-mapping family.
    cdif:length:
      type: integer
      description: The column width if the tabular text is fixed width (TextMapping.length).
      x-jsonld-id: https://w3id.org/cdif/length
    cdif:defaultDecimalSeparator:
      type: string
      description: Decimal separator used when not otherwise specified (TextMapping.defaultDecimalSeparator).
      x-jsonld-id: https://w3id.org/cdif/defaultDecimalSeparator
    cdif:defaultDigitGroupSeparator:
      type: string
      description: Digit-group (thousands) separator (TextMapping.defaultDigitGroupSeparator).
      x-jsonld-id: https://w3id.org/cdif/defaultDigitGroupSeparator
    cdif:displayLabel:
      type: array
      items:
        anyOf:
        - type: string
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/skosProperties/skosConcept/schema.yaml#/$defs/LanguageTaggedValue
      description: Human-readable label(s) for display, each a plain string or a language-tagged
        value ({"@value", "@language"}, accepted since 2026-12-14). CDIF simplification
        of DDI-CDI TextMapping.displayLabel, whose model type is LabelForDisplay.
        Per the cdi/cdif namespace policy a structured-string type simplified in this
        way is in the cdif namespace.
      x-jsonld-id: https://w3id.org/cdif/displayLabel
x-jsonld-prefixes:
  schema: http://schema.org/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
  cdif: https://w3id.org/cdif/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifTextMapping
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTextMapping/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTextMapping/schema.yaml)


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
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTextMapping/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifTextMapping`

