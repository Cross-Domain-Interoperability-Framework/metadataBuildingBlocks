
# CDIF Data Description (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifDataDescription` *v0.1*

Additional constraints for CDIF data description level. Recommends (but does not require) cdif:physicalDataType on variableMeasured items, and adds distribution-level properties for file characterization (cdi:characterSet). File size is schema:contentSize and the checksum is spdx:checksum, both defined on every distribution. Used by CDIFDataDescriptionProfile and CDIFcompleteProfile profiles.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Additional constraints for CDIF data description level metadata. Recommends (but does not require) `cdif:physicalDataType` on variableMeasured items. Adds distribution-level properties: `cdif:hasPhysicalMapping` (per-field physical mappings linking measured variables to their physical representation, via the `cdifPhysicalMapping` building block) and the file-characterization property `cdi:characterSet`; a distribution's checksum is `spdx:checksum`, from `dataDownload`. File size is `schema:contentSize` (a string such as `"1.2 MB"`), which every distribution already has.

`cdi:isStructuredBy` is **not** part of the data description level — pointing a distribution at a full Data Structure node is a Data Structure profile concern. The data description level describes variables (`schema:variableMeasured` with `cdif:role`), the primary key (`cdif:has_PrimaryKey` on the dataset), summary statistics (`cdif:statistics`), and per-field physical mappings (`cdif:hasPhysicalMapping` on distributions).

## Examples

### Minimal CDIF Data Description
Bare schema:Dataset claiming conformance to the CDIF data_description
profile via schema:subjectOf, with one minimally described
cdi:InstanceVariable.

There is no CdifInstanceVariableNode shape -- the name appeared in prose
here and in cdifInstanceVariable/examples.yaml and in no rules.shacl.
Canonical ddicdiInstanceVariable requires only @type, so there is no
"minimum required" shape for an InstanceVariable to satisfy.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "dcterms": "http://purl.org/dc/terms/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/",
    "dcat": "http://www.w3.org/ns/dcat#"
  },
  "@type": [
    "schema:Dataset"
  ],
  "@id": "ex:dataset/minimal-dd",
  "schema:name": "Minimal data-description example",
  "schema:subjectOf": {
    "@id": "ex:dataset/minimal-dd/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/minimal-dd"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ]
  },
  "schema:variableMeasured": [
    {
      "@type": [
        "cdi:InstanceVariable",
        "schema:PropertyValue"
      ],
      "@id": "ex:var/temperature",
      "schema:name": "temperature",
      "cdif:name": [
        "temperature"
      ],
      "cdif:definition": "Air temperature measurement.",
      "cdi:takesSubstantiveValuesFrom": {
        "@id": "ex:value-domain/decimal"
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
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "dcterms": "http://purl.org/dc/terms/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "dcterms": "http://purl.org/dc/terms/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/",
      "dcat": "http://www.w3.org/ns/dcat#"
    }
  ],
  "@type": [
    "schema:Dataset"
  ],
  "@id": "ex:dataset/minimal-dd",
  "schema:name": "Minimal data-description example",
  "schema:subjectOf": {
    "@id": "ex:dataset/minimal-dd/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/minimal-dd"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ]
  },
  "schema:variableMeasured": [
    {
      "@type": [
        "cdi:InstanceVariable",
        "schema:PropertyValue"
      ],
      "@id": "ex:var/temperature",
      "schema:name": "temperature",
      "cdif:name": [
        "temperature"
      ],
      "cdif:definition": "Air temperature measurement.",
      "cdi:takesSubstantiveValuesFrom": {
        "@id": "ex:value-domain/decimal"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/dataset/minimal-dd> a schema1:Dataset ;
    schema1:name "Minimal data-description example" ;
    schema1:subjectOf <https://example.org/dataset/minimal-dd/metadata> ;
    schema1:variableMeasured <https://example.org/var/temperature> .

<https://example.org/dataset/minimal-dd/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/data_description/2.0> ;
    schema1:about <https://example.org/dataset/minimal-dd> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/var/temperature> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    cdi:takesSubstantiveValuesFrom <https://example.org/value-domain/decimal> ;
    schema1:name "temperature" ;
    cdif:definition "Air temperature measurement." ;
    cdif:name "temperature" .


```


### Complete CDIF Data Description
Ocean-temperature dataset with full data-description level properties
including variable types, distribution file characterization (charset,
contentSize), and full schema:subjectOf CatalogRecord.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:dataset/oceanTemp2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Ocean Temperature Monitoring Data",
  "schema:identifier": "https://doi.org/10.1234/ocean-temp-2025",
  "schema:url": "https://example.org/datasets/ocean-temp-2025",
  "schema:dateModified": "2025-09-01",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:subjectOf": {
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "@id": "ex:dataset/oceanTemp2025/metadata",
    "schema:about": {
      "@id": "ex:dataset/oceanTemp2025"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ]
  },
  "schema:variableMeasured": [
    {
      "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sea_water_temperature",
      "schema:alternateName": [
        "sst",
        "TEMPST01"
      ],
      "schema:description": "Temperature of sea water at measurement depth",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Sea Water Temperature",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/",
          "schema:inDefinedTermSet": "http://vocab.nerc.ac.uk/collection/P01/"
        },
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        },
        "TEMPST01"
      ],
      "schema:unitText": "degrees Celsius",
      "schema:unitCode": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C",
        "schema:inDefinedTermSet": "http://qudt.org/vocab/unit/"
      },
      "schema:minValue": -2.0,
      "schema:maxValue": 35.5,
      "schema:measurementTechnique": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CTD sensor",
        "schema:identifier": "https://example.org/techniques/ctd"
      },
      "schema:url": "https://example.org/datasets/ocean-temp-2025/variables/sea_water_temperature",
      "schema:identifier": "ex:dataset/oceanTemp2025/var/seaWaterTemp",
      "cdif:physicalDataType": "xsd:decimal",
      "cdi:intendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "cdif:name": [
        "sea_water_temperature"
      ],
      "cdif:displayLabel": [
        "Sea Water Temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C",
        "schema:inDefinedTermSet": "http://qudt.org/vocab/unit/"
      },
      "cdi:simpleUnitOfMeasure": "Cel",
      "cdif:uses_Concept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        },
        "sea-water-temperature",
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Sea water temperature",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/measurementDepth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measurement_depth",
      "schema:description": "Depth below sea surface at which temperature was recorded",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Depth",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/ADEPZZ01/"
        }
      ],
      "schema:unitText": "meters",
      "schema:unitCode": "MTR",
      "schema:minValue": 0,
      "schema:maxValue": 5000,
      "cdif:physicalDataType": "xsd:decimal",
      "cdi:intendedDataType": "xsd:decimal",
      "cdif:role": "Dimension",
      "cdif:name": [
        "measurement_depth"
      ],
      "cdif:displayLabel": [
        "Measurement Depth"
      ],
      "cdi:simpleUnitOfMeasure": "m"
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/stationId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Identifier for the monitoring station",
      "schema:propertyID": [
        "station_id"
      ],
      "cdif:physicalDataType": "xsd:string",
      "cdi:intendedDataType": "xsd:string",
      "cdif:role": "Descriptor",
      "cdif:name": [
        "station_id"
      ],
      "schema:identifier": "ex:dataset/oceanTemp2025/var/stationId"
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/qcFlag",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "qc_flag",
      "schema:description": "QARTOD-style quality control flag for the temperature observation",
      "schema:propertyID": [
        "qc_flag"
      ],
      "cdif:physicalDataType": "xsd:integer",
      "cdi:intendedDataType": "xsd:integer",
      "cdif:role": "Attribute",
      "cdif:name": [
        "qc_flag"
      ],
      "cdif:displayLabel": [
        "QC flag"
      ],
      "cdif:qualifies": {
        "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
      }
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/sourceCruise",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "source_cruise",
      "schema:description": "Reference to the source cruise that produced this observation",
      "schema:propertyID": [
        "source_cruise"
      ],
      "cdif:physicalDataType": "xsd:string",
      "cdif:role": "ReferenceVariable",
      "cdif:name": [
        "source_cruise"
      ],
      "cdif:displayLabel": [
        "Source Cruise"
      ]
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Ocean temperature CSV",
      "schema:contentUrl": "https://example.org/downloads/ocean-temp-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdi:characterSet": "UTF-8",
      "schema:contentSize": "1.2 MB",
      "cdi:isDelimited": true,
      "cdi:delimiter": ",",
      "cdi:hasHeader": true,
      "cdi:headerRowCount": 1,
      "cdi:skipRows": 0,
      "cdi:skipBlankRows": true,
      "cdi:commentPrefix": "#",
      "cdi:quoteCharacter": "\"",
      "cdi:trim": "Both",
      "cdif:hasPhysicalMapping": [
        {
          "cdif:index": 0,
          "cdif:physicalDataType": "String",
          "cdi:length": 20,
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/stationId"
          }
        },
        {
          "cdif:index": 1,
          "cdif:physicalDataType": "Numeric",
          "cdif:format": "0.0",
          "cdi:scale": 1,
          "cdi:decimalPositions": 1,
          "cdi:nullSequence": "-999.9",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/measurementDepth"
          }
        },
        {
          "cdif:index": 2,
          "cdif:physicalDataType": "Numeric",
          "cdif:format": "0.00",
          "cdi:scale": 2,
          "cdi:decimalPositions": 2,
          "cdi:nullSequence": "-999.99",
          "cdi:defaultValue": "NaN",
          "cdi:minimumLength": 1,
          "cdi:maximumLength": 10,
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
          }
        },
        {
          "cdif:index": 3,
          "cdif:physicalDataType": "Integer",
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/qcFlag"
          }
        },
        {
          "cdif:index": 4,
          "cdif:physicalDataType": "String",
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/sourceCruise"
          }
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Ocean temperature NetCDF cube",
      "schema:contentUrl": "https://example.org/downloads/ocean-temp-2025.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "cdi:characterSet": "UTF-8",
      "schema:contentSize": "240.0 MB",
      "cdif:hasPhysicalMapping": [
        {
          "cdif:physicalDataType": "float32",
          "cdi:locator": "/measurements/seaWaterTemperature",
          "cdi:nullSequence": "NaN",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
          }
        },
        {
          "cdif:physicalDataType": "float32",
          "cdi:locator": "/coordinates/depth",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/measurementDepth"
          }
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:dataset/oceanTemp2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Ocean Temperature Monitoring Data",
  "schema:identifier": "https://doi.org/10.1234/ocean-temp-2025",
  "schema:url": "https://example.org/datasets/ocean-temp-2025",
  "schema:dateModified": "2025-09-01",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:subjectOf": {
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "@id": "ex:dataset/oceanTemp2025/metadata",
    "schema:about": {
      "@id": "ex:dataset/oceanTemp2025"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ]
  },
  "schema:variableMeasured": [
    {
      "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sea_water_temperature",
      "schema:alternateName": [
        "sst",
        "TEMPST01"
      ],
      "schema:description": "Temperature of sea water at measurement depth",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Sea Water Temperature",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/",
          "schema:inDefinedTermSet": "http://vocab.nerc.ac.uk/collection/P01/"
        },
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        },
        "TEMPST01"
      ],
      "schema:unitText": "degrees Celsius",
      "schema:unitCode": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C",
        "schema:inDefinedTermSet": "http://qudt.org/vocab/unit/"
      },
      "schema:minValue": -2.0,
      "schema:maxValue": 35.5,
      "schema:measurementTechnique": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "CTD sensor",
        "schema:identifier": "https://example.org/techniques/ctd"
      },
      "schema:url": "https://example.org/datasets/ocean-temp-2025/variables/sea_water_temperature",
      "schema:identifier": "ex:dataset/oceanTemp2025/var/seaWaterTemp",
      "cdif:physicalDataType": "xsd:decimal",
      "cdi:intendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "cdif:name": [
        "sea_water_temperature"
      ],
      "cdif:displayLabel": [
        "Sea Water Temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C",
        "schema:inDefinedTermSet": "http://qudt.org/vocab/unit/"
      },
      "cdi:simpleUnitOfMeasure": "Cel",
      "cdif:uses_Concept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        },
        "sea-water-temperature",
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Sea water temperature",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/measurementDepth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measurement_depth",
      "schema:description": "Depth below sea surface at which temperature was recorded",
      "schema:propertyID": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Depth",
          "schema:identifier": "http://vocab.nerc.ac.uk/collection/P01/current/ADEPZZ01/"
        }
      ],
      "schema:unitText": "meters",
      "schema:unitCode": "MTR",
      "schema:minValue": 0,
      "schema:maxValue": 5000,
      "cdif:physicalDataType": "xsd:decimal",
      "cdi:intendedDataType": "xsd:decimal",
      "cdif:role": "Dimension",
      "cdif:name": [
        "measurement_depth"
      ],
      "cdif:displayLabel": [
        "Measurement Depth"
      ],
      "cdi:simpleUnitOfMeasure": "m"
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/stationId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Identifier for the monitoring station",
      "schema:propertyID": [
        "station_id"
      ],
      "cdif:physicalDataType": "xsd:string",
      "cdi:intendedDataType": "xsd:string",
      "cdif:role": "Descriptor",
      "cdif:name": [
        "station_id"
      ],
      "schema:identifier": "ex:dataset/oceanTemp2025/var/stationId"
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/qcFlag",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "qc_flag",
      "schema:description": "QARTOD-style quality control flag for the temperature observation",
      "schema:propertyID": [
        "qc_flag"
      ],
      "cdif:physicalDataType": "xsd:integer",
      "cdi:intendedDataType": "xsd:integer",
      "cdif:role": "Attribute",
      "cdif:name": [
        "qc_flag"
      ],
      "cdif:displayLabel": [
        "QC flag"
      ],
      "cdif:qualifies": {
        "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
      }
    },
    {
      "@id": "ex:dataset/oceanTemp2025/var/sourceCruise",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "source_cruise",
      "schema:description": "Reference to the source cruise that produced this observation",
      "schema:propertyID": [
        "source_cruise"
      ],
      "cdif:physicalDataType": "xsd:string",
      "cdif:role": "ReferenceVariable",
      "cdif:name": [
        "source_cruise"
      ],
      "cdif:displayLabel": [
        "Source Cruise"
      ]
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Ocean temperature CSV",
      "schema:contentUrl": "https://example.org/downloads/ocean-temp-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdi:characterSet": "UTF-8",
      "schema:contentSize": "1.2 MB",
      "cdi:isDelimited": true,
      "cdi:delimiter": ",",
      "cdi:hasHeader": true,
      "cdi:headerRowCount": 1,
      "cdi:skipRows": 0,
      "cdi:skipBlankRows": true,
      "cdi:commentPrefix": "#",
      "cdi:quoteCharacter": "\"",
      "cdi:trim": "Both",
      "cdif:hasPhysicalMapping": [
        {
          "cdif:index": 0,
          "cdif:physicalDataType": "String",
          "cdi:length": 20,
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/stationId"
          }
        },
        {
          "cdif:index": 1,
          "cdif:physicalDataType": "Numeric",
          "cdif:format": "0.0",
          "cdi:scale": 1,
          "cdi:decimalPositions": 1,
          "cdi:nullSequence": "-999.9",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/measurementDepth"
          }
        },
        {
          "cdif:index": 2,
          "cdif:physicalDataType": "Numeric",
          "cdif:format": "0.00",
          "cdi:scale": 2,
          "cdi:decimalPositions": 2,
          "cdi:nullSequence": "-999.99",
          "cdi:defaultValue": "NaN",
          "cdi:minimumLength": 1,
          "cdi:maximumLength": 10,
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
          }
        },
        {
          "cdif:index": 3,
          "cdif:physicalDataType": "Integer",
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/qcFlag"
          }
        },
        {
          "cdif:index": 4,
          "cdif:physicalDataType": "String",
          "cdi:isRequired": false,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/sourceCruise"
          }
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Ocean temperature NetCDF cube",
      "schema:contentUrl": "https://example.org/downloads/ocean-temp-2025.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "cdi:characterSet": "UTF-8",
      "schema:contentSize": "240.0 MB",
      "cdif:hasPhysicalMapping": [
        {
          "cdif:physicalDataType": "float32",
          "cdi:locator": "/measurements/seaWaterTemperature",
          "cdi:nullSequence": "NaN",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/seaWaterTemp"
          }
        },
        {
          "cdif:physicalDataType": "float32",
          "cdi:locator": "/coordinates/depth",
          "cdi:isRequired": true,
          "cdif:formats_InstanceVariable": {
            "@id": "ex:dataset/oceanTemp2025/var/measurementDepth"
          }
        }
      ]
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/dataset/oceanTemp2025> a schema1:Dataset ;
    schema1:dateModified "2025-09-01" ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:StructuredDataSet,
                schema1:DataDownload ;
            cdi:characterSet "UTF-8" ;
            schema1:contentSize "240.0 MB" ;
            schema1:contentUrl "https://example.org/downloads/ocean-temp-2025.nc" ;
            schema1:encodingFormat "application/x-netcdf" ;
            schema1:name "Ocean temperature NetCDF cube" ;
            cdif:hasPhysicalMapping [ cdi:isRequired true ;
                    cdi:locator "/coordinates/depth" ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/measurementDepth> ;
                    cdif:physicalDataType "float32" ],
                [ cdi:isRequired true ;
                    cdi:locator "/measurements/seaWaterTemperature" ;
                    cdi:nullSequence "NaN" ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/seaWaterTemp> ;
                    cdif:physicalDataType "float32" ] ],
        [ a cdi:PhysicalDataSet,
                cdi:TabularTextDataSet,
                schema1:DataDownload ;
            cdi:characterSet "UTF-8" ;
            cdi:commentPrefix "#" ;
            cdi:delimiter "," ;
            cdi:hasHeader true ;
            cdi:headerRowCount 1 ;
            cdi:isDelimited true ;
            cdi:quoteCharacter "\"" ;
            cdi:skipBlankRows true ;
            cdi:skipRows 0 ;
            cdi:trim "Both" ;
            schema1:contentSize "1.2 MB" ;
            schema1:contentUrl "https://example.org/downloads/ocean-temp-2025.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "Ocean temperature CSV" ;
            cdif:hasPhysicalMapping [ cdi:isRequired false ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/qcFlag> ;
                    cdif:index 3 ;
                    cdif:physicalDataType "Integer" ],
                [ cdi:isRequired false ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/sourceCruise> ;
                    cdif:index 4 ;
                    cdif:physicalDataType "String" ],
                [ cdi:isRequired true ;
                    cdi:length 20 ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/stationId> ;
                    cdif:index 0 ;
                    cdif:physicalDataType "String" ],
                [ cdi:decimalPositions 1 ;
                    cdi:isRequired true ;
                    cdi:nullSequence "-999.9" ;
                    cdi:scale 1 ;
                    cdif:format "0.0" ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/measurementDepth> ;
                    cdif:index 1 ;
                    cdif:physicalDataType "Numeric" ],
                [ cdi:decimalPositions 2 ;
                    cdi:defaultValue "NaN" ;
                    cdi:isRequired false ;
                    cdi:maximumLength 10 ;
                    cdi:minimumLength 1 ;
                    cdi:nullSequence "-999.99" ;
                    cdi:scale 2 ;
                    cdif:format "0.00" ;
                    cdif:formats_InstanceVariable <https://example.org/dataset/oceanTemp2025/var/seaWaterTemp> ;
                    cdif:index 2 ;
                    cdif:physicalDataType "Numeric" ] ] ;
    schema1:identifier "https://doi.org/10.1234/ocean-temp-2025" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Ocean Temperature Monitoring Data" ;
    schema1:subjectOf <https://example.org/dataset/oceanTemp2025/metadata> ;
    schema1:url "https://example.org/datasets/ocean-temp-2025" ;
    schema1:variableMeasured <https://example.org/dataset/oceanTemp2025/var/measurementDepth>,
        <https://example.org/dataset/oceanTemp2025/var/qcFlag>,
        <https://example.org/dataset/oceanTemp2025/var/seaWaterTemp>,
        <https://example.org/dataset/oceanTemp2025/var/sourceCruise>,
        <https://example.org/dataset/oceanTemp2025/var/stationId> .

<https://example.org/dataset/oceanTemp2025/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/data_description/2.0> ;
    schema1:about <https://example.org/dataset/oceanTemp2025> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/dataset/oceanTemp2025/var/qcFlag> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    cdi:intendedDataType "xsd:integer" ;
    schema1:description "QARTOD-style quality control flag for the temperature observation" ;
    schema1:name "qc_flag" ;
    schema1:propertyID "qc_flag" ;
    cdif:displayLabel "QC flag" ;
    cdif:name "qc_flag" ;
    cdif:physicalDataType "xsd:integer" ;
    cdif:qualifies <https://example.org/dataset/oceanTemp2025/var/seaWaterTemp> ;
    cdif:role "Attribute" .

<https://example.org/dataset/oceanTemp2025/var/sourceCruise> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Reference to the source cruise that produced this observation" ;
    schema1:name "source_cruise" ;
    schema1:propertyID "source_cruise" ;
    cdif:displayLabel "Source Cruise" ;
    cdif:name "source_cruise" ;
    cdif:physicalDataType "xsd:string" ;
    cdif:role "ReferenceVariable" .

<https://example.org/dataset/oceanTemp2025/var/stationId> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    cdi:intendedDataType "xsd:string" ;
    schema1:description "Identifier for the monitoring station" ;
    schema1:identifier "ex:dataset/oceanTemp2025/var/stationId" ;
    schema1:name "station_id" ;
    schema1:propertyID "station_id" ;
    cdif:name "station_id" ;
    cdif:physicalDataType "xsd:string" ;
    cdif:role "Descriptor" .

<https://example.org/dataset/oceanTemp2025/var/measurementDepth> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    cdi:intendedDataType "xsd:decimal" ;
    cdi:simpleUnitOfMeasure "m" ;
    schema1:description "Depth below sea surface at which temperature was recorded" ;
    schema1:maxValue 5000 ;
    schema1:minValue 0 ;
    schema1:name "measurement_depth" ;
    schema1:propertyID [ a schema1:DefinedTerm ;
            schema1:identifier "http://vocab.nerc.ac.uk/collection/P01/current/ADEPZZ01/" ;
            schema1:name "Depth" ] ;
    schema1:unitCode "MTR" ;
    schema1:unitText "meters" ;
    cdif:displayLabel "Measurement Depth" ;
    cdif:name "measurement_depth" ;
    cdif:physicalDataType "xsd:decimal" ;
    cdif:role "Dimension" .

<https://example.org/dataset/oceanTemp2025/var/seaWaterTemp> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    cdi:intendedDataType "xsd:decimal" ;
    cdi:simpleUnitOfMeasure "Cel" ;
    schema1:alternateName "TEMPST01",
        "sst" ;
    schema1:description "Temperature of sea water at measurement depth" ;
    schema1:identifier "ex:dataset/oceanTemp2025/var/seaWaterTemp" ;
    schema1:maxValue 3.55e+01 ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:identifier "https://example.org/techniques/ctd" ;
            schema1:name "CTD sensor" ] ;
    schema1:minValue -2e+00 ;
    schema1:name "sea_water_temperature" ;
    schema1:propertyID [ a schema1:DefinedTerm ;
            schema1:identifier "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/" ;
            schema1:inDefinedTermSet "http://vocab.nerc.ac.uk/collection/P01/" ;
            schema1:name "Sea Water Temperature" ],
        <http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/>,
        "TEMPST01" ;
    schema1:unitCode [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:inDefinedTermSet "http://qudt.org/vocab/unit/" ;
            schema1:name "degree Celsius" ] ;
    schema1:unitText "degrees Celsius" ;
    schema1:url "https://example.org/datasets/ocean-temp-2025/variables/sea_water_temperature" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:inDefinedTermSet "http://qudt.org/vocab/unit/" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea Water Temperature" ;
    cdif:name "sea_water_temperature" ;
    cdif:physicalDataType "xsd:decimal" ;
    cdif:role "Measure" ;
    cdif:uses_Concept [ a schema1:DefinedTerm ;
            schema1:identifier "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/" ;
            schema1:name "Sea water temperature" ],
        <http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/>,
        "sea-water-temperature" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Data Description properties
description: Additional constraints for CDIF data description level. Recommends (but
  does not require) cdif:physicalDataType on variableMeasured items, and adds distribution-level
  properties for file characterization (cdi:characterSet). File size is schema:contentSize
  and the checksum is spdx:checksum, both defined on every distribution.
type: object
properties:
  '@context':
    type: object
    description: 'Additional JSON-LD namespace prefixes used by the data description
      properties: cdi (DDI-CDI) and cdif. Discovery''s prefixes (geosparql, dqv) are
      declared by the Discovery profile, which uses them.'
    properties:
      schema:
        const: http://schema.org/
      dcterms:
        const: http://purl.org/dc/terms/
      dcat:
        const: http://www.w3.org/ns/dcat#
      prov:
        const: http://www.w3.org/ns/prov#
      spdx:
        const: http://spdx.org/rdf/terms#
      skos:
        const: http://www.w3.org/2004/02/skos/core#
      time:
        const: http://www.w3.org/2006/time#
      xsd:
        const: http://www.w3.org/2001/XMLSchema#
      rdf:
        const: http://www.w3.org/1999/02/22-rdf-syntax-ns#
      odrl:
        const: http://www.w3.org/ns/odrl/2/
      dqv:
        const: http://www.w3.org/ns/dqv#
      geosparql:
        const: http://www.opengis.net/ont/geosparql#
      cdi:
        const: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
      cdif:
        const: https://w3id.org/cdif/
      wd:
        const: https://www.wikidata.org/entity/
  cdif:has_PrimaryKey:
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifKey/schema.yaml
    - description: object reference via URI or URI fragment to a cdif:PrimaryKey defined
        elsewhere in the same document
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    description: 'Primary key of the dataset: a cdif:PrimaryKey whose cdif:isComposedOf
      is an ordered list of cdi:InstanceVariables (from schema:variableMeasured) that
      uniquely identify each data instance. Named cdif:hasPrimaryKey until 2026-12-01;
      renamed to match cdif:has_ForeignKey and the structure-level cdif:has_PrimaryKey.'
  cdif:statistics:
    type: array
    description: "**Dataset-scope** summary statistics \u2014 statistics that describe
      the dataset as a whole rather than any single variable (e.g. row count, dataset-wide
      totals, table-level checksums). Each entry is a cdi:Statistics bundle (one or
      more Statistic value objects) or a cdi:StatisticsCollection; inline or @id-reference
      to one declared elsewhere. cdif: namespaced \u2014 DDI-CDI has no `statistics`
      association from a dataset; this is a CDIF attachment property reserved for
      genuinely dataset-scope aggregates.\nPer-variable statistics MUST NOT appear
      here \u2014 they belong under `schema:variableMeasured[i].cdif:isDescribedBy_StatisticsCollection`,
      which is the direct JSON mapping of the DDI-CDI `InstanceVariable \u2192 isDescribedBy
      \u2192 StatisticsCollection` association. As a consequence, entries under `cdif:statistics`
      MUST NOT carry `cdif:appliesTo` (Statistics) or `cdif:indexedBy` (StatisticsCollection);
      those properties are the marker of a per-variable stat and require the variable-anchored
      path."
    items:
      anyOf:
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifStatistics/schema.yaml
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
  schema:subjectOf:
    properties:
      dcterms:conformsTo:
        type: array
        items:
          description: uri for specifications that this metadata record conforms to
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
  schema:variableMeasured:
    type: array
    items:
      allOf:
      - type: object
        description: All variableMeasured items at data description level must have
          an @id so physical mappings can reference them. cdif:physicalDataType is
          optional but recommended.
        properties:
          '@id':
            type: string
            description: URI identifier for this variable, used as the target of cdif:formats_InstanceVariable
              references in physical mappings.
        required:
        - '@id'
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/schema.yaml
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/schema.yaml
      - type: object
        description: At the Data Description profile level, InstanceVariables may
          also carry substantive and sentinel value domains directly (in profiles
          that introduce a RepresentedVariable - e.g., CDIFDataStructureProfile -
          these properties live on the RepresentedVariable instead and are disallowed
          here).
        properties:
          cdi:takesSentinelValuesFrom:
            type: array
            items:
              anyOf:
              - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifValueDomain/schema.yaml#/$defs/SentinelValueDomain
              - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
            description: Sentinel (missing / not-applicable) value domain(s) for this
              variable (RepresentedVariable.takesSentinelValuesFrom).
          cdi:takesSubstantiveValuesFrom:
            anyOf:
            - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifValueDomain/schema.yaml#/$defs/SubstantiveValueDomain
            - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
            description: The substantive value domain for this variable - the set
              of valid, meaningful values (RepresentedVariable.takesSubstantiveValuesFrom).
  schema:distribution:
    description: 'Each schema:DataDownload distribution item SHOULD additionally be
      typed as cdi:PhysicalDataSet or one of its subclasses (cdi:TabularTextDataSet,
      cdi:StructuredDataSet). schema:WebAPI distribution items do not require a cdi:
      dataset type. Not enforced at schema level (the merge with cdifCore and cdifManifest
      drops the @type constraint at profile resolution); consider a SHACL rule if
      runtime enforcement is needed.'
    type: array
    items:
      allOf:
      - if:
          properties:
            '@type':
              contains:
                const: schema:DataDownload
        then:
          properties:
            cdif:hasPhysicalMapping:
              type: array
              description: 'Per-field physical mappings linking the variables measured
                by this DataDownload distribution to their physical representation
                in the file - column index, format, physical data type, null sequence,
                etc. Each item is a cdifPhysicalMapping; an item typed cdif:TextMapping
                or cdif:LocatorMapping is also held to that specialization (cdifTextMapping
                for tabular text, cdifLocatorMapping for structured data). Dispatch
                is on @type, not anyOf: with anyOf, a TextMapping matched the open
                base branch and its own properties were never checked (review K2,
                2026-12-01).'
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
            cdi:characterSet:
              type: string
              description: The character set used in the distribution (e.g., UTF-8,
                ASCII).
      - if:
          properties:
            '@type':
              contains:
                const: cdi:TabularTextDataSet
        then:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularTextDataSet/schema.yaml
      - if:
          properties:
            '@type':
              contains:
                const: cdi:StructuredDataSet
        then:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifStructuredDataSet/schema.yaml
      - if:
          properties:
            '@type':
              contains:
                const: schema:WebAPI
        then:
          properties:
            schema:potentialAction:
              items:
                properties:
                  schema:result:
                    properties:
                      cdif:hasPhysicalMapping:
                        type: array
                        description: Per-field physical mappings for the API response
                          - the response is another physical realization of the dataset's
                          variables. Each item is a cdifPhysicalMapping, held to cdifTextMapping
                          / cdifLocatorMapping when typed as one.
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
                      cdi:characterSet:
                        type: string
                        description: The character set used in the API response (e.g.,
                          UTF-8).
required:
- schema:variableMeasured
if:
  required:
  - schema:variableMeasured
  properties:
    schema:variableMeasured:
      type: array
      minItems: 1
then:
  required:
  - schema:subjectOf
  properties:
    schema:subjectOf:
      required:
      - dcterms:conformsTo
      properties:
        dcterms:conformsTo:
          contains:
            type: object
            required:
            - '@id'
            additionalProperties: false
            properties:
              '@id':
                const: https://w3id.org/cdif/data_description/2.0
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifDataDescription
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-07'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "spdx": "http://spdx.org/rdf/terms#",
    "xas": "cdif:xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "prov": "http://www.w3.org/ns/prov#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ada": "https://ada.astromat.org/metadata/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/context.jsonld)

## Sources

* [CDIF](https://cdif.codata.org/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifDataDescription`

