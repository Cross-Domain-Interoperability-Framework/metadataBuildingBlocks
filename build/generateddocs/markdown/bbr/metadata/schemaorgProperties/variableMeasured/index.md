
# VariableMeasured (Schema)

`cdif.bbr.metadata.schemaorgProperties.variableMeasured` *v0.1*

Schema defining propertis for schema.org varialbleMeasured as defined for CDIF discovery. Implemented as schema.org/PropertyValue. Defines properties: @type, @id, schema:name, schema:description, schema:alternateName, schema:propertyID, schema:measurementTechnique, schema:unitText, schema:unitCode, schema:minValue, schema:maxValue, schema:url. Uses building blocks: definedTerm (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Variable Measured properties

Schema.org PropertyValue for describing variables in a dataset. Used as values for schema:variableMeasured in the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.

### Defined properties

- **@type** — must include schema:PropertyValue
- **@id** — identifier for this variable
- **schema:name** — string label expected to be associated with the variable in dataset serialization
- **schema:description** — text description of the variable
- **schema:alternateName** — human intelligible names for the variable
- **schema:propertyID** — identifier or name for the property concept being quantified (string, URI reference, or DefinedTerm)
- **schema:measurementTechnique** — text description of measurement method (string, URI reference, or DefinedTerm)
- **schema:unitText** — string identifying unit of measurement
- **schema:unitCode** — unit of measure from a vocabulary (recommends QUDT), as an HTTP URI string or a `schema:DefinedTerm`
- **schema:minValue** — minimum numeric value in dataset
- **schema:maxValue** — maximum numeric value in dataset
- **schema:url** — URL to resource useful for interpreting the variable

### Dependencies

- [definedTerm](../definedTerm/) — controlled vocabulary term for propertyID, measurementTechnique, and unitCode

## Examples

### Variable Measured.
Implementation of Schema.org PropertyValue as value for variableMeasured property.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcat": "http://www.w3.org/ns/dcat#"
  },
  "@type": [
    "schema:PropertyValue"
  ],
  "@id": "ex:variableMeasured_346",
  "schema:name": "example variable measured",
  "schema:description": "Air temperature measured at 2 meters above ground level",
  "schema:propertyID": [
    {
      "@id": "ex:definedTerm_zZc"
    }
  ],
  "schema:measurementTechnique": "thermometer",
  "schema:unitText": "deg C",
  "schema:unitCode": "C",
  "schema:minValue": 0,
  "schema:maxValue": 200,
  "schema:url": {
    "@type": [
      "schema:CreativeWork",
      "dcat:Relationship"
    ],
    "schema:name": "WMO Guide to Meteorological Instruments – Temperature",
    "schema:url": "https://library.wmo.int/idurl/4/68695"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "dcat": "http://www.w3.org/ns/dcat#"
    }
  ],
  "@type": [
    "schema:PropertyValue"
  ],
  "@id": "ex:variableMeasured_346",
  "schema:name": "example variable measured",
  "schema:description": "Air temperature measured at 2 meters above ground level",
  "schema:propertyID": [
    {
      "@id": "ex:definedTerm_zZc"
    }
  ],
  "schema:measurementTechnique": "thermometer",
  "schema:unitText": "deg C",
  "schema:unitCode": "C",
  "schema:minValue": 0,
  "schema:maxValue": 200,
  "schema:url": {
    "@type": [
      "schema:CreativeWork",
      "dcat:Relationship"
    ],
    "schema:name": "WMO Guide to Meteorological Instruments \u2013 Temperature",
    "schema:url": "https://library.wmo.int/idurl/4/68695"
  }
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:variableMeasured_346 a schema1:PropertyValue ;
    schema1:description "Air temperature measured at 2 meters above ground level" ;
    schema1:maxValue 200 ;
    schema1:measurementTechnique "thermometer" ;
    schema1:minValue 0 ;
    schema1:name "example variable measured" ;
    schema1:propertyID ex:definedTerm_zZc ;
    schema1:unitCode "C" ;
    schema1:unitText "deg C" ;
    schema1:url [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:name "WMO Guide to Meteorological Instruments – Temperature" ;
            schema1:url "https://library.wmo.int/idurl/4/68695" ] .


```


### Complete variable measured example.
VariableMeasured instance exercising all properties: name, description,
alternateName, measurementTechnique (DefinedTerm), propertyID (DefinedTerm),
unitText, unitCode (DefinedTerm), minValue, maxValue, and url (cdif:Reference).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "ex": "https://example.org/"
  },
  "@id": "ex:variableMeasuredComplete_001",
  "@type": ["schema:PropertyValue"],
  "schema:name": "sea_water_temperature",
  "schema:description": "In situ temperature of sea water measured by CTD sensor at depth",
  "schema:alternateName": ["Sea Water Temperature", "Ocean Temperature"],
  "schema:measurementTechnique": {
    "@type": ["schema:DefinedTerm"],
    "schema:name": "CTD - conductivity, temperature, depth",
    "schema:termCode": "CTD",
    "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
  },
  "schema:propertyID": [
    {
      "@type": ["schema:DefinedTerm"],
      "schema:name": "Temperature of the water body",
      "schema:identifier": {
        "@type": ["schema:PropertyValue"],
        "schema:propertyID": {"@id": "https://vocab.nerc.ac.uk/collection/P01/current/"},
        "schema:value": "TEMPPR01",
        "schema:url": "https://vocab.nerc.ac.uk/collection/P01/current/TEMPPR01/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P01/current/",
      "schema:termCode": "TEMPPR01"
    }
  ],
  "schema:unitText": "degrees Celsius",
  "schema:unitCode": {
    "@type": ["schema:DefinedTerm"],
    "schema:name": "Degrees Celsius",
    "schema:termCode": "degC",
    "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P06/current/"
  },
  "schema:minValue": -2.1,
  "schema:maxValue": 35.4,
  "schema:url": {
    "@type": ["schema:CreativeWork", "dcat:Relationship"],
    "schema:name": "TEOS-10 Manual — Temperature",
    "schema:description": "Thermodynamic Equation of Seawater documentation on temperature definitions",
    "schema:url": "http://www.teos-10.org/pubs/TEOS-10_Manual.pdf"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "ex": "https://example.org/"
    }
  ],
  "@id": "ex:variableMeasuredComplete_001",
  "@type": [
    "schema:PropertyValue"
  ],
  "schema:name": "sea_water_temperature",
  "schema:description": "In situ temperature of sea water measured by CTD sensor at depth",
  "schema:alternateName": [
    "Sea Water Temperature",
    "Ocean Temperature"
  ],
  "schema:measurementTechnique": {
    "@type": [
      "schema:DefinedTerm"
    ],
    "schema:name": "CTD - conductivity, temperature, depth",
    "schema:termCode": "CTD",
    "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
  },
  "schema:propertyID": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Temperature of the water body",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/P01/current/"
        },
        "schema:value": "TEMPPR01",
        "schema:url": "https://vocab.nerc.ac.uk/collection/P01/current/TEMPPR01/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P01/current/",
      "schema:termCode": "TEMPPR01"
    }
  ],
  "schema:unitText": "degrees Celsius",
  "schema:unitCode": {
    "@type": [
      "schema:DefinedTerm"
    ],
    "schema:name": "Degrees Celsius",
    "schema:termCode": "degC",
    "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P06/current/"
  },
  "schema:minValue": -2.1,
  "schema:maxValue": 35.4,
  "schema:url": {
    "@type": [
      "schema:CreativeWork",
      "dcat:Relationship"
    ],
    "schema:name": "TEOS-10 Manual \u2014 Temperature",
    "schema:description": "Thermodynamic Equation of Seawater documentation on temperature definitions",
    "schema:url": "http://www.teos-10.org/pubs/TEOS-10_Manual.pdf"
  }
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:variableMeasuredComplete_001 a schema1:PropertyValue ;
    schema1:alternateName "Ocean Temperature",
        "Sea Water Temperature" ;
    schema1:description "In situ temperature of sea water measured by CTD sensor at depth" ;
    schema1:maxValue 3.54e+01 ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/L05/current/" ;
            schema1:name "CTD - conductivity, temperature, depth" ;
            schema1:termCode "CTD" ] ;
    schema1:minValue -2.1e+00 ;
    schema1:name "sea_water_temperature" ;
    schema1:propertyID [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://vocab.nerc.ac.uk/collection/P01/current/> ;
                    schema1:url "https://vocab.nerc.ac.uk/collection/P01/current/TEMPPR01/" ;
                    schema1:value "TEMPPR01" ] ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/P01/current/" ;
            schema1:name "Temperature of the water body" ;
            schema1:termCode "TEMPPR01" ] ;
    schema1:unitCode [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/P06/current/" ;
            schema1:name "Degrees Celsius" ;
            schema1:termCode "degC" ] ;
    schema1:unitText "degrees Celsius" ;
    schema1:url [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:description "Thermodynamic Equation of Seawater documentation on temperature definitions" ;
            schema1:name "TEOS-10 Manual — Temperature" ;
            schema1:url "http://www.teos-10.org/pubs/TEOS-10_Manual.pdf" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
description: Schema.org PropertyValue-based variableMeasured. Defines properties for
  a measured variable in a dataset, typed as schema:PropertyValue.
type: object
properties:
  '@type':
    description: Must include schema:PropertyValue - a measured VALUE - or schema:PropertyValueSpecification
      - a SPECIFICATION of one, stating the permitted range, default or unit rather
      than an observed result. Protocol and method descriptions declare the latter,
      and pinning the array to PropertyValue alone left them no valid spelling. Additional
      type URIs may be included.
    type: array
    items:
      type: string
    contains:
      anyOf:
      - const: schema:PropertyValue
      - const: schema:PropertyValueSpecification
    minItems: 1
  '@id':
    type: string
  schema:name:
    type: string
    description: string label associated with the variable in the dataset serialization
    x-jsonld-id: http://schema.org/name
  schema:description:
    type: string
    x-jsonld-id: http://schema.org/description
  schema:alternateName:
    type: array
    items:
      type: string
      description: human intelligible name for variable that conveys semantics
    x-jsonld-id: http://schema.org/alternateName
  schema:measurementTechnique:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
    description: Text description or URI specifying how values for the variable were
      obtained. A string, an object reference, a schema:DefinedTerm or an inline skos:Concept,
      the shared cdifConceptOrTermOrString union used for the dataset-level property;
      until 2026-12-01 this hand-written anyOf omitted skos:Concept (review K6).
    x-jsonld-id: http://schema.org/measurementTechnique
  schema:propertyID:
    type: array
    items:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
    description: identifier or name for the property concept. Each a string, an @id
      reference, a schema:DefinedTerm or an inline skos:Concept (the shared cdifConceptOrTermOrString
      union since 2026-12-14).
    x-jsonld-id: http://schema.org/propertyID
  schema:unitText:
    type: string
    description: Unit of measurement as text. On a variable typed both schema:PropertyValue
      and cdi:InstanceVariable, schema:unitText / schema:unitCode are the unit properties,
      and cdif:simpleUnitOfMeasure may also appear; a RepresentedVariable, or an InstanceVariable
      that is not also a PropertyValue, uses simpleUnitOfMeasure instead (review F3).
    x-jsonld-id: http://schema.org/unitText
  schema:unitCode:
    description: URI or code identifying the unit of measure, as a string or a schema:DefinedTerm.
      An @id reference or a skos:Concept is not accepted here (decided 2026-12-14);
      put a unit IRI in the string.
    anyOf:
    - type: string
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/definedTerm/schema.yaml
    x-jsonld-id: http://schema.org/unitCode
  schema:minValue:
    type: number
    description: minimum numeric value in the dataset
    x-jsonld-id: http://schema.org/minValue
  schema:maxValue:
    type: number
    description: maximum numeric value in the dataset
    x-jsonld-id: http://schema.org/maxValue
  schema:url:
    anyOf:
    - type: string
      format: uri
      pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
      description: link to a web page useful for interpreting the variable
    - $ref: '#/$defs/Reference'
    x-jsonld-id: http://schema.org/url
required:
- '@type'
- schema:name
$defs:
  Reference:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
x-jsonld-prefixes:
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.variableMeasured
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/schema.yaml)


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
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/context.jsonld)

## Sources

* [schema.org](https://schema.org/variableMeasured)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/variableMeasured`

