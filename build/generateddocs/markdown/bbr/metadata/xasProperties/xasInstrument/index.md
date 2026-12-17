
# XAS Instrument (Schema)

`cdif.bbr.metadata.xasProperties.xasInstrument` *v1.0*

XAS-specific instrument building block. Extends the instrument description building block with required wd:Q3099911 (Wikidata scientific instrument) additionalType classification. All other properties (manufacturer, model, sub-components, contributor roles, etc.) inherited from the base instrument building block.

[*Status*](http://www.opengis.net/def/status): Stable

## Description

## XAS Instrument

Extends the [instrument](../../schemaorgProperties/instrument/) building block with the required Wikidata scientific instrument classification (`wd:Q3099911` in `schema:additionalType`). All other properties (manufacturer, model, sub-components, etc.) are inherited from the base instrument description.

### Additional constraints

- **schema:additionalType** — must include `wd:Q3099911` (Wikidata scientific instrument)

### Dependencies

- [instrument](../../schemaorgProperties/instrument/) — base instrument description (all properties inherited)

## Examples

### Example instrument description.
Example use wikidata id for additionalType scientific equipment , schema.org Product and Thing
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "xas": "https://w3id.org/cdif/xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "wd": "https://www.wikidata.org/entity/"
  },
  "@id": "ex:exampleInstrument_354btrh",
  "@type": [
    "schema:Thing",
    "schema:Product"
  ],
  "schema:additionalType": [
    {
      "@id": "nxs:base_classes/NXinstrument.html"
    },
    {
      "@id": "wd:Q3099911"
    }
  ],
  "schema:name": "13-BM-D",
  "schema:description": "wikidata 3099911 is scientific instrument",
  "schema:identifier": [
    "should have a registry with URIs"
  ],
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "xas:collimation"
        }
      ],
      "schema:name": "collimation technique",
      "schema:value": "none"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "xas:focusing"
        }
      ],
      "schema:name": "focusing",
      "schema:value": "unknown"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        {
          "@id": "xas:harmonicrejection"
        }
      ],
      "schema:name": "harmonic_rejection",
      "schema:value": "Rh-coated mirror, detuned"
    }
  ]
}

```

#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xas": "https://w3id.org/cdif/xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "prov": "http://www.w3.org/ns/prov#",
    "wd": "https://www.wikidata.org/entity/"
  },
  "@id": "xas:487y54",
  "@type": [
    "schema:Thing",
    "schema:Product"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q3099911"
    }
  ],
  "schema:name": "x-ray absorption analysis system",
  "schema:identifier": [
    "xas:487y54"
  ],
  "schema:description": "use wikidata scientificInstruments (wd:Q3099911). In the future use wd:Q1584378 (measuring eq1upment because instrument likely includes various parts that are not strictly measureing instruments.   Wikidata measuringSystem (wd:Q1372376) might be an alternative.",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXsource"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "source of x-ray excitation for analysis. Made up for this example",
      "schema:identifier": "should have a registry with URIs",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXsource/type"
            }
          ],
          "schema:name": "X-ray source",
          "schema:value": "Synchrotron X-ray Source"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXsource/probe"
            }
          ],
          "schema:name": "Probe",
          "schema:value": "x-ray"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "13-BM-D",
      "schema:identifier": "should have a registry with URIs",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:collimation"
            }
          ],
          "schema:name": "collimation technique",
          "schema:value": "none"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:focusing"
            }
          ],
          "schema:name": "focusing",
          "schema:value": "???"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:harmonicrejection"
            }
          ],
          "schema:name": "harmonic_rejection",
          "schema:value": "Rh-coated mirror, detuned"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXmonochromator"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "Si 111",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/d_spacing"
            }
          ],
          "schema:name": "d-spacing",
          "schema:value": "3.13550",
          "schema:unitText": "Angstrom"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/chemical_formula"
            }
          ],
          "schema:name": "chemical formula",
          "schema:value": "Si"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/type"
            }
          ],
          "schema:name": "crystal type",
          "schema:value": "channel-cut"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/reflection"
            }
          ],
          "schema:name": "reflection plane (hkl)",
          "schema:value": "1,1,1"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:name": "Beam monitor and detectors",
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXmonitor"
        }
      ],
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXmonitor/mode"
            }
          ],
          "schema:name": "monitor mode",
          "schema:value": "monitor"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXmonitor/preset"
            }
          ],
          "schema:name": "monitor preset",
          "schema:value": "N.A."
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:detectori0"
            }
          ],
          "schema:name": "detector mode i0",
          "schema:alternateName": "incident flux measurement method",
          "schema:value": "10cm  N2"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:detectorit"
            }
          ],
          "schema:name": "detector mode it",
          "schema:alternateName": "transmitted flux measurement method",
          "schema:value": "10cm  N2"
        }
      ]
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
      "xas": "https://w3id.org/cdif/xas/",
      "nxs": "https://manual.nexusformat.org/classes/",
      "wd": "https://www.wikidata.org/entity/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/xasProperties/xasInstrument/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "xas": "https://w3id.org/cdif/xas/",
      "nxs": "https://manual.nexusformat.org/classes/",
      "prov": "http://www.w3.org/ns/prov#",
      "wd": "https://www.wikidata.org/entity/"
    }
  ],
  "@id": "xas:487y54",
  "@type": [
    "schema:Thing",
    "schema:Product"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q3099911"
    }
  ],
  "schema:name": "x-ray absorption analysis system",
  "schema:identifier": [
    "xas:487y54"
  ],
  "schema:description": "use wikidata scientificInstruments (wd:Q3099911). In the future use wd:Q1584378 (measuring eq1upment because instrument likely includes various parts that are not strictly measureing instruments.   Wikidata measuringSystem (wd:Q1372376) might be an alternative.",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXsource"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "source of x-ray excitation for analysis. Made up for this example",
      "schema:identifier": "should have a registry with URIs",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXsource/type"
            }
          ],
          "schema:name": "X-ray source",
          "schema:value": "Synchrotron X-ray Source"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXsource/probe"
            }
          ],
          "schema:name": "Probe",
          "schema:value": "x-ray"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:base_classes/NXinstrument.html"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "13-BM-D",
      "schema:identifier": "should have a registry with URIs",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:collimation"
            }
          ],
          "schema:name": "collimation technique",
          "schema:value": "none"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:focusing"
            }
          ],
          "schema:name": "focusing",
          "schema:value": "???"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:harmonicrejection"
            }
          ],
          "schema:name": "harmonic_rejection",
          "schema:value": "Rh-coated mirror, detuned"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXmonochromator"
        },
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:name": "Si 111",
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/d_spacing"
            }
          ],
          "schema:name": "d-spacing",
          "schema:value": "3.13550",
          "schema:unitText": "Angstrom"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/chemical_formula"
            }
          ],
          "schema:name": "chemical formula",
          "schema:value": "Si"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/type"
            }
          ],
          "schema:name": "crystal type",
          "schema:value": "channel-cut"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXcrystal/reflection"
            }
          ],
          "schema:name": "reflection plane (hkl)",
          "schema:value": "1,1,1"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "schema:name": "Beam monitor and detectors",
      "schema:additionalType": [
        {
          "@id": "nxs:BaseClass/NXmonitor"
        }
      ],
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXmonitor/mode"
            }
          ],
          "schema:name": "monitor mode",
          "schema:value": "monitor"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "nxs:Field/NXmonitor/preset"
            }
          ],
          "schema:name": "monitor preset",
          "schema:value": "N.A."
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:detectori0"
            }
          ],
          "schema:name": "detector mode i0",
          "schema:alternateName": "incident flux measurement method",
          "schema:value": "10cm  N2"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {
              "@id": "xas:detectorit"
            }
          ],
          "schema:name": "detector mode it",
          "schema:alternateName": "transmitted flux measurement method",
          "schema:value": "10cm  N2"
        }
      ]
    }
  ]
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .
@prefix wd: <https://www.wikidata.org/entity/> .
@prefix xas: <https://w3id.org/cdif/xas/> .

xas:487y54 a schema1:Product,
        schema1:Thing ;
    schema1:additionalType wd:Q3099911 ;
    schema1:description "use wikidata scientificInstruments (wd:Q3099911). In the future use wd:Q1584378 (measuring eq1upment because instrument likely includes various parts that are not strictly measureing instruments.   Wikidata measuringSystem (wd:Q1372376) might be an alternative." ;
    schema1:hasPart [ a schema1:Product,
                schema1:Thing ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:alternateName "incident flux measurement method" ;
                    schema1:name "detector mode i0" ;
                    schema1:propertyID xas:detectori0 ;
                    schema1:value "10cm  N2" ],
                [ a schema1:PropertyValue ;
                    schema1:alternateName "transmitted flux measurement method" ;
                    schema1:name "detector mode it" ;
                    schema1:propertyID xas:detectorit ;
                    schema1:value "10cm  N2" ],
                [ a schema1:PropertyValue ;
                    schema1:name "monitor mode" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXmonitor/mode> ;
                    schema1:value "monitor" ],
                [ a schema1:PropertyValue ;
                    schema1:name "monitor preset" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXmonitor/preset> ;
                    schema1:value "N.A." ] ;
            schema1:additionalType <https://manual.nexusformat.org/classes/BaseClass/NXmonitor> ;
            schema1:name "Beam monitor and detectors" ],
        [ a schema1:Product,
                schema1:Thing ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "reflection plane (hkl)" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXcrystal/reflection> ;
                    schema1:value "1,1,1" ],
                [ a schema1:PropertyValue ;
                    schema1:name "chemical formula" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXcrystal/chemical_formula> ;
                    schema1:value "Si" ],
                [ a schema1:PropertyValue ;
                    schema1:name "crystal type" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXcrystal/type> ;
                    schema1:value "channel-cut" ],
                [ a schema1:PropertyValue ;
                    schema1:name "d-spacing" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXcrystal/d_spacing> ;
                    schema1:unitText "Angstrom" ;
                    schema1:value "3.13550" ] ;
            schema1:additionalType <https://manual.nexusformat.org/classes/BaseClass/NXmonochromator>,
                wd:Q3099911 ;
            schema1:name "Si 111" ],
        [ a schema1:Product,
                schema1:Thing ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "collimation technique" ;
                    schema1:propertyID xas:collimation ;
                    schema1:value "none" ],
                [ a schema1:PropertyValue ;
                    schema1:name "focusing" ;
                    schema1:propertyID xas:focusing ;
                    schema1:value "???" ],
                [ a schema1:PropertyValue ;
                    schema1:name "harmonic_rejection" ;
                    schema1:propertyID xas:harmonicrejection ;
                    schema1:value "Rh-coated mirror, detuned" ] ;
            schema1:additionalType <https://manual.nexusformat.org/classes/base_classes/NXinstrument.html>,
                wd:Q3099911 ;
            schema1:identifier "should have a registry with URIs" ;
            schema1:name "13-BM-D" ],
        [ a schema1:Product,
                schema1:Thing ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "Probe" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXsource/probe> ;
                    schema1:value "x-ray" ],
                [ a schema1:PropertyValue ;
                    schema1:name "X-ray source" ;
                    schema1:propertyID <https://manual.nexusformat.org/classes/Field/NXsource/type> ;
                    schema1:value "Synchrotron X-ray Source" ] ;
            schema1:additionalType <https://manual.nexusformat.org/classes/BaseClass/NXsource>,
                wd:Q3099911 ;
            schema1:identifier "should have a registry with URIs" ;
            schema1:name "source of x-ray excitation for analysis. Made up for this example" ] ;
    schema1:identifier "xas:487y54" ;
    schema1:name "x-ray absorption analysis system" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: XAS Instrument
description: XAS-specific instrument building block. Extends the generic instrument
  building block with required wd:Q3099911 (Wikidata scientific instrument) additionalType
  classification.
allOf:
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/schema.yaml
- type: object
  properties:
    schema:additionalType:
      type: array
      items:
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
      minItems: 1
      uniqueItems: true
      contains:
        type: object
        additionalProperties: false
        required:
        - '@id'
        properties:
          '@id':
            const: wd:Q3099911
      description: 'wd:Q3099911 is Wikidata scientific instrument. Declare prefix
        wd: https://www.wikidata.org/entity/'
      x-jsonld-id: http://schema.org/additionalType
  required:
  - schema:additionalType
x-jsonld-prefixes:
  schema: http://schema.org/
  wd: https://www.wikidata.org/entity/
  xas: https://w3id.org/cdif/xas/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.xasProperties.xasInstrument
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '1.0'
  dateOfLastChange: '2026-12-17'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/xasProperties/xasInstrument/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/xasProperties/xasInstrument/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "wd": "https://www.wikidata.org/entity/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "xas": "https://w3id.org/cdif/xas/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/xasProperties/xasInstrument/context.jsonld)

## Sources

* [schema.org](https://schema.org/Thing)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/xasProperties/xasInstrument`

