
# CDIF Data Structure (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifDataStructure` *v0.1*

Data organization based on reusable data structure components.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### Minimal CDIF Data Structure
A minimal cdi:WideDataStructure as the root of the document, naming its
components. cdi:DataStructure itself is abstract and is never used in a
record.
#### json
```json
{
  "@context": {
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/observations",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/observations/comp/observationId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/observations/rv/observationId",
        "cdif:name": [
          "observation_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/observations/comp/observationValue",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/observations/rv/observationValue",
        "cdif:name": [
          "observation_value"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld",
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/observations",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/observations/comp/observationId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/observations/rv/observationId",
        "cdif:name": [
          "observation_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/observations/comp/observationValue",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/observations/rv/observationValue",
        "cdif:name": [
          "observation_value"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .

<https://example.org/struct/observations> a cdi:WideDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/observations/comp/observationId>,
        <https://example.org/struct/observations/comp/observationValue> .

<https://example.org/struct/observations/comp/observationId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/observations/rv/observationId> .

<https://example.org/struct/observations/comp/observationValue> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/observations/rv/observationValue> .

<https://example.org/struct/observations/rv/observationId> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "observation_id" .

<https://example.org/struct/observations/rv/observationValue> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:name "observation_value" .


```


### Complete CDIF Data Structure (Long)
A cdi:LongDataStructure exercising the array-level cardinality constraint:
exactly one IdentifierComponent (patient id), exactly one
VariableDescriptorComponent (the column naming which vital sign is in each
row), exactly one VariableValueComponent (the value column), plus one
optional AttributeComponent (observation timestamp) that cdif:qualifies the
value column. The cdif:PrimaryKey is given as a flat ordered array of three
@id-references to InstanceVariables — array order is position; no
ComponentPosition wrapper.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:LongDataStructure"
  ],
  "@id": "ex:struct/vitalsLong",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/patientId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/patientId",
        "cdif:name": [
          "patient_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:VariableDescriptorComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/measureName",
      "cdif:isDefinedByDescriptorVariable": {
        "@type": [
          "cdi:DescriptorVariable"
        ],
        "@id": "ex:struct/vitalsLong/dv/measureName",
        "cdif:name": [
          "measure_name"
        ],
        "cdif:hasValuesFrom": {
          "@type": [
            "cdi:DescriptorValueDomain"
          ],
          "@id": "ex:struct/vitalsLong/vd/measureName",
          "cdif:takesValuesFrom": [
            {
              "cdif:value": "heart_rate",
              "cdif:isDefinedBy": {
                "@id": "ex:struct/vitalsLong/rv/heartRate"
              }
            },
            {
              "cdif:value": "systolic_bp",
              "cdif:isDefinedBy": {
                "@id": "ex:struct/vitalsLong/rv/systolicBP"
              }
            }
          ]
        }
      },
      "cdif:refersTo": {
        "@id": "ex:struct/vitalsLong/comp/measureValue"
      }
    },
    {
      "@type": [
        "cdi:VariableValueComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/measureValue",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/measureValue",
        "cdif:name": [
          "measure_value"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
      }
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/observedAt",
      "cdif:qualifies": [
        {
          "@id": "ex:struct/vitalsLong/comp/measureValue"
        }
      ],
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/observedAt",
        "cdif:name": [
          "observed_at"
        ],
        "cdif:hasIntendedDataType": "xsd:dateTime"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/vitalsLong/pk",
    "cdif:isComposedOf": [
      {"@type": ["cdi:ComponentPosition"], "cdif:indexes": {"@id": "ex:var/patientId"}, "cdif:value": 1},
      {"@type": ["cdi:ComponentPosition"], "cdif:indexes": {"@id": "ex:var/measureName"}, "cdif:value": 2},
      {"@type": ["cdi:ComponentPosition"], "cdif:indexes": {"@id": "ex:var/observedAt"}, "cdif:value": 3}
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:LongDataStructure"
  ],
  "@id": "ex:struct/vitalsLong",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/patientId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/patientId",
        "cdif:name": [
          "patient_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:VariableDescriptorComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/measureName",
      "cdif:isDefinedByDescriptorVariable": {
        "@type": [
          "cdi:DescriptorVariable"
        ],
        "@id": "ex:struct/vitalsLong/dv/measureName",
        "cdif:name": [
          "measure_name"
        ],
        "cdif:hasValuesFrom": {
          "@type": [
            "cdi:DescriptorValueDomain"
          ],
          "@id": "ex:struct/vitalsLong/vd/measureName",
          "cdif:takesValuesFrom": [
            {
              "cdif:value": "heart_rate",
              "cdif:isDefinedBy": {
                "@id": "ex:struct/vitalsLong/rv/heartRate"
              }
            },
            {
              "cdif:value": "systolic_bp",
              "cdif:isDefinedBy": {
                "@id": "ex:struct/vitalsLong/rv/systolicBP"
              }
            }
          ]
        }
      },
      "cdif:refersTo": {
        "@id": "ex:struct/vitalsLong/comp/measureValue"
      }
    },
    {
      "@type": [
        "cdi:VariableValueComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/measureValue",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/measureValue",
        "cdif:name": [
          "measure_value"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
      }
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/vitalsLong/comp/observedAt",
      "cdif:qualifies": [
        {
          "@id": "ex:struct/vitalsLong/comp/measureValue"
        }
      ],
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsLong/rv/observedAt",
        "cdif:name": [
          "observed_at"
        ],
        "cdif:hasIntendedDataType": "xsd:dateTime"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/vitalsLong/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/patientId"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/measureName"
        },
        "cdif:value": 2
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/observedAt"
        },
        "cdif:value": 3
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/struct/vitalsLong> a cdi:LongDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/vitalsLong/comp/measureName>,
        <https://example.org/struct/vitalsLong/comp/measureValue>,
        <https://example.org/struct/vitalsLong/comp/observedAt>,
        <https://example.org/struct/vitalsLong/comp/patientId> ;
    cdif:hasPrimaryKey <https://example.org/struct/vitalsLong/pk> .

<https://example.org/struct/vitalsLong/comp/measureName> a cdi:VariableDescriptorComponent ;
    cdif:isDefinedByDescriptorVariable <https://example.org/struct/vitalsLong/dv/measureName> ;
    cdif:refersTo <https://example.org/struct/vitalsLong/comp/measureValue> .

<https://example.org/struct/vitalsLong/comp/observedAt> a cdi:AttributeComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/observedAt> ;
    cdif:qualifies <https://example.org/struct/vitalsLong/comp/measureValue> .

<https://example.org/struct/vitalsLong/comp/patientId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/patientId> .

<https://example.org/struct/vitalsLong/dv/measureName> a cdi:DescriptorVariable ;
    cdif:hasValuesFrom <https://example.org/struct/vitalsLong/vd/measureName> ;
    cdif:name "measure_name" .

<https://example.org/struct/vitalsLong/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/measureName> ;
            cdif:value 2 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/observedAt> ;
            cdif:value 3 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/patientId> ;
            cdif:value 1 ] .

<https://example.org/struct/vitalsLong/rv/measureValue> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:name "measure_value" .

<https://example.org/struct/vitalsLong/rv/observedAt> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:dateTime" ;
    cdif:name "observed_at" .

<https://example.org/struct/vitalsLong/rv/patientId> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "patient_id" .

<https://example.org/struct/vitalsLong/vd/measureName> a cdi:DescriptorValueDomain ;
    cdif:takesValuesFrom [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/systolicBP> ;
            cdif:value "systolic_bp" ],
        [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/heartRate> ;
            cdif:value "heart_rate" ] .

<https://example.org/struct/vitalsLong/comp/measureValue> a cdi:VariableValueComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/measureValue> .


```


### Complete CDIF Data Structure (Dimensional)
A cdi:DimensionalDataStructure describing a sales cube. Three
DimensionComponents form the addressing axes (country, quarter, product
category), one MeasureComponent holds the sales amount, and one
AttributeComponent (currency) qualifies the measure. The cdif:PrimaryKey
composes the three dimension variables — together they uniquely address
each cell in the cube.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ex": "https://example.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#"
  },
  "@type": [
    "cdi:DimensionalDataStructure"
  ],
  "@id": "ex:struct/salesCube",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/country",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/country",
        "cdif:name": [
          "country"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/quarter",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/quarter",
        "cdif:name": [
          "quarter"
        ],
        "cdif:hasIntendedDataType": "xsd:gYearMonth"
      }
    },
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/productCategory",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/productCategory",
        "cdif:name": [
          "product_category"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/salesCube/comp/salesAmount",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/salesAmount",
        "cdif:name": [
          "sales_amount"
        ],
        "cdif:simpleUnitOfMeasure": "USD",
        "cdif:hasIntendedDataType": "xsd:decimal"
      },
      "cdif:semantic": [
        {
          "@id": "https://example.org/vocab/measure/monetary-total",
          "@type": [
            "skos:Concept"
          ],
          "skos:prefLabel": "Monetary Total",
          "skos:definition": "Total monetary value of sales.",
          "skos:notation": "monetary-total",
          "skos:inScheme": {
            "@id": "https://example.org/vocab/measure"
          }
        }
      ]
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/salesCube/comp/currency",
      "cdif:qualifies": [
        {
          "@id": "ex:struct/salesCube/comp/salesAmount"
        }
      ],
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/currency",
        "cdif:name": [
          "currency"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/salesCube/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/country"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/quarter"
        },
        "cdif:value": 2
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/productCategory"
        },
        "cdif:value": 3
      }
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "ex": "https://example.org/",
      "skos": "http://www.w3.org/2004/02/skos/core#"
    }
  ],
  "@type": [
    "cdi:DimensionalDataStructure"
  ],
  "@id": "ex:struct/salesCube",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/country",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/country",
        "cdif:name": [
          "country"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/quarter",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/quarter",
        "cdif:name": [
          "quarter"
        ],
        "cdif:hasIntendedDataType": "xsd:gYearMonth"
      }
    },
    {
      "@type": [
        "cdi:DimensionComponent"
      ],
      "@id": "ex:struct/salesCube/comp/productCategory",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/productCategory",
        "cdif:name": [
          "product_category"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/salesCube/comp/salesAmount",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/salesAmount",
        "cdif:name": [
          "sales_amount"
        ],
        "cdif:simpleUnitOfMeasure": "USD",
        "cdif:hasIntendedDataType": "xsd:decimal"
      },
      "cdif:semantic": [
        {
          "@id": "https://example.org/vocab/measure/monetary-total",
          "@type": [
            "skos:Concept"
          ],
          "skos:prefLabel": "Monetary Total",
          "skos:definition": "Total monetary value of sales.",
          "skos:notation": "monetary-total",
          "skos:inScheme": {
            "@id": "https://example.org/vocab/measure"
          }
        }
      ]
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/salesCube/comp/currency",
      "cdif:qualifies": [
        {
          "@id": "ex:struct/salesCube/comp/salesAmount"
        }
      ],
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/salesCube/rv/currency",
        "cdif:name": [
          "currency"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/salesCube/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/country"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/quarter"
        },
        "cdif:value": 2
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/productCategory"
        },
        "cdif:value": 3
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/struct/salesCube> a cdi:DimensionalDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/salesCube/comp/country>,
        <https://example.org/struct/salesCube/comp/currency>,
        <https://example.org/struct/salesCube/comp/productCategory>,
        <https://example.org/struct/salesCube/comp/quarter>,
        <https://example.org/struct/salesCube/comp/salesAmount> ;
    cdif:hasPrimaryKey <https://example.org/struct/salesCube/pk> .

<https://example.org/struct/salesCube/comp/country> a cdi:DimensionComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/salesCube/rv/country> .

<https://example.org/struct/salesCube/comp/currency> a cdi:AttributeComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/salesCube/rv/currency> ;
    cdif:qualifies <https://example.org/struct/salesCube/comp/salesAmount> .

<https://example.org/struct/salesCube/comp/productCategory> a cdi:DimensionComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/salesCube/rv/productCategory> .

<https://example.org/struct/salesCube/comp/quarter> a cdi:DimensionComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/salesCube/rv/quarter> .

<https://example.org/struct/salesCube/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/productCategory> ;
            cdif:value 3 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/quarter> ;
            cdif:value 2 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/country> ;
            cdif:value 1 ] .

<https://example.org/struct/salesCube/rv/country> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "country" .

<https://example.org/struct/salesCube/rv/currency> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "currency" .

<https://example.org/struct/salesCube/rv/productCategory> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "product_category" .

<https://example.org/struct/salesCube/rv/quarter> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:gYearMonth" ;
    cdif:name "quarter" .

<https://example.org/struct/salesCube/rv/salesAmount> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:name "sales_amount" ;
    cdif:simpleUnitOfMeasure "USD" .

<https://example.org/vocab/measure/monetary-total> a skos:Concept ;
    skos:definition "Total monetary value of sales." ;
    skos:inScheme <https://example.org/vocab/measure> ;
    skos:notation "monetary-total" ;
    skos:prefLabel "Monetary Total" .

<https://example.org/struct/salesCube/comp/salesAmount> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/salesCube/rv/salesAmount> ;
    cdif:semantic <https://example.org/vocab/measure/monetary-total> .


```


### Complete CDIF Data Structure (Wide)
A cdi:WideDataStructure for a patient-vitals wide table: one
IdentifierComponent (patientId) identifies the row, three
MeasureComponents hold systolic BP, diastolic BP, and heart rate as
separate columns, and one AttributeComponent (observedAt) attaches the
measurement time to the row. The cdif:PrimaryKey is a single-element
array — wide-format rows are uniquely identified by patientId alone.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/vitalsWide",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/patientId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/patientId",
        "cdif:name": [
          "patient_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/systolicBP",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/systolicBP",
        "cdif:name": [
          "systolic_bp"
        ],
        "cdif:simpleUnitOfMeasure": "mmHg",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/diastolicBP",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/diastolicBP",
        "cdif:name": [
          "diastolic_bp"
        ],
        "cdif:simpleUnitOfMeasure": "mmHg",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/heartRate",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/heartRate",
        "cdif:name": [
          "heart_rate"
        ],
        "cdif:simpleUnitOfMeasure": "bpm",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/observedAt",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/observedAt",
        "cdif:name": [
          "observed_at"
        ],
        "cdif:hasIntendedDataType": "xsd:dateTime"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/vitalsWide/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/patientId"
        },
        "cdif:value": 1
      }
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/vitalsWide",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/patientId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/patientId",
        "cdif:name": [
          "patient_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/systolicBP",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/systolicBP",
        "cdif:name": [
          "systolic_bp"
        ],
        "cdif:simpleUnitOfMeasure": "mmHg",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/diastolicBP",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/diastolicBP",
        "cdif:name": [
          "diastolic_bp"
        ],
        "cdif:simpleUnitOfMeasure": "mmHg",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/heartRate",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/heartRate",
        "cdif:name": [
          "heart_rate"
        ],
        "cdif:simpleUnitOfMeasure": "bpm",
        "cdif:hasIntendedDataType": "xsd:integer"
      }
    },
    {
      "@type": [
        "cdi:AttributeComponent"
      ],
      "@id": "ex:struct/vitalsWide/comp/observedAt",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/vitalsWide/rv/observedAt",
        "cdif:name": [
          "observed_at"
        ],
        "cdif:hasIntendedDataType": "xsd:dateTime"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:struct/vitalsWide/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/patientId"
        },
        "cdif:value": 1
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/struct/vitalsWide> a cdi:WideDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/vitalsWide/comp/diastolicBP>,
        <https://example.org/struct/vitalsWide/comp/heartRate>,
        <https://example.org/struct/vitalsWide/comp/observedAt>,
        <https://example.org/struct/vitalsWide/comp/patientId>,
        <https://example.org/struct/vitalsWide/comp/systolicBP> ;
    cdif:hasPrimaryKey <https://example.org/struct/vitalsWide/pk> .

<https://example.org/struct/vitalsWide/comp/diastolicBP> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/diastolicBP> .

<https://example.org/struct/vitalsWide/comp/heartRate> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/heartRate> .

<https://example.org/struct/vitalsWide/comp/observedAt> a cdi:AttributeComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/observedAt> .

<https://example.org/struct/vitalsWide/comp/patientId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/patientId> .

<https://example.org/struct/vitalsWide/comp/systolicBP> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/systolicBP> .

<https://example.org/struct/vitalsWide/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/patientId> ;
            cdif:value 1 ] .

<https://example.org/struct/vitalsWide/rv/diastolicBP> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:integer" ;
    cdif:name "diastolic_bp" ;
    cdif:simpleUnitOfMeasure "mmHg" .

<https://example.org/struct/vitalsWide/rv/heartRate> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:integer" ;
    cdif:name "heart_rate" ;
    cdif:simpleUnitOfMeasure "bpm" .

<https://example.org/struct/vitalsWide/rv/observedAt> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:dateTime" ;
    cdif:name "observed_at" .

<https://example.org/struct/vitalsWide/rv/patientId> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "patient_id" .

<https://example.org/struct/vitalsWide/rv/systolicBP> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:integer" ;
    cdif:name "systolic_bp" ;
    cdif:simpleUnitOfMeasure "mmHg" .


```


### Foreign key referencing a primary key in another dataset.
A cdi:WideDataStructure whose siteId is a foreign key into a separate
sites dataset. The cdif:ForeignKey composes that variable through a
cdi:ComponentPosition wrapper and names its target with
cdif:references — the property that distinguishes a foreign key from a
cdif:PrimaryKey, and which a foreign key cannot omit.

This is the first cdif:ForeignKey instance in the register. Its
required cdif:references had no example and no negative test, so the
constraint had never been shown to accept a valid case.
#### json
```json
{
  "@context": {
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/measurements",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/measurements/comp/siteId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/measurements/rv/siteId",
        "cdif:name": [
          "site_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/measurements/comp/temperature",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/measurements/rv/temperature",
        "cdif:name": [
          "temperature_c"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
      }
    }
  ],
  "cdif:hasForeignKey": [
    {
      "@type": [
        "cdif:ForeignKey"
      ],
      "@id": "ex:struct/measurements/fk/site",
      "cdif:isComposedOf": [
        {
          "@type": [
            "cdi:ComponentPosition"
          ],
          "@id": "ex:struct/measurements/fk/site/pos/1",
          "cdif:indexes": {
            "@id": "ex:struct/measurements/rv/siteId"
          },
          "cdif:value": 1
        }
      ],
      "cdif:references": {
        "@id": "ex:struct/sites/pk/siteId"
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
      "cdif": "https://w3id.org/cdif/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld",
    {
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdi:WideDataStructure"
  ],
  "@id": "ex:struct/measurements",
  "cdif:hasDataStructureComponent": [
    {
      "@type": [
        "cdi:IdentifierComponent"
      ],
      "@id": "ex:struct/measurements/comp/siteId",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/measurements/rv/siteId",
        "cdif:name": [
          "site_id"
        ],
        "cdif:hasIntendedDataType": "xsd:string"
      }
    },
    {
      "@type": [
        "cdi:MeasureComponent"
      ],
      "@id": "ex:struct/measurements/comp/temperature",
      "cdif:isDefinedByRepresentedVariable": {
        "@type": [
          "cdi:RepresentedVariable"
        ],
        "@id": "ex:struct/measurements/rv/temperature",
        "cdif:name": [
          "temperature_c"
        ],
        "cdif:hasIntendedDataType": "xsd:decimal"
      }
    }
  ],
  "cdif:hasForeignKey": [
    {
      "@type": [
        "cdif:ForeignKey"
      ],
      "@id": "ex:struct/measurements/fk/site",
      "cdif:isComposedOf": [
        {
          "@type": [
            "cdi:ComponentPosition"
          ],
          "@id": "ex:struct/measurements/fk/site/pos/1",
          "cdif:indexes": {
            "@id": "ex:struct/measurements/rv/siteId"
          },
          "cdif:value": 1
        }
      ],
      "cdif:references": {
        "@id": "ex:struct/sites/pk/siteId"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/struct/measurements> a cdi:WideDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/measurements/comp/siteId>,
        <https://example.org/struct/measurements/comp/temperature> ;
    cdif:hasForeignKey <https://example.org/struct/measurements/fk/site> .

<https://example.org/struct/measurements/comp/siteId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/measurements/rv/siteId> .

<https://example.org/struct/measurements/comp/temperature> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/measurements/rv/temperature> .

<https://example.org/struct/measurements/fk/site> a cdif:ForeignKey ;
    cdif:isComposedOf <https://example.org/struct/measurements/fk/site/pos/1> ;
    cdif:references <https://example.org/struct/sites/pk/siteId> .

<https://example.org/struct/measurements/fk/site/pos/1> a cdi:ComponentPosition ;
    cdif:indexes <https://example.org/struct/measurements/rv/siteId> ;
    cdif:value 1 .

<https://example.org/struct/measurements/rv/temperature> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:name "temperature_c" .

<https://example.org/struct/measurements/rv/siteId> a cdi:RepresentedVariable ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:name "site_id" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: DDI-CDI Data Structure
description: Adds data-structure description to a CDIF metadata record. Defines the
  three data-structure layouts ($defs DimensionalDataStructure / LongDataStructure
  / WideDataStructure, plus the supporting Component / Key / RepresentedVariable types).
  A distribution attaches a structure via cdif:isStructuredBy on its schema:DataDownload
  item; the structure value is one of the three layouts. cdi:DataStructure is abstract
  and never appears in a record. Metadata records must declare conformance to cdif/data_structure/2.0.
type: object
properties:
  '@context':
    type: object
    description: JSON-LD namespace prefixes for data structure description.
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
      sf:
        const: http://www.opengis.net/ont/sf#
      cdi:
        const: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
      cdif:
        const: https://w3id.org/cdif/
      wd:
        const: https://www.wikidata.org/entity/
if:
  required:
  - '@type'
  properties:
    '@type':
      type: array
      contains:
        enum:
        - cdi:DataStructure
        - cdi:DimensionalDataStructure
        - cdi:LongDataStructure
        - cdi:WideDataStructure
then:
  description: 'Standalone data-structure object (one of the three layouts). The structure
    is the subject of the record, not something attached to downloadable data, so
    no schema:DataDownload appears: a distribution here would be describing a different
    resource than the one the record is about.'
  allOf:
  - anyOf:
    - $ref: '#/$defs/DimensionalDataStructure'
    - $ref: '#/$defs/LongDataStructure'
    - $ref: '#/$defs/WideDataStructure'
  - not:
      required:
      - schema:distribution
else:
  description: A CDIF dataset described by a data structure. Must declare conformance
    to data_structure/2.0 and attach the structure to a distribution.
  required:
  - schema:subjectOf
  - schema:distribution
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
                const: https://w3id.org/cdif/data_structure/2.0
    schema:distribution:
      type: array
      contains:
        anyOf:
        - $ref: '#/$defs/StructuredDataDownload'
        - $ref: '#/$defs/WebAPIWithStructuredResult'
        - $ref: '#/$defs/DistributionWithStructuredParts'
      items:
        type: object
        properties:
          cdif:isStructuredBy:
            $ref: '#/$defs/IsStructuredByProperty'
            x-jsonld-id: https://w3id.org/cdif/isStructuredBy
          schema:hasPart:
            type: array
            items:
              type: object
              properties:
                cdif:isStructuredBy:
                  $ref: '#/$defs/IsStructuredByProperty'
                  x-jsonld-id: https://w3id.org/cdif/isStructuredBy
          schema:potentialAction:
            type: array
            items:
              type: object
              properties:
                schema:result:
                  type: object
                  properties:
                    cdif:isStructuredBy:
                      $ref: '#/$defs/IsStructuredByProperty'
                      x-jsonld-id: https://w3id.org/cdif/isStructuredBy
  allOf:
  - if:
      required:
      - schema:distribution
      properties:
        schema:distribution:
          type: array
          contains:
            type: object
            required:
            - schema:hasPart
    then:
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
                    const: https://w3id.org/cdif/manifest/2.0
$defs:
  IsStructuredByProperty:
    anyOf:
    - $ref: '#/$defs/IsStructuredByValue'
    - type: array
      minItems: 1
      items:
        $ref: '#/$defs/IsStructuredByValue'
  IsStructuredByValue:
    description: Reusable data-structure description for this distribution. One of
      the three layouts (Dimensional, Long, Wide) as an inline definition, or an @id
      reference to one declared elsewhere in the document or published at a resolvable
      URI. (A profile may further require the inline form via SHACL.)
    anyOf:
    - $ref: '#/$defs/DimensionalDataStructure'
    - $ref: '#/$defs/LongDataStructure'
    - $ref: '#/$defs/WideDataStructure'
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
  StructuredDataDownload:
    type: object
    required:
    - '@type'
    - cdif:isStructuredBy
    properties:
      '@type':
        type: array
        contains:
          const: schema:DataDownload
  DistributionWithStructuredParts:
    type: object
    required:
    - schema:hasPart
    properties:
      schema:hasPart:
        type: array
        contains:
          type: object
          required:
          - cdif:isStructuredBy
  WebAPIWithStructuredResult:
    type: object
    required:
    - schema:potentialAction
    properties:
      schema:potentialAction:
        type: array
        contains:
          type: object
          required:
          - schema:result
          properties:
            schema:result:
              $ref: '#/$defs/StructuredDataDownload'
  DimensionalDataStructure:
    type: object
    description: Structure of a dimensional data set (organized collection of multidimensional
      data). It is described by dimension, measure and attribute components.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdi:DimensionalDataStructure
        not:
          contains:
            const: cdi:DataStructure
        minItems: 1
      '@id':
        type: string
        description: Identifier for this DimensionalDataStructure node
      cdif:hasDataStructureComponent:
        type: array
        items:
          anyOf:
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/MeasureComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/AttributeComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/DimensionComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        contains:
          anyOf:
          - type: object
            required:
            - '@type'
            properties:
              '@type':
                type: array
                contains:
                  const: cdi:DimensionComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasDataStructureComponent
      cdif:usesDimensionGroup:
        type: array
        description: Groups of dimensions this structure uses, inline or by @id.
        items:
          anyOf:
          - $ref: '#/$defs/DimensionGroup'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/usesDimensionGroup
      cdif:hasPrimaryKey:
        description: 'Variables in the structure that uniquely identify a record:
          an inline cdif:PrimaryKey or an @id reference to one, so a dataset-level
          and a structure-level key can be one node (review IG-1.5-pkRef).'
        anyOf:
        - $ref: '#/$defs/PrimaryKey'
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://w3id.org/cdif/hasPrimaryKey
      cdif:hasForeignKey:
        description: Variables whose values identify records in a different dataset.
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/ForeignKey'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasForeignKey
    required:
    - '@type'
    - cdif:hasDataStructureComponent
  LongDataStructure:
    type: object
    description: Structure of a long dataset (organized collection of long data).
      It is described by identifier, measure, attribute, variable descriptor and variable
      value components.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdi:LongDataStructure
        not:
          contains:
            const: cdi:DataStructure
        minItems: 1
      '@id':
        type: string
        description: Identifier for this LongDataStructure node
      cdif:hasDataStructureComponent:
        type: array
        description: 'A LongDataStructure must include exactly one IdentifierComponent,
          exactly one VariableDescriptorComponent, exactly one VariableValueComponent,
          plus zero or more AttributeComponents. Those three required components must
          be given inline: the schema recognises a component by its @type, which an
          @id reference does not carry, so a reference cannot count as one of them.
          AttributeComponents may be given inline or as @id references.'
        items:
          anyOf:
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/IdentifierComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/VariableDescriptorComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/VariableValueComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/AttributeComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        allOf:
        - contains:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/IdentifierComponent
          minContains: 1
          maxContains: 1
        - contains:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/VariableDescriptorComponent
          minContains: 1
          maxContains: 1
        - contains:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/VariableValueComponent
          minContains: 1
          maxContains: 1
        minItems: 3
        x-jsonld-id: https://w3id.org/cdif/hasDataStructureComponent
      cdif:hasPrimaryKey:
        description: 'Variables in the structure that uniquely identify a record:
          an inline cdif:PrimaryKey or an @id reference to one, so a dataset-level
          and a structure-level key can be one node (review IG-1.5-pkRef).'
        anyOf:
        - $ref: '#/$defs/PrimaryKey'
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://w3id.org/cdif/hasPrimaryKey
      cdif:hasForeignKey:
        description: Variables whose values identify records in a different dataset.
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/ForeignKey'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasForeignKey
    required:
    - '@type'
    - cdif:hasDataStructureComponent
  WideDataStructure:
    type: object
    description: Structure of a wide dataset (organized collection of wide data).
      It is described by identifier, measure and attribute components.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdi:WideDataStructure
        not:
          contains:
            const: cdi:DataStructure
        minItems: 1
      '@id':
        type: string
        description: Identifier for this WideDataStructure node
      cdif:hasDataStructureComponent:
        type: array
        items:
          anyOf:
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/IdentifierComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/MeasureComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/AttributeComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasDataStructureComponent
      cdif:hasPrimaryKey:
        description: 'Variables in the structure that uniquely identify a record:
          an inline cdif:PrimaryKey or an @id reference to one, so a dataset-level
          and a structure-level key can be one node (review IG-1.5-pkRef).'
        anyOf:
        - $ref: '#/$defs/PrimaryKey'
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://w3id.org/cdif/hasPrimaryKey
      cdif:hasForeignKey:
        description: Variables whose values identify records in a different dataset.
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/ForeignKey'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasForeignKey
    required:
    - '@type'
    - cdif:hasDataStructureComponent
  DimensionGroup:
    type: object
    description: A named set of dimensions that can be reused across dimensional structures.
      Its dimension components are also components of each structure that uses it.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdi:DimensionGroup
        minItems: 1
      '@id':
        type: string
        description: Identifier for this DimensionGroup node
      schema:identifier:
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
      cdif:name:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
          minItems: 1
        description: Human-understandable name of the group.
        x-jsonld-id: https://w3id.org/cdif/name
      cdif:hasDimensionComponent:
        type: array
        description: The dimension components in this group, inline or by @id.
        items:
          anyOf:
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataStructureComponent/schema.yaml#/$defs/DimensionComponent
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        x-jsonld-id: https://w3id.org/cdif/hasDimensionComponent
    required:
    - '@type'
    - cdif:hasDimensionComponent
  ForeignKey:
    type: object
    description: 'A set of variables whose values reference a primary key elsewhere.
      cdif:, not cdi:, throughout: this is a CDIF simplification, not the DDI-CDI
      shape. DDI-CDI composes a foreign key from cdi:ForeignKeyComponent nodes, each
      with cdi:correspondsTo and cdi:references; this form composes the variables
      directly, each carrying cdif:position. The prefix is what makes that divergence
      visible, and it matches the sibling cdif:PrimaryKey. Until 2026-09-05 the definition
      required ''cdif:isComposedOf'' while declaring ''cdi:isComposedOf'', so it could
      only be satisfied by an undeclared and therefore unconstrained property.'
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: cdif:ForeignKey
        minItems: 1
      '@id':
        type: string
        description: Identifier for this ForeignKey node
      cdif:isComposedOf:
        type: array
        minItems: 1
        description: 'Ordered list of cdi:ComponentPosition wrappers, one per key
          component, matching the sibling cdif:PrimaryKey. The position sits on the
          wrapper rather than on the variable, and that is load-bearing: an earlier
          form required cdif:position on the item itself, which made the objectReference
          branch unsatisfiable, because objectReference is sealed with additionalProperties
          false. A key could then only be written by inlining whole variables, duplicating
          what schema:variableMeasured already holds.'
        items:
          type: object
          description: cdi:ComponentPosition wrapper indexing one variable's position
            in the key.
          properties:
            '@type':
              type: array
              items:
                type: string
              contains:
                const: cdi:ComponentPosition
              minItems: 1
            '@id':
              type: string
              description: Identifier for this ComponentPosition node.
            cdif:indexes:
              description: The variable this position indexes -- an @id-reference
                to one declared elsewhere in the document, matching cdif:indexes on
                PrimaryKey. A key names variables that are defined once and referenced
                from the key, so an inline variable here would be a second copy of
                a node that already exists; framing inlines the target and the embedded
                copy then had to be told apart from authored content.
              $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
              x-jsonld-id: https://w3id.org/cdif/indexes
            cdif:value:
              type: integer
              minimum: 1
              default: 1
              description: 1-based position of this variable in the ordered key.
              x-jsonld-id: https://w3id.org/cdif/value
          required:
          - '@type'
          - cdif:indexes
          - cdif:value
        x-jsonld-id: https://w3id.org/cdif/isComposedOf
      cdif:references:
        description: references a primary key in a different dataset
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://w3id.org/cdif/references
    required:
    - '@type'
    - cdif:isComposedOf
    - cdif:references
  PrimaryKey:
    description: Set of variables that uniquely identify a data instance. The same
      cdif:PrimaryKey as cdif:hasPrimaryKey takes at dataset level, so a structure-level
      key and a dataset-level key can be one node referenced twice.
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifKey/schema.yaml
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifDataStructure
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-08'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdif": "https://w3id.org/cdif/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "spdx": "http://spdx.org/rdf/terms#",
    "xas": "cdif:xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "prov": "http://www.w3.org/ns/prov#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifDataStructure`

