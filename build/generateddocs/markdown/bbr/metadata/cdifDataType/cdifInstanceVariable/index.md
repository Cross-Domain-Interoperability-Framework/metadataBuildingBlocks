
# CDIF Instance Variable (Schema)

`cdif.bbr.metadata.cdifDataType.cdifInstanceVariable` *v0.2*

Profile of cdi:InstanceVariable / schema:PropertyValue used as a member of a schema:variableMeasured array. Adds DDI-CDI properties (cdif:physicalDataType, cdif:role, cdif:simpleUnitOfMeasure, cdif:usesConcept, cdif:qualifies) on top of schemaorgProperties/variableMeasured and ddiProperties/ddicdiInstanceVariable. Accepts a single node, an unwrapped @graph array of nodes (OGC pipeline), or a JSON-LD document with @context and @graph.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## CDIF Instance Variable

Profile of `cdi:InstanceVariable` / `schema:PropertyValue` for use as a member of a `schema:variableMeasured` array. Composes the base [variableMeasured](../../schemaorgProperties/variableMeasured/) building block with the DDI-CDI properties of `InstanceVariable` and its `RepresentedVariable` superclass.

The BB accepts three shapes interchangeably:

1. a single CDIF Instance Variable node;
2. an unwrapped array of such nodes (OGC pipeline `@graph` form);
3. a full JSON-LD document with `@context` and `@graph`.

### Property scope

The schema carries **all `InstanceVariable`-own and `RepresentedVariable`-own properties** from the DDI-CDI class hierarchy (`ConceptualVariable → RepresentedVariable → InstanceVariable`). Properties inherited from `ConceptualVariable` and above (`descriptiveText`, `unitOfMeasureKind`, `definition`, `displayLabel`, `name`, `measures`, `takesSentinel/SubstantiveConceptsFrom`, `uses`-as-Concept, …) are **not** included — the conceptual layer is described separately.

**InstanceVariable-own:**

- **@type** — must include `cdi:InstanceVariable` (and, as a `schema:PropertyValue`, that type too)
- **cdif:physicalDataType** — physical data type concept (string, URI reference, or DefinedTerm)
- **cdif:role** — role in a data structure (`UnitIdentifier`, `Measure`, `Attribute`, `Dimension`, `Descriptor`, `ReferenceVariable`)
- **cdif:function** — immutable characteristic (geographic designator, weight, temporal designation, …)
- **cdif:platformType** — application / technical system context the variable was realized in
- **cdif:source** — provenance reference
- **cdif:isDescribedByStatisticsCollection** — the `StatisticsCollection` of summary / category statistics for this variable (target-suffixed: `isDescribedBy` is polymorphic in DDI-CDI)

**RepresentedVariable-own:**

- **cdif:hasIntendedDataType** — intended data type, independent of physical representation
- **cdif:describedUnitOfMeasure** — unit of measure as a controlled-vocabulary entry
- **cdif:simpleUnitOfMeasure** — unit of measure as a plain string / URI / DefinedTerm
- **cdif:takesSentinelValuesFrom** — sentinel (missing / not-applicable) value domain(s) — `cdifValueDomain`
- **cdif:takesSubstantiveValuesFrom** — substantive value domain — `cdifValueDomain`

**CDIF extensions:**

- **cdif:usesConcept** — the concept(s) this variable measures or represents (was `cdif:uses` until 2026-12-01)
- **cdif:qualifies** — `@id` reference to another instance variable; used when `cdif:role` is `Attribute`

### Data Structure profile constraint

When a dataset's distribution carries `cdif:isStructuredBy` (CDIF **Data Structure** profile), the `RepresentedVariable`-own properties above live on the referenced `RepresentedVariable` and are reached from the InstanceVariable via `cdif:isDefinedByRepresentedVariable` — they must **not** be duplicated on the InstanceVariable. The Data Structure profile disallows them on `schema:variableMeasured` items for that reason. In the plain **Data Description** profile (no `cdif:isStructuredBy`), they may be carried directly on the InstanceVariable.

### Dependencies

- [variableMeasured](../../schemaorgProperties/variableMeasured/) — base variable measured properties
- [cdifValueDomain](../cdifValueDomain/) — substantive / sentinel value domains
- [cdifStatistics](../cdifStatistics/) — `StatisticsCollection` target of `cdif:isDescribedByStatisticsCollection`
- [definedTerm](../../schemaorgProperties/definedTerm/) — controlled vocabulary term

## Examples

### Minimal CDIF Instance Variable
Single schema:PropertyValue + cdi:InstanceVariable node carrying
@type, @id, schema:name, cdif:definition and
cdif:takesSubstantiveValuesFrom.

Nothing here is required by the model. Canonical ddicdiInstanceVariable
requires only @type -- all six of its attributes and all three of its
associations have a lower bound of 0 in the DDI-CDI XMI -- and this block
adds no required list of its own. "Minimal" therefore means the smallest
set that describes a variable usefully, not the smallest set that
validates; an InstanceVariable carrying @type alone is legal.

Earlier text here claimed the block "inherits ddicdiInstanceVariable's
required list: @type, cdi:name, cdi:definition,
cdif:takesSubstantiveValuesFrom" and attributed it to a
CdifInstanceVariableNode shape. Four things were wrong: there is no such
required list to inherit, no shape of that name exists in any rules.shacl,
and the prefixes were stale -- the example carried cdif:name and
cdif:definition, not cdi: (cdif:name was itself dropped for schema:name on
2026-12-14). It also omitted schema:name, which the example
does carry. The one shape that does target cdi:InstanceVariable here is
cdifd:CDIFxasInstanceVariableShape, and it constrains the FORM of
cdif:physicalDataType rather than requiring any property.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "@id": "ex:var/temperature",
  "schema:name": "temperature",
  "cdif:definition": "Air temperature measurement.",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "ex:value-domain/decimal"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "@id": "ex:var/temperature",
  "schema:name": "temperature",
  "cdif:definition": "Air temperature measurement.",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "ex:value-domain/decimal"
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/var/temperature> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "temperature" ;
    cdif:definition "Air temperature measurement." ;
    cdif:takesSubstantiveValuesFrom <https://example.org/value-domain/decimal> .


```


### Complete CDIF Instance Variable (XAS)
Implementation of Schema.org PropertyValue as value for variableMeasured
property, adding cdi:InstanceVariable type and several other DDI-CDI
properties. From the X-Ray Absorption profile testing corpus, with two
InstanceVariables in an @graph and a parent schema:Dataset that references
them via schema:variableMeasured.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xas": "https://w3id.org/cdif/xas/"
  },
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "@id": "xas:monochromatorEnergy",
  "schema:name": "energy",
  "schema:alternateName": [
    "Monochromator energy"
  ],
  "schema:description": "Incident photon energy selected by the monochromator during the XAS scan.",
  "schema:propertyID": [
    {
      "@id": "xas:monochromatorEnergyConcept"
    }
  ],
  "schema:unitText": "eV",
  "schema:identifier": "https://w3id.org/cdif/xas/monochromatorEnergy",
  "cdif:displayLabel": [
    "Monochromator energy"
  ],
  "cdif:definition": "Incident photon energy selected by the monochromator during the XAS scan.",
  "cdif:physicalDataType": "xsd:decimal",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "ex:value-domain/decimal-eV"
  },
  "cdif:simpleUnitOfMeasure": "eV",
  "cdif:usesConcept": [
    {"@id": "xas:monochromatorEnergyConcept"}
  ],
  "cdif:role": "Attribute",
  "cdif:qualifies": {
    "@id": "ex:temperatureVariable"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "xas": "https://w3id.org/cdif/xas/",
      "skos": "http://www.w3.org/2004/02/skos/core#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "xas": "https://w3id.org/cdif/xas/"
    }
  ],
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "@id": "xas:monochromatorEnergy",
  "schema:name": "energy",
  "schema:alternateName": [
    "Monochromator energy"
  ],
  "schema:description": "Incident photon energy selected by the monochromator during the XAS scan.",
  "schema:propertyID": [
    {
      "@id": "xas:monochromatorEnergyConcept"
    }
  ],
  "schema:unitText": "eV",
  "schema:identifier": "https://w3id.org/cdif/xas/monochromatorEnergy",
  "cdif:displayLabel": [
    "Monochromator energy"
  ],
  "cdif:definition": "Incident photon energy selected by the monochromator during the XAS scan.",
  "cdif:physicalDataType": "xsd:decimal",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "ex:value-domain/decimal-eV"
  },
  "cdif:simpleUnitOfMeasure": "eV",
  "cdif:usesConcept": [
    {
      "@id": "xas:monochromatorEnergyConcept"
    }
  ],
  "cdif:role": "Attribute",
  "cdif:qualifies": {
    "@id": "ex:temperatureVariable"
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xas: <https://w3id.org/cdif/xas/> .

xas:monochromatorEnergy a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:alternateName "Monochromator energy" ;
    schema1:description "Incident photon energy selected by the monochromator during the XAS scan." ;
    schema1:identifier "https://w3id.org/cdif/xas/monochromatorEnergy" ;
    schema1:name "energy" ;
    schema1:propertyID xas:monochromatorEnergyConcept ;
    schema1:unitText "eV" ;
    cdif:definition "Incident photon energy selected by the monochromator during the XAS scan." ;
    cdif:displayLabel "Monochromator energy" ;
    cdif:physicalDataType "xsd:decimal" ;
    cdif:qualifies ex:temperatureVariable ;
    cdif:role "Attribute" ;
    cdif:simpleUnitOfMeasure "eV" ;
    cdif:takesSubstantiveValuesFrom <https://example.org/value-domain/decimal-eV> ;
    cdif:usesConcept xas:monochromatorEnergyConcept .


```


### CDIF Instance Variable with category statistics (DDI Codebook)
A categorical InstanceVariable exercising cdif:isDescribedByStatisticsCollection.
Derived from variable HH14 ("Language of the Questionnaire") of the MWI 2019 MICS
household record (DDI Codebook 2.5). Shows how DDI <catgry>/<catStat>/<sumStat>
map to CDIF: the categories become an enumerated value domain
(cdif:takesSubstantiveValuesFrom -> SubstantiveValueDomain -> EnumerationDomain ->
a skos:ConceptScheme code list), the "Sysmiss" missing category becomes a
SentinelValueDomain, and the summary + per-category frequencies become a
StatisticsCollection of cdi:Statistics (count/min/max, split by
cdif:computationBase) and cdi:CategoryStatistics (one per category, cdif:for
referencing the code-list concept).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "mics": "https://example.org/mics/mwi2019/"
  },
  "@id": "mics:var/HH14",
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "schema:name": "HH14",
  "schema:description": "Language of the household questionnaire. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH14. The value domains reference a shared skos:ConceptScheme code list by @id; in a full document that code list is a sibling @graph node (see the cdifCodelist profile). This InstanceVariable declares the value domains directly because it does NOT defer to a RepresentedVariable via cdif:isDefinedByRepresentedVariable.",
  "cdif:displayLabel": [
    "Language of the Questionnaire"
  ],
  "cdif:definition": "The language in which the household questionnaire was administered.",
  "cdif:physicalDataType": "xsd:integer",
  "cdif:role": "Measure",

  "cdif:takesSubstantiveValuesFrom": {
    "@id": "mics:var/HH14/valueDomain/substantive",
    "@type": [
      "cdif:SubstantiveValueDomain"
    ],
    "cdif:displayLabel": ["Valid language codes for HH14"],
    "cdif:takesValuesFrom": {
      "@id": "mics:var/HH14/enumerationDomain",
      "@type": [
        "cdif:EnumerationDomain"
      ],
      "schema:name": "MWI 2019 MICS questionnaire-language codes",
      "cdif:references": {
        "@id": "mics:codelist/HH14-language"
      }
    }
  },

  "cdif:takesSentinelValuesFrom": [
    {
      "@id": "mics:var/HH14/valueDomain/sentinel",
      "@type": [
        "cdif:SentinelValueDomain"
      ],
      "cdif:displayLabel": ["Missing-value codes for HH14"],
      "cdif:takesValuesFrom": {
        "@id": "mics:var/HH14/sentinelEnumerationDomain",
        "@type": [
          "cdif:EnumerationDomain"
        ],
        "schema:name": "MWI 2019 MICS system-missing code",
        "cdif:references": {
          "@id": "mics:codelist/HH14-missing"
        }
      }
    }
  ],

  "cdif:isDescribedByStatisticsCollection": {
    "@id": "mics:var/HH14/statistics",
    "@type": [
      "cdi:StatisticsCollection"
    ],
    "cdif:indexedBy": [
      {
        "@id": "mics:var/HH14"
      }
    ],
    "cdif:hasStatistics": [
      {
        "@id": "mics:var/HH14/statistics/count",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "count",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 25419,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "MissingOnly",
            "cdif:content": 1463,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/minimum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "minimum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 1,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/maximum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "maximum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 4,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/frequencies",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "frequency",
        "cdif:statistic": [
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ],
        "cdif:hasCategoryStatistics": [
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/1"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 108,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/2"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 21497,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/3"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 3739,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/4"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 75,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-missing/sysmiss"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "MissingOnly",
                "cdif:content": 1463,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "mics": "https://example.org/mics/mwi2019/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "mics": "https://example.org/mics/mwi2019/"
    }
  ],
  "@id": "mics:var/HH14",
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "schema:name": "HH14",
  "schema:description": "Language of the household questionnaire. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH14. The value domains reference a shared skos:ConceptScheme code list by @id; in a full document that code list is a sibling @graph node (see the cdifCodelist profile). This InstanceVariable declares the value domains directly because it does NOT defer to a RepresentedVariable via cdif:isDefinedByRepresentedVariable.",
  "cdif:displayLabel": [
    "Language of the Questionnaire"
  ],
  "cdif:definition": "The language in which the household questionnaire was administered.",
  "cdif:physicalDataType": "xsd:integer",
  "cdif:role": "Measure",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "mics:var/HH14/valueDomain/substantive",
    "@type": [
      "cdif:SubstantiveValueDomain"
    ],
    "cdif:displayLabel": [
      "Valid language codes for HH14"
    ],
    "cdif:takesValuesFrom": {
      "@id": "mics:var/HH14/enumerationDomain",
      "@type": [
        "cdif:EnumerationDomain"
      ],
      "schema:name": "MWI 2019 MICS questionnaire-language codes",
      "cdif:references": {
        "@id": "mics:codelist/HH14-language"
      }
    }
  },
  "cdif:takesSentinelValuesFrom": [
    {
      "@id": "mics:var/HH14/valueDomain/sentinel",
      "@type": [
        "cdif:SentinelValueDomain"
      ],
      "cdif:displayLabel": [
        "Missing-value codes for HH14"
      ],
      "cdif:takesValuesFrom": {
        "@id": "mics:var/HH14/sentinelEnumerationDomain",
        "@type": [
          "cdif:EnumerationDomain"
        ],
        "schema:name": "MWI 2019 MICS system-missing code",
        "cdif:references": {
          "@id": "mics:codelist/HH14-missing"
        }
      }
    }
  ],
  "cdif:isDescribedByStatisticsCollection": {
    "@id": "mics:var/HH14/statistics",
    "@type": [
      "cdi:StatisticsCollection"
    ],
    "cdif:indexedBy": [
      {
        "@id": "mics:var/HH14"
      }
    ],
    "cdif:hasStatistics": [
      {
        "@id": "mics:var/HH14/statistics/count",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "count",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 25419,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "MissingOnly",
            "cdif:content": 1463,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/minimum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "minimum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 1,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/maximum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "maximum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 4,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH14/statistics/frequencies",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "frequency",
        "cdif:statistic": [
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ],
        "cdif:hasCategoryStatistics": [
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/1"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 108,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/2"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 21497,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/3"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 3739,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-language/4"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 75,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH14-missing/sysmiss"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "MissingOnly",
                "cdif:content": 1463,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/mics/mwi2019/var/HH14> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Language of the household questionnaire. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH14. The value domains reference a shared skos:ConceptScheme code list by @id; in a full document that code list is a sibling @graph node (see the cdifCodelist profile). This InstanceVariable declares the value domains directly because it does NOT defer to a RepresentedVariable via cdif:isDefinedByRepresentedVariable." ;
    schema1:name "HH14" ;
    cdif:definition "The language in which the household questionnaire was administered." ;
    cdif:displayLabel "Language of the Questionnaire" ;
    cdif:isDescribedByStatisticsCollection <https://example.org/mics/mwi2019/var/HH14/statistics> ;
    cdif:physicalDataType "xsd:integer" ;
    cdif:role "Measure" ;
    cdif:takesSentinelValuesFrom <https://example.org/mics/mwi2019/var/HH14/valueDomain/sentinel> ;
    cdif:takesSubstantiveValuesFrom <https://example.org/mics/mwi2019/var/HH14/valueDomain/substantive> .

<https://example.org/mics/mwi2019/var/HH14/enumerationDomain> a cdif:EnumerationDomain ;
    schema1:name "MWI 2019 MICS questionnaire-language codes" ;
    cdif:references <https://example.org/mics/mwi2019/codelist/HH14-language> .

<https://example.org/mics/mwi2019/var/HH14/sentinelEnumerationDomain> a cdif:EnumerationDomain ;
    schema1:name "MWI 2019 MICS system-missing code" ;
    cdif:references <https://example.org/mics/mwi2019/codelist/HH14-missing> .

<https://example.org/mics/mwi2019/var/HH14/statistics> a cdi:StatisticsCollection ;
    cdif:hasStatistics <https://example.org/mics/mwi2019/var/HH14/statistics/count>,
        <https://example.org/mics/mwi2019/var/HH14/statistics/frequencies>,
        <https://example.org/mics/mwi2019/var/HH14/statistics/maximum>,
        <https://example.org/mics/mwi2019/var/HH14/statistics/minimum> ;
    cdif:indexedBy <https://example.org/mics/mwi2019/var/HH14> .

<https://example.org/mics/mwi2019/var/HH14/statistics/count> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "MissingOnly" ;
            cdif:content 1463 ;
            cdif:typeOfNumericValue "decimal" ],
        [ cdif:computationBase "Total" ;
            cdif:content 26882 ;
            cdif:typeOfNumericValue "decimal" ],
        [ cdif:computationBase "ValidOnly" ;
            cdif:content 25419 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "count" .

<https://example.org/mics/mwi2019/var/HH14/statistics/frequencies> a cdi:Statistics ;
    cdif:hasCategoryStatistics [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH14-language/1> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 108 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ],
        [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH14-language/2> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 21497 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ],
        [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH14-language/3> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 3739 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ],
        [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH14-language/4> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 75 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ],
        [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH14-missing/sysmiss> ;
            cdif:statistic [ cdif:computationBase "MissingOnly" ;
                    cdif:content 1463 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ] ;
    cdif:statistic [ cdif:computationBase "Total" ;
            cdif:content 26882 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "frequency" .

<https://example.org/mics/mwi2019/var/HH14/statistics/maximum> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 4 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "maximum" .

<https://example.org/mics/mwi2019/var/HH14/statistics/minimum> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 1 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "minimum" .

<https://example.org/mics/mwi2019/var/HH14/valueDomain/sentinel> a cdif:SentinelValueDomain ;
    cdif:displayLabel "Missing-value codes for HH14" ;
    cdif:takesValuesFrom <https://example.org/mics/mwi2019/var/HH14/sentinelEnumerationDomain> .

<https://example.org/mics/mwi2019/var/HH14/valueDomain/substantive> a cdif:SubstantiveValueDomain ;
    cdif:displayLabel "Valid language codes for HH14" ;
    cdif:takesValuesFrom <https://example.org/mics/mwi2019/var/HH14/enumerationDomain> .


```


### CDIF Instance Variable with category statistics (minimal, no missing)
The pared-down companion to the HH14 statistics example. Variable HH6
("Area", urban/rural) of the MWI 2019 MICS household record (DDI Codebook
2.5): a binary category with no missing values, so there is a substantive
value domain (2-concept code list) but no SentinelValueDomain. The
StatisticsCollection carries count/min/max plus one cdi:CategoryStatistics
per category; the category frequencies (3936 + 22946) reconcile with the
valid count (26882).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "mics": "https://example.org/mics/mwi2019/"
  },
  "@id": "mics:var/HH6",
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "schema:name": "HH6",
  "schema:description": "Area (urban/rural) of the household. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH6. Every case is valid (no missing category), so there is a substantive value domain but no sentinel value domain. The value domain references a shared skos:ConceptScheme code list by @id (a sibling @graph node in a full document).",
  "cdif:displayLabel": [
    "Area"
  ],
  "cdif:definition": "Whether the household is located in an urban or rural area.",
  "cdif:physicalDataType": "xsd:integer",
  "cdif:role": "Measure",

  "cdif:takesSubstantiveValuesFrom": {
    "@id": "mics:var/HH6/valueDomain/substantive",
    "@type": [
      "cdif:SubstantiveValueDomain"
    ],
    "cdif:displayLabel": ["Valid area codes for HH6"],
    "cdif:takesValuesFrom": {
      "@id": "mics:var/HH6/enumerationDomain",
      "@type": [
        "cdif:EnumerationDomain"
      ],
      "schema:name": "MWI 2019 MICS area codes",
      "cdif:references": {
        "@id": "mics:codelist/HH6-area"
      }
    }
  },

  "cdif:isDescribedByStatisticsCollection": {
    "@id": "mics:var/HH6/statistics",
    "@type": [
      "cdi:StatisticsCollection"
    ],
    "cdif:indexedBy": [
      {
        "@id": "mics:var/HH6"
      }
    ],
    "cdif:hasStatistics": [
      {
        "@id": "mics:var/HH6/statistics/count",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "count",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/minimum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "minimum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 1,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/maximum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "maximum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 2,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/frequencies",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "frequency",
        "cdif:statistic": [
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ],
        "cdif:hasCategoryStatistics": [
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH6-area/1"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 3936,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH6-area/2"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 22946,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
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
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "mics": "https://example.org/mics/mwi2019/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "mics": "https://example.org/mics/mwi2019/"
    }
  ],
  "@id": "mics:var/HH6",
  "@type": [
    "cdi:InstanceVariable",
    "schema:PropertyValue"
  ],
  "schema:name": "HH6",
  "schema:description": "Area (urban/rural) of the household. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH6. Every case is valid (no missing category), so there is a substantive value domain but no sentinel value domain. The value domain references a shared skos:ConceptScheme code list by @id (a sibling @graph node in a full document).",
  "cdif:displayLabel": [
    "Area"
  ],
  "cdif:definition": "Whether the household is located in an urban or rural area.",
  "cdif:physicalDataType": "xsd:integer",
  "cdif:role": "Measure",
  "cdif:takesSubstantiveValuesFrom": {
    "@id": "mics:var/HH6/valueDomain/substantive",
    "@type": [
      "cdif:SubstantiveValueDomain"
    ],
    "cdif:displayLabel": [
      "Valid area codes for HH6"
    ],
    "cdif:takesValuesFrom": {
      "@id": "mics:var/HH6/enumerationDomain",
      "@type": [
        "cdif:EnumerationDomain"
      ],
      "schema:name": "MWI 2019 MICS area codes",
      "cdif:references": {
        "@id": "mics:codelist/HH6-area"
      }
    }
  },
  "cdif:isDescribedByStatisticsCollection": {
    "@id": "mics:var/HH6/statistics",
    "@type": [
      "cdi:StatisticsCollection"
    ],
    "cdif:indexedBy": [
      {
        "@id": "mics:var/HH6"
      }
    ],
    "cdif:hasStatistics": [
      {
        "@id": "mics:var/HH6/statistics/count",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "count",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          },
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/minimum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "minimum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 1,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/maximum",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "maximum",
        "cdif:statistic": [
          {
            "cdif:computationBase": "ValidOnly",
            "cdif:content": 2,
            "cdif:typeOfNumericValue": "decimal"
          }
        ]
      },
      {
        "@id": "mics:var/HH6/statistics/frequencies",
        "@type": [
          "cdi:Statistics"
        ],
        "cdif:typeOfStatistic": "frequency",
        "cdif:statistic": [
          {
            "cdif:computationBase": "Total",
            "cdif:content": 26882,
            "cdif:typeOfNumericValue": "decimal"
          }
        ],
        "cdif:hasCategoryStatistics": [
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH6-area/1"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 3936,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@id": "mics:codelist/HH6-area/2"
            },
            "cdif:typeOfStatistic": "frequency",
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 22946,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/mics/mwi2019/var/HH6> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Area (urban/rural) of the household. Categorical variable from the MWI 2019 MICS household record; source DDI Codebook variable HH6. Every case is valid (no missing category), so there is a substantive value domain but no sentinel value domain. The value domain references a shared skos:ConceptScheme code list by @id (a sibling @graph node in a full document)." ;
    schema1:name "HH6" ;
    cdif:definition "Whether the household is located in an urban or rural area." ;
    cdif:displayLabel "Area" ;
    cdif:isDescribedByStatisticsCollection <https://example.org/mics/mwi2019/var/HH6/statistics> ;
    cdif:physicalDataType "xsd:integer" ;
    cdif:role "Measure" ;
    cdif:takesSubstantiveValuesFrom <https://example.org/mics/mwi2019/var/HH6/valueDomain/substantive> .

<https://example.org/mics/mwi2019/var/HH6/enumerationDomain> a cdif:EnumerationDomain ;
    schema1:name "MWI 2019 MICS area codes" ;
    cdif:references <https://example.org/mics/mwi2019/codelist/HH6-area> .

<https://example.org/mics/mwi2019/var/HH6/statistics> a cdi:StatisticsCollection ;
    cdif:hasStatistics <https://example.org/mics/mwi2019/var/HH6/statistics/count>,
        <https://example.org/mics/mwi2019/var/HH6/statistics/frequencies>,
        <https://example.org/mics/mwi2019/var/HH6/statistics/maximum>,
        <https://example.org/mics/mwi2019/var/HH6/statistics/minimum> ;
    cdif:indexedBy <https://example.org/mics/mwi2019/var/HH6> .

<https://example.org/mics/mwi2019/var/HH6/statistics/count> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "Total" ;
            cdif:content 26882 ;
            cdif:typeOfNumericValue "decimal" ],
        [ cdif:computationBase "ValidOnly" ;
            cdif:content 26882 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "count" .

<https://example.org/mics/mwi2019/var/HH6/statistics/frequencies> a cdi:Statistics ;
    cdif:hasCategoryStatistics [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH6-area/1> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 3936 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ],
        [ a cdi:CategoryStatistics ;
            cdif:for <https://example.org/mics/mwi2019/codelist/HH6-area/2> ;
            cdif:statistic [ cdif:computationBase "ValidOnly" ;
                    cdif:content 22946 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic "frequency" ] ;
    cdif:statistic [ cdif:computationBase "Total" ;
            cdif:content 26882 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "frequency" .

<https://example.org/mics/mwi2019/var/HH6/statistics/maximum> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 2 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "maximum" .

<https://example.org/mics/mwi2019/var/HH6/statistics/minimum> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 1 ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic "minimum" .

<https://example.org/mics/mwi2019/var/HH6/valueDomain/substantive> a cdif:SubstantiveValueDomain ;
    cdif:displayLabel "Valid area codes for HH6" ;
    cdif:takesValuesFrom <https://example.org/mics/mwi2019/var/HH6/enumerationDomain> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Instance Variable
type: object
properties:
  '@type':
    type: array
    description: Must include cdi:InstanceVariable. As a schema:variableMeasured item
      it also carries schema:PropertyValue, or schema:PropertyValueSpecification when
      it describes a specification (a permitted range, default or unit) rather than
      measured values; the variableMeasured block checks that half. Additional types
      may be included.
    items:
      type: string
    contains:
      const: cdi:InstanceVariable
  cdif:physicalDataType:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: identifier or name for the data type concept. Optional, but recommended.
    x-jsonld-id: https://w3id.org/cdif/physicalDataType
  cdif:role:
    type: string
    enum:
    - UnitIdentifier
    - Measure
    - Attribute
    - Dimension
    - Descriptor
    - ReferenceVariable
    description: Specifies the role this variable plays in a data structure. UnitIdentifier
      names the unit a row describes; Measure holds observed/derived values; Attribute
      qualifies an observation; Dimension addresses a cell in a multi-dimensional
      cube; Descriptor names the variable that a Reference column records values for
      (long format); ReferenceVariable holds those recorded values. Within a data
      structure, the type of the component that references this variable governs (UnitIdentifier
      = cdi:IdentifierComponent, Measure = cdi:MeasureComponent, Attribute = cdi:AttributeComponent,
      Dimension = cdi:DimensionComponent, Descriptor = cdi:VariableDescriptorComponent,
      ReferenceVariable = cdi:VariableValueComponent), and cdif:role should agree
      with it. It is kept because it is the only role carrier in a Data Description
      record that has no structure (review F5).
    x-jsonld-id: https://w3id.org/cdif/role
  cdif:simpleUnitOfMeasure:
    description: The unit in which the data values are measured (kg, pound, euro),
      expressed as a simple string, in cases where no additional information is available
      (in the legacy system) or needed (as in the case of broad agreement within the
      community of use [i.e., ISO country codes, currencies, etc. in SDMX]). Which
      unit property to use -- a variable typed both schema:PropertyValue and cdi:InstanceVariable
      (the usual schema:variableMeasured item) states its unit with schema:unitText
      / schema:unitCode, and this property may also appear, since the model is open-world;
      a cdi:InstanceVariable that is not also a schema:PropertyValue uses this property
      (review F3).
    type: string
    x-jsonld-id: https://w3id.org/cdif/simpleUnitOfMeasure
  cdif:displayLabel:
    type: array
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/skosProperties/skosConcept/schema.yaml#/$defs/LanguageTaggedValue
    minItems: 1
    description: 'Human-readable display label(s) for the variable, for when the one
      plain-string schema:name is not enough: each a plain string or a language-tagged
      value ({"@value", "@language"}). The same property as a RepresentedVariable''s
      cdif:displayLabel. Declared here since 2026-12-14; until then examples carried
      it and nothing validated it. A variable''s name is schema:name, not cdif:name.'
    x-jsonld-id: https://w3id.org/cdif/displayLabel
  cdif:usesConcept:
    type: array
    items:
      $ref: '#/$defs/cdifConceptOrTermOrString'
    description: 'The concept(s) this variable measures or represents -- a string,
      an @id reference, a schema:DefinedTerm or an inline skos:Concept. Narrower than
      schema:propertyID, which names the property a PropertyValue states; no RDF subproperty
      axiom is declared. Not a link to a RepresentedVariable: that is cdif:isDefinedByRepresentedVariable.
      The same property as a RepresentedVariable''s and a UnitType''s cdif:usesConcept;
      this was cdif:uses until 2026-12-01 (review F4).'
    x-jsonld-id: https://w3id.org/cdif/usesConcept
  cdif:isDefinedByRepresentedVariable:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    description: 'The RepresentedVariable this InstanceVariable instantiates. A reference
      only (@id, nothing else): the point of the link is that the represented-variable-level
      properties are defined once on the RepresentedVariable and NOT duplicated here,
      so an inline copy would defeat it. The equivalent link within a data structure
      is cdif:isDefinedByRepresentedVariable on cdifDataStructureComponent -- it means
      something wider: it accepts an InstanceVariable as well (in DDI-CDI an InstanceVariable
      IS a RepresentedVariable), and accepts one inline, because a structure may define
      a variable that exists nowhere else. This property stays narrow: the RepresentedVariable
      an InstanceVariable instantiates, by reference.'
    x-jsonld-id: https://w3id.org/cdif/isDefinedByRepresentedVariable
  cdif:function:
    type: array
    items:
      $ref: '#/$defs/cdifConceptOrTermOrString'
    description: Immutable characteristic of the variable such as geographic designator,
      weight, temporal designation, etc. (InstanceVariable.function).
    x-jsonld-id: https://w3id.org/cdif/function
  cdif:platformType:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: The application or technical system context in which the variable
      has been realized - typically a statistical processing package or processing
      environment (InstanceVariable.platformType).
    x-jsonld-id: https://w3id.org/cdif/platformType
  cdif:source:
    anyOf:
    - type: string
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    description: Reference capturing provenance information for this InstanceVariable
      (InstanceVariable.source).
    x-jsonld-id: https://w3id.org/cdif/source
  cdif:isDescribedByStatisticsCollection:
    description: "The StatisticsCollection holding summary / category statistics for
      this InstanceVariable (direct JSON mapping of the DDI-CDI `InstanceVariable.isDescribedBy
      \u2192 StatisticsCollection` association). cdif: namespaced and target-suffixed
      because the DDI-CDI isDescribedBy association is polymorphic. This is the canonical
      CDIF path for **per-variable** statistics; dataset-scope aggregates (row count
      etc.) go under `Dataset.cdif:statistics` instead."
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifStatistics/schema.yaml#/$defs/StatisticsCollection
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/isDescribedByStatisticsCollection
  cdif:describedUnitOfMeasure:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    description: 'The unit in which the data values are measured, expressed as a controlled-vocabulary
      entry (RepresentedVariable.describedUnitOfMeasure): one value, a string, an
      @id reference, a schema:DefinedTerm or an inline skos:Concept, as on a RepresentedVariable.
      A string is accepted since 2026-12-14; cdif:simpleUnitOfMeasure remains the
      property for a unit with no vocabulary behind it.'
    x-jsonld-id: https://w3id.org/cdif/describedUnitOfMeasure
  cdif:qualifies:
    description: Reference to the instance variable, defined for this dataset, that
      this attribute variable qualifies. For Data Description records with no data
      structure; within a structure, the cdi:AttributeComponent's cdif:qualifies governs,
      and this should agree with it (review G5).
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/qualifies
allOf:
- required:
  - '@type'
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/schema.yaml
- if:
    required:
    - cdif:role
    properties:
      cdif:role:
        const: Attribute
  then:
    required:
    - cdif:qualifies
- if:
    required:
    - cdif:isDefinedByRepresentedVariable
  then:
    properties:
      cdif:takesSubstantiveValuesFrom:
        not: true
        x-jsonld-id: https://w3id.org/cdif/takesSubstantiveValuesFrom
      cdif:takesSentinelValuesFrom:
        not: true
        x-jsonld-id: https://w3id.org/cdif/takesSentinelValuesFrom
      cdif:hasIntendedDataType:
        not: true
        x-jsonld-id: https://w3id.org/cdif/hasIntendedDataType
      cdif:describedUnitOfMeasure:
        not: true
        x-jsonld-id: https://w3id.org/cdif/describedUnitOfMeasure
      cdif:unitOfMeasureKind:
        not: true
        x-jsonld-id: https://w3id.org/cdif/unitOfMeasureKind
      cdif:measures:
        not: true
        x-jsonld-id: https://w3id.org/cdif/measures
      cdif:externalDefinition:
        not: true
        x-jsonld-id: https://w3id.org/cdif/externalDefinition
      cdif:usesConcept:
        not: true
        x-jsonld-id: https://w3id.org/cdif/usesConcept
      cdif:definition:
        not: true
        x-jsonld-id: https://w3id.org/cdif/definition
    description: When cdif:isDefinedByRepresentedVariable is present, the represented-variable-level
      properties live on that RepresentedVariable and may not be declared inline on
      the InstanceVariable.
$defs:
  cdifConceptOrTermOrString:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  schema: http://schema.org/
  spdx: http://spdx.org/rdf/terms#
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
  skos: http://www.w3.org/2004/02/skos/core#
  xas: https://w3id.org/cdif/xas/
  nxs: https://manual.nexusformat.org/classes/
  prov: http://www.w3.org/ns/prov#
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifInstanceVariable
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-14'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "cdif": "https://w3id.org/cdif/",
    "schema": "http://schema.org/",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "xas": "cdif:xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "prov": "http://www.w3.org/ns/prov#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifInstanceVariable/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)
* [schema.org/variableMeasured](https://schema.org/variableMeasured)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifInstanceVariable`

