
# CDIF Data Structure profile (Schema)

`cdif.bbr.metadata.profiles.cdifCompositeProfile.DiscoveryDataDescriptionStructure` *v0.1*

Extends the CDIF Data Description profile with full DDI-CDI structural complexity: data structures (DataStructure / Dimensional / Long / Wide), component subclasses (Identifier / Measure / Attribute / Dimension / VariableValue / VariableDescriptor), represented variables, and value domains. Distribution items are expected to carry cdif:isStructuredBy pointing at a Data Structure node.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# CDIF Data Structure profile

The **CDIF Data Structure profile** extends the [Data Description profile](../DiscoveryDataDescription/) with full DDI-CDI structural complexity. Use this profile when the catalog record must commit to *how* the data is organized — which variables play which role, what the keys are, what value domains constrain measurements — not just *which* variables are measured.

## What it adds beyond Data Description

- **Component subclasses.** [cdifDataStructureComponent](../../../cdifDataType/cdifDataStructureComponent/) defines `cdi:IdentifierComponent`, `cdi:MeasureComponent`, `cdi:AttributeComponent`, `cdi:DimensionComponent`, `cdi:VariableValueComponent`, and `cdi:VariableDescriptorComponent` as Node classes — the structural counterparts to the role values carried directly on InstanceVariables in the Data Description profile.
- **Polymorphic DataStructure root.** [cdifDataStructure](../../cdifProfile/cdifDataStructure/) carries the three layouts `cdi:DimensionalDataStructure`, `cdi:LongDataStructure`, and `cdi:WideDataStructure` (`cdi:DataStructure` is abstract and never types a structure in a record), plus shared structural types (`cdif:ForeignKey`, `cdif:PrimaryKey`, and the `cdi:ComponentPosition` wrappers both are composed of). A primary key is a `cdif:PrimaryKey` node referenced from `cdif:hasPrimaryKey`.
- **Represented variables and value domains.** [cdifRepresentedVariable](../../../cdifDataType/cdifRepresentedVariable/) and [cdifValueDomain](../../../cdifDataType/cdifValueDomain/) provide the conceptual variable definitions and substantive/sentinel value domains referenced from components.
- **Descriptor variable.** [cdifDescriptorVariable](../../../cdifDataType/cdifDescriptorVariable/) defines the `cdi:DescriptorVariable` + `cdi:DescriptorValueDomain` pattern that maps descriptor-column codes to the RepresentedVariables they name (long-format datasets).
- **Distribution is structured.** At least one `schema:distribution` item must carry `cdif:isStructuredBy` pointing at a Data Structure node — on a `schema:DataDownload`, on a part of a bundle (`schema:hasPart`), or on the download a `schema:WebAPI` action returns (Data Description allows it but does not require it). A dataset may also distribute documentation or a landing page, which have no structure to declare.
- **The component governs InstanceVariable role / qualifies.** `cdif:role` and `cdif:qualifies` may still be stated on items in `schema:variableMeasured`, but within a structure the component class type on `cdif:isStructuredBy` encodes the role, and `AttributeComponent.cdif:qualifies` encodes the qualifies relation. The variable's own values should agree with them; SHACL reports a role that disagrees with its component as a Warning.
- **Summary statistics.** `cdif:statistics` (inherited from Data Description via [cdifStatistics](../../../cdifDataType/cdifStatistics/)) carries one or more `cdi:Statistics` bundles or a `cdi:StatisticsCollection` describing computed summary values for the dataset's variables.

## Distribution typing rules

How a `schema:distribution` item is typed determines what else it must carry. The rules below come from the Data Description module (`schema:distribution.items.allOf` with `if/then`):

| `@type` includes... | `cdif:hasPhysicalMapping` | `cdif:isStructuredBy` |
|---|---|---|
| `cdi:TabularTextDataSet` | **required** | one of the three layouts (Long / Dimensional / Wide), inline or as an `@id`-only reference |
| `cdi:StructuredDataSet` | not required; where given, SHACL requires each entry to be a locator mapping (`cdif:locator`) | one of the three layouts, inline or as an `@id`-only reference |
| `cdi:PhysicalDataSet` only (no subclass) | not required | one of the three layouts, inline or as an `@id`-only reference |

The bare-`cdi:PhysicalDataSet` case is the "structure reuse" pattern: a dataset that points at a Data Structure node (defining RepresentedVariables + components) without committing to a specific physical file layout. Use this when the same conceptual structure is shared by multiple physical realizations, or when the physical layout is documented externally.

## Conformance

This profile composes [cdifCore](../../cdifProfile/cdifCore/), [cdifDiscovery](../../cdifProfile/cdifDiscovery/), [cdifDataDescription](../../cdifProfile/cdifDataDescription/) and [cdifDataStructure](../../cdifProfile/cdifDataStructure/), so a conforming record must carry `dcterms:conformsTo` URIs for all four:

- `https://w3id.org/cdif/core/2.0`
- `https://w3id.org/cdif/discovery/2.0`
- `https://w3id.org/cdif/data_description/2.0`
- `https://w3id.org/cdif/data_structure/2.0`

## When to use which profile

| Want to publish... | Use profile |
|---|---|
| Catalog record with `schema:variableMeasured` and roles, no structure commitment | [Data Description](../DiscoveryDataDescription/) |
| Wide table with simple measures | [Data Description](../DiscoveryDataDescription/) |
| Long-format data (descriptor + reference columns) | **CDIF Data Structure** |
| Dimensional / cube data | **CDIF Data Structure** |
| Anything where consumers need keys + components + value domains | **CDIF Data Structure** |

## Examples

### Minimal CDIF Data Structure Profile
Smallest valid Data Structure profile record: a wide-format patient
vitals dataset with two InstanceVariables (patientId as UnitIdentifier,
systolicBP as Measure) and a single distribution whose
cdif:isStructuredBy points by @id at a Data Structure node declared
elsewhere. The conformsTo array carries the three required URIs
(core/1.0, data_description/1.0, data_structure/1.0).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "ex": "https://example.org/",
    "prov": "http://www.w3.org/ns/prov#"
  },
  "@id": "ex:dataset/vitalsWide",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Patient vitals (wide table)",
  "schema:identifier": "https://doi.org/10.1234/vitals-wide-2025",
  "schema:dateModified": "2025-09-01",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/patientId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "patient_id",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsWide/rv/patientId"
      }
    },
    {
      "@id": "ex:var/systolicBP",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "systolic_bp",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsWide/rv/systolicBP"
      }
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "vitals.csv",
      "schema:contentUrl": "https://example.org/downloads/vitals.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isStructuredBy": {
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
              "schema:name": "patient_id",
              "cdif:definition": "Pseudonymous patient identifier.",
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
              "schema:name": "systolic_blood_pressure",
              "cdif:simpleUnitOfMeasure": "mmHg",
              "cdif:hasIntendedDataType": "xsd:decimal"
            }
          }
        ]
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/vitalsWide/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/vitalsWide"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_structure/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "ex": "https://example.org/",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:dataset/vitalsWide",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Patient vitals (wide table)",
  "schema:identifier": "https://doi.org/10.1234/vitals-wide-2025",
  "schema:dateModified": "2025-09-01",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/patientId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "patient_id",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsWide/rv/patientId"
      }
    },
    {
      "@id": "ex:var/systolicBP",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "systolic_bp",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsWide/rv/systolicBP"
      }
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "vitals.csv",
      "schema:contentUrl": "https://example.org/downloads/vitals.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isStructuredBy": {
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
              "schema:name": "patient_id",
              "cdif:definition": "Pseudonymous patient identifier.",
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
              "schema:name": "systolic_blood_pressure",
              "cdif:simpleUnitOfMeasure": "mmHg",
              "cdif:hasIntendedDataType": "xsd:decimal"
            }
          }
        ]
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/vitalsWide/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/vitalsWide"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_structure/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/dataset/vitalsWide> a schema1:Dataset ;
    schema1:dateModified "2025-09-01" ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                schema1:DataDownload ;
            schema1:contentUrl "https://example.org/downloads/vitals.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "vitals.csv" ;
            cdif:isStructuredBy <https://example.org/struct/vitalsWide> ] ;
    schema1:identifier "https://doi.org/10.1234/vitals-wide-2025" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Patient vitals (wide table)" ;
    schema1:subjectOf <https://example.org/dataset/vitalsWide/metadata> ;
    schema1:variableMeasured <https://example.org/var/patientId>,
        <https://example.org/var/systolicBP> .

<https://example.org/dataset/vitalsWide/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/data_structure/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about <https://example.org/dataset/vitalsWide> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/struct/vitalsWide> a cdi:WideDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/vitalsWide/comp/patientId>,
        <https://example.org/struct/vitalsWide/comp/systolicBP> .

<https://example.org/struct/vitalsWide/comp/patientId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/patientId> .

<https://example.org/struct/vitalsWide/comp/systolicBP> a cdi:MeasureComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/systolicBP> .

<https://example.org/var/patientId> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "patient_id" ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/patientId> .

<https://example.org/var/systolicBP> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "systolic_bp" ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsWide/rv/systolicBP> .

<https://example.org/struct/vitalsWide/rv/patientId> a cdi:RepresentedVariable ;
    schema1:name "patient_id" ;
    cdif:definition "Pseudonymous patient identifier." ;
    cdif:hasIntendedDataType "xsd:string" .

<https://example.org/struct/vitalsWide/rv/systolicBP> a cdi:RepresentedVariable ;
    schema1:name "systolic_blood_pressure" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:simpleUnitOfMeasure "mmHg" .


```


### Complete CDIF Data Structure Profile (Long format)
Fully-described long-format vital-signs dataset. Four InstanceVariables
in schema:variableMeasured cover the four cdif:role values used by
long-format data: UnitIdentifier (patientId), Descriptor (measureName),
ReferenceVariable (measureValue), Attribute (observedAt, qualifying
measureValue). The Dataset's cdif:hasPrimaryKey composes patientId +
measureName + observedAt as an ordered array. The distribution item is
typed as cdi:TabularTextDataSet + cdi:PhysicalDataSet, carries CSVW
physical layout properties, and inlines a full cdi:LongDataStructure
via cdif:isStructuredBy — the structure carries all four components
(matching the LongDataStructure cardinality constraint of exactly one
each UnitIdentifier / VariableDescriptor / VariableValue plus the
optional Attribute) and its own cdif:PrimaryKey.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "ex": "https://example.org/"
  },
  "@id": "ex:dataset/vitalsLong",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Patient vital signs (long-format observations)",
  "schema:description": "Time-series of vital sign measurements (heart rate, systolic BP, diastolic BP, temperature) in long format: one row per observation with a descriptor column naming the measure and a reference column holding the value.",
  "schema:identifier": "https://doi.org/10.1234/vitals-long-2025",
  "schema:dateModified": "2025-09-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:additionalType": [
    {"@id": "https://www.wikidata.org/wiki/Q47652734"}
  ],
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:noaa-ghcnd:station-id"
      },
      "schema:value": "DEMO-LONG-2025",
      "schema:url": "https://example.org/aliases/DEMO-LONG-2025"
    }
  ],
  "schema:version": "1.0",
  "schema:url": "https://example.org/datasets/vitals-long-2025",
  "schema:inLanguage": "en",
  "schema:datePublished": "2025-10-01",
  "schema:conditionsOfAccess": [
    "Open access; no registration required."
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Vital signs",
      "schema:termCode": "VS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://loinc.org/"
        },
        "schema:value": "VS",
        "schema:url": "https://loinc.org/8716-3/"
      },
      "schema:inDefinedTermSet": "https://loinc.org/"
    },
    "patient monitoring",
    "long format"
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "describedby",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Long-format encoding rationale",
        "schema:url": "https://example.org/docs/long-vs-wide.html",
        "schema:encodingFormat": ["text/html"]
      }
    }
  ],
  "schema:publishingPrinciples": [
    {
      "@type": [
        "schema:CreativeWork",
        "dcat:Relationship"
      ],
      "schema:name": "FAIR data policy",
      "schema:url": "https://example.org/policy/fair-policy.html",
      "schema:description": "Institutional FAIR data policy."
    }
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://orcid.org/0000-0002-7933-2154",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Richard, Stephen M.",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0002-7933-2154",
          "schema:url": "https://orcid.org/0000-0002-7933-2154"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "smr@example.org"
        }
      }
    ]
  },
  "schema:contributor": [
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Curator",
        "schema:termCode": "data-curation",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://credit.niso.org/"
          },
          "schema:value": "data-curation",
          "schema:url": "https://credit.niso.org/contributor-roles/data-curation/"
        },
        "schema:inDefinedTermSet": "https://credit.niso.org/"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0001-8898-3457",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Mojarro, Angel",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0001-8898-3457",
          "schema:url": "https://orcid.org/0000-0001-8898-3457"
        }
      }
    }
  ],
  "schema:publisher": {
    "@id": "https://ror.org/0171mag52",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Demo Health Data Repository",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "0171mag52",
      "schema:url": "https://ror.org/0171mag52"
    }
  },
  "schema:provider": [
    {
      "@id": "https://ror.org/0171mag52",
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "Demo Health Data Repository",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://ror.org"
        },
        "schema:value": "0171mag52",
        "schema:url": "https://ror.org/0171mag52"
      }
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "@id": "ex:grant/nih-R01-XXXX",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://reporter.nih.gov"
        },
        "schema:value": "R01-XXXX",
        "schema:url": "https://reporter.nih.gov/search/?term=R01-XXXX"
      },
      "schema:name": "NIH Award R01-XXXX",
      "schema:funder": {
        "@id": "https://ror.org/01cwqze88",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "National Institutes of Health",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://ror.org"
          },
          "schema:value": "01cwqze88",
          "schema:url": "https://ror.org/01cwqze88"
        }
      }
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/patientId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "patient_id",
      "cdif:physicalDataType": "xsd:string",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/patientId"
      }
    },
    {
      "@id": "ex:var/measureName",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measure_name",
      "cdif:physicalDataType": "xsd:string"
    },
    {
      "@id": "ex:var/measureValue",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measure_value",
      "cdif:physicalDataType": "xsd:decimal",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/measureValue"
      }
    },
    {
      "@id": "ex:var/observedAt",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "observed_at",
      "cdif:physicalDataType": "xsd:dateTime",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/observedAt"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:dataset/vitalsLong/pk",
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
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "vitals-long.csv",
      "schema:contentUrl": "https://example.org/downloads/vitals-long.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "2.4 MB",
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/patientId"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/measureName"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "decimal",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/measureValue"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "ISO8601",
          "cdif:physicalDataType": "dateTime",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observedAt"
          }
        }
      ],
      "cdif:isStructuredBy": {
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
              "schema:name": "patient_id",
              "cdif:definition": "Pseudonymous patient identifier.",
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
              "schema:name": "measure_name",
              "cdif:hasValuesFrom": {
                "@type": [
                  "cdi:DescriptorValueDomain"
                ],
                "@id": "ex:struct/vitalsLong/vd/measureName",
                "cdif:takesValuesFrom": [
                  {
                    "cdif:value": "systolic_bp",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/systolicBP",
                      "schema:name": "systolic_blood_pressure",
                      "cdif:simpleUnitOfMeasure": "mmHg",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "diastolic_bp",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/diastolicBP",
                      "schema:name": "diastolic_blood_pressure",
                      "cdif:simpleUnitOfMeasure": "mmHg",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "heart_rate",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/heartRate",
                      "schema:name": "heart_rate",
                      "cdif:simpleUnitOfMeasure": "bpm",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "temp_c",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/temperatureC",
                      "schema:name": "body_temperature_celsius",
                      "cdif:simpleUnitOfMeasure": "Cel",
                      "cdif:hasIntendedDataType": "xsd:decimal"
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
              "schema:name": "measure_value",
              "cdif:definition": "Numeric value of the vital sign named by measure_name.",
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
              "schema:name": "observed_at",
              "cdif:definition": "Timestamp of the observation; qualifies measure_value.",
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
    },
    {
      "@type": [
        "schema:WebAPI"
      ],
      "schema:name": "Vitals query API",
      "schema:serviceType": [{
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "OGC API - Features",
        "schema:identifier": "https://www.ogc.org/standard/ogcapi-features/",
        "schema:termCode": "ogcapi-features"
      }],
      "schema:termsOfService": ["Open access, no authentication required."],
      "schema:documentation": {
        "@type": [
          "schema:CreativeWork",
          "dcat:Relationship"
        ],
        "schema:name": "OpenAPI specification for vitals service",
        "schema:url": "https://example.org/api/v1/openapi.json"
      },
      "schema:potentialAction": [
        {
          "@type": [
            "schema:Action"
          ],
          "schema:name": "Query vitals as long-format CSV",
          "schema:target": {
            "@type": [
              "schema:EntryPoint"
            ],
            "schema:description": "OGC API Features endpoint returning vitals observations as long-format CSV.",
            "schema:urlTemplate": "https://example.org/api/v1/collections/vitals/items?f={format}&limit={limit}&offset={offset}",
            "schema:httpMethod": [
              "GET"
            ],
            "schema:contentType": [
              "text/csv"
            ]
          },
          "schema:result": {
            "@type": [
              "schema:DataDownload",
              "cdi:TabularTextDataSet",
              "cdi:PhysicalDataSet"
            ],
            "schema:name": "Vitals API response (long format)",
            "schema:contentUrl": "https://example.org/api/v1/collections/vitals/items?f=csv",
            "schema:encodingFormat": [
              "text/csv"
            ],
            "cdif:characterSet": "UTF-8",
            "schema:contentSize": "0.5 MB",
            "cdif:isDelimited": true,
            "cdif:delimiter": ",",
            "cdif:hasHeader": true,
            "cdif:headerRowCount": 1,
            "cdif:hasPhysicalMapping": [
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 0,
                "cdif:format": "string",
                "cdif:physicalDataType": "string",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/patientId"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 1,
                "cdif:format": "string",
                "cdif:physicalDataType": "string",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/measureName"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 2,
                "cdif:format": "decimal",
                "cdif:physicalDataType": "decimal",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/measureValue"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 3,
                "cdif:format": "ISO8601",
                "cdif:physicalDataType": "dateTime",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/observedAt"
                }
              }
            ],
            "cdif:isStructuredBy": {
              "@id": "ex:struct/vitalsLong"
            }
          },
          "schema:query-input": [
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "format",
              "schema:description": "Response format token (csv only for this example).",
              "schema:valueRequired": false,
              "schema:valuePattern": "csv"
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "limit",
              "schema:description": "Maximum number of observations to return (default 100).",
              "schema:valueRequired": false
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "offset",
              "schema:description": "Starting index for pagination.",
              "schema:valueRequired": false
            }
          ]
        }
      ]
    }
  ],
  "prov:wasGeneratedBy": [
    {
      "@type": [
        "prov:Activity"
      ],
      "@id": "ex:act/vitals-aggregation",
      "prov:used": [
        {
          "@id": "ex:tool/vitals-aggregator"
        }
      ]
    }
  ],
  "prov:wasDerivedFrom": [
    {
      "@type": [
        "schema:CreativeWork",
        "dcat:Relationship"
      ],
      "schema:name": "EHR clinical encounters export, 2024-2025",
      "schema:url": "https://example.org/sources/clinical-encounters-2024-2025",
      "schema:description": "Source EHR system from which the long-format observations were derived."
    }
  ],
  "cdif:statistics": [
    {
      "@type": [
        "cdi:Statistics"
      ],
      "cdif:typeOfStatistic": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Count",
        "schema:termCode": "count",
        "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
      },
      "cdif:statistic": [
        {
          "cdif:computationBase": "Total",
          "cdif:content": 12450,
          "cdif:typeOfNumericValue": "decimal"
        }
      ]
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/vitalsLong/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/vitalsLong"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_structure/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "ex": "https://example.org/"
    }
  ],
  "@id": "ex:dataset/vitalsLong",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Patient vital signs (long-format observations)",
  "schema:description": "Time-series of vital sign measurements (heart rate, systolic BP, diastolic BP, temperature) in long format: one row per observation with a descriptor column naming the measure and a reference column holding the value.",
  "schema:identifier": "https://doi.org/10.1234/vitals-long-2025",
  "schema:dateModified": "2025-09-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:additionalType": [
    {
      "@id": "https://www.wikidata.org/wiki/Q47652734"
    }
  ],
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:noaa-ghcnd:station-id"
      },
      "schema:value": "DEMO-LONG-2025",
      "schema:url": "https://example.org/aliases/DEMO-LONG-2025"
    }
  ],
  "schema:version": "1.0",
  "schema:url": "https://example.org/datasets/vitals-long-2025",
  "schema:inLanguage": "en",
  "schema:datePublished": "2025-10-01",
  "schema:conditionsOfAccess": [
    "Open access; no registration required."
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Vital signs",
      "schema:termCode": "VS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://loinc.org/"
        },
        "schema:value": "VS",
        "schema:url": "https://loinc.org/8716-3/"
      },
      "schema:inDefinedTermSet": "https://loinc.org/"
    },
    "patient monitoring",
    "long format"
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "describedby",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Long-format encoding rationale",
        "schema:url": "https://example.org/docs/long-vs-wide.html",
        "schema:encodingFormat": [
          "text/html"
        ]
      }
    }
  ],
  "schema:publishingPrinciples": [
    {
      "@type": [
        "schema:CreativeWork",
        "dcat:Relationship"
      ],
      "schema:name": "FAIR data policy",
      "schema:url": "https://example.org/policy/fair-policy.html",
      "schema:description": "Institutional FAIR data policy."
    }
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://orcid.org/0000-0002-7933-2154",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Richard, Stephen M.",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0002-7933-2154",
          "schema:url": "https://orcid.org/0000-0002-7933-2154"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "smr@example.org"
        }
      }
    ]
  },
  "schema:contributor": [
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Curator",
        "schema:termCode": "data-curation",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://credit.niso.org/"
          },
          "schema:value": "data-curation",
          "schema:url": "https://credit.niso.org/contributor-roles/data-curation/"
        },
        "schema:inDefinedTermSet": "https://credit.niso.org/"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0001-8898-3457",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Mojarro, Angel",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0001-8898-3457",
          "schema:url": "https://orcid.org/0000-0001-8898-3457"
        }
      }
    }
  ],
  "schema:publisher": {
    "@id": "https://ror.org/0171mag52",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Demo Health Data Repository",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "0171mag52",
      "schema:url": "https://ror.org/0171mag52"
    }
  },
  "schema:provider": [
    {
      "@id": "https://ror.org/0171mag52",
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "Demo Health Data Repository",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://ror.org"
        },
        "schema:value": "0171mag52",
        "schema:url": "https://ror.org/0171mag52"
      }
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "@id": "ex:grant/nih-R01-XXXX",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://reporter.nih.gov"
        },
        "schema:value": "R01-XXXX",
        "schema:url": "https://reporter.nih.gov/search/?term=R01-XXXX"
      },
      "schema:name": "NIH Award R01-XXXX",
      "schema:funder": {
        "@id": "https://ror.org/01cwqze88",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "National Institutes of Health",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://ror.org"
          },
          "schema:value": "01cwqze88",
          "schema:url": "https://ror.org/01cwqze88"
        }
      }
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/patientId",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "patient_id",
      "cdif:physicalDataType": "xsd:string",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/patientId"
      }
    },
    {
      "@id": "ex:var/measureName",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measure_name",
      "cdif:physicalDataType": "xsd:string"
    },
    {
      "@id": "ex:var/measureValue",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "measure_value",
      "cdif:physicalDataType": "xsd:decimal",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/measureValue"
      }
    },
    {
      "@id": "ex:var/observedAt",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "observed_at",
      "cdif:physicalDataType": "xsd:dateTime",
      "cdif:isDefinedByRepresentedVariable": {
        "@id": "ex:struct/vitalsLong/rv/observedAt"
      }
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:dataset/vitalsLong/pk",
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
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "vitals-long.csv",
      "schema:contentUrl": "https://example.org/downloads/vitals-long.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "2.4 MB",
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/patientId"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/measureName"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "decimal",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/measureValue"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "ISO8601",
          "cdif:physicalDataType": "dateTime",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observedAt"
          }
        }
      ],
      "cdif:isStructuredBy": {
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
              "schema:name": "patient_id",
              "cdif:definition": "Pseudonymous patient identifier.",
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
              "schema:name": "measure_name",
              "cdif:hasValuesFrom": {
                "@type": [
                  "cdi:DescriptorValueDomain"
                ],
                "@id": "ex:struct/vitalsLong/vd/measureName",
                "cdif:takesValuesFrom": [
                  {
                    "cdif:value": "systolic_bp",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/systolicBP",
                      "schema:name": "systolic_blood_pressure",
                      "cdif:simpleUnitOfMeasure": "mmHg",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "diastolic_bp",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/diastolicBP",
                      "schema:name": "diastolic_blood_pressure",
                      "cdif:simpleUnitOfMeasure": "mmHg",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "heart_rate",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/heartRate",
                      "schema:name": "heart_rate",
                      "cdif:simpleUnitOfMeasure": "bpm",
                      "cdif:hasIntendedDataType": "xsd:decimal"
                    }
                  },
                  {
                    "cdif:value": "temp_c",
                    "cdif:isDefinedBy": {
                      "@type": [
                        "cdi:RepresentedVariable"
                      ],
                      "@id": "ex:struct/vitalsLong/rv/temperatureC",
                      "schema:name": "body_temperature_celsius",
                      "cdif:simpleUnitOfMeasure": "Cel",
                      "cdif:hasIntendedDataType": "xsd:decimal"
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
              "schema:name": "measure_value",
              "cdif:definition": "Numeric value of the vital sign named by measure_name.",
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
              "schema:name": "observed_at",
              "cdif:definition": "Timestamp of the observation; qualifies measure_value.",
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
    },
    {
      "@type": [
        "schema:WebAPI"
      ],
      "schema:name": "Vitals query API",
      "schema:serviceType": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "OGC API - Features",
          "schema:identifier": "https://www.ogc.org/standard/ogcapi-features/",
          "schema:termCode": "ogcapi-features"
        }
      ],
      "schema:termsOfService": [
        "Open access, no authentication required."
      ],
      "schema:documentation": {
        "@type": [
          "schema:CreativeWork",
          "dcat:Relationship"
        ],
        "schema:name": "OpenAPI specification for vitals service",
        "schema:url": "https://example.org/api/v1/openapi.json"
      },
      "schema:potentialAction": [
        {
          "@type": [
            "schema:Action"
          ],
          "schema:name": "Query vitals as long-format CSV",
          "schema:target": {
            "@type": [
              "schema:EntryPoint"
            ],
            "schema:description": "OGC API Features endpoint returning vitals observations as long-format CSV.",
            "schema:urlTemplate": "https://example.org/api/v1/collections/vitals/items?f={format}&limit={limit}&offset={offset}",
            "schema:httpMethod": [
              "GET"
            ],
            "schema:contentType": [
              "text/csv"
            ]
          },
          "schema:result": {
            "@type": [
              "schema:DataDownload",
              "cdi:TabularTextDataSet",
              "cdi:PhysicalDataSet"
            ],
            "schema:name": "Vitals API response (long format)",
            "schema:contentUrl": "https://example.org/api/v1/collections/vitals/items?f=csv",
            "schema:encodingFormat": [
              "text/csv"
            ],
            "cdif:characterSet": "UTF-8",
            "schema:contentSize": "0.5 MB",
            "cdif:isDelimited": true,
            "cdif:delimiter": ",",
            "cdif:hasHeader": true,
            "cdif:headerRowCount": 1,
            "cdif:hasPhysicalMapping": [
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 0,
                "cdif:format": "string",
                "cdif:physicalDataType": "string",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/patientId"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 1,
                "cdif:format": "string",
                "cdif:physicalDataType": "string",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/measureName"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 2,
                "cdif:format": "decimal",
                "cdif:physicalDataType": "decimal",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/measureValue"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 3,
                "cdif:format": "ISO8601",
                "cdif:physicalDataType": "dateTime",
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:var/observedAt"
                }
              }
            ],
            "cdif:isStructuredBy": {
              "@id": "ex:struct/vitalsLong"
            }
          },
          "schema:query-input": [
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "format",
              "schema:description": "Response format token (csv only for this example).",
              "schema:valueRequired": false,
              "schema:valuePattern": "csv"
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "limit",
              "schema:description": "Maximum number of observations to return (default 100).",
              "schema:valueRequired": false
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "offset",
              "schema:description": "Starting index for pagination.",
              "schema:valueRequired": false
            }
          ]
        }
      ]
    }
  ],
  "prov:wasGeneratedBy": [
    {
      "@type": [
        "prov:Activity"
      ],
      "@id": "ex:act/vitals-aggregation",
      "prov:used": [
        {
          "@id": "ex:tool/vitals-aggregator"
        }
      ]
    }
  ],
  "prov:wasDerivedFrom": [
    {
      "@type": [
        "schema:CreativeWork",
        "dcat:Relationship"
      ],
      "schema:name": "EHR clinical encounters export, 2024-2025",
      "schema:url": "https://example.org/sources/clinical-encounters-2024-2025",
      "schema:description": "Source EHR system from which the long-format observations were derived."
    }
  ],
  "cdif:statistics": [
    {
      "@type": [
        "cdi:Statistics"
      ],
      "cdif:typeOfStatistic": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Count",
        "schema:termCode": "count",
        "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
      },
      "cdif:statistic": [
        {
          "cdif:computationBase": "Total",
          "cdif:content": 12450,
          "cdif:typeOfNumericValue": "decimal"
        }
      ]
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/vitalsLong/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/vitalsLong"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_structure/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      }
    ]
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/act/vitals-aggregation> a prov:Activity ;
    prov:used <https://example.org/tool/vitals-aggregator> .

<https://example.org/dataset/vitalsLong> a schema1:Dataset ;
    schema1:additionalType <https://www.wikidata.org/wiki/Q47652734> ;
    schema1:conditionsOfAccess "Open access; no registration required." ;
    schema1:contributor [ a schema1:Role ;
            schema1:contributor <https://orcid.org/0000-0001-8898-3457> ;
            schema1:roleName [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://credit.niso.org/> ;
                            schema1:url "https://credit.niso.org/contributor-roles/data-curation/" ;
                            schema1:value "data-curation" ] ;
                    schema1:inDefinedTermSet "https://credit.niso.org/" ;
                    schema1:name "Curator" ;
                    schema1:termCode "data-curation" ] ] ;
    schema1:creator ( <https://orcid.org/0000-0002-7933-2154> ) ;
    schema1:dateModified "2025-09-15" ;
    schema1:datePublished "2025-10-01" ;
    schema1:description "Time-series of vital sign measurements (heart rate, systolic BP, diastolic BP, temperature) in long format: one row per observation with a descriptor column naming the measure and a reference column holding the value." ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:TabularTextDataSet,
                schema1:DataDownload ;
            schema1:contentSize "2.4 MB" ;
            schema1:contentUrl "https://example.org/downloads/vitals-long.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "vitals-long.csv" ;
            cdif:characterSet "UTF-8" ;
            cdif:delimiter "," ;
            cdif:hasHeader true ;
            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                    cdif:format "ISO8601" ;
                    cdif:formatsInstanceVariable <https://example.org/var/observedAt> ;
                    cdif:index 3 ;
                    cdif:physicalDataType "dateTime" ],
                [ a cdif:TextMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable <https://example.org/var/measureValue> ;
                    cdif:index 2 ;
                    cdif:physicalDataType "decimal" ],
                [ a cdif:TextMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable <https://example.org/var/measureName> ;
                    cdif:index 1 ;
                    cdif:physicalDataType "string" ],
                [ a cdif:TextMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable <https://example.org/var/patientId> ;
                    cdif:index 0 ;
                    cdif:physicalDataType "string" ] ;
            cdif:headerRowCount 1 ;
            cdif:isDelimited true ;
            cdif:isStructuredBy <https://example.org/struct/vitalsLong> ],
        [ a schema1:WebAPI ;
            schema1:documentation [ a schema1:CreativeWork,
                        dcat:Relationship ;
                    schema1:name "OpenAPI specification for vitals service" ;
                    schema1:url "https://example.org/api/v1/openapi.json" ] ;
            schema1:name "Vitals query API" ;
            schema1:potentialAction [ a schema1:Action ;
                    schema1:name "Query vitals as long-format CSV" ;
                    schema1:query-input [ a schema1:PropertyValueSpecification ;
                            schema1:description "Maximum number of observations to return (default 100)." ;
                            schema1:valueName "limit" ;
                            schema1:valueRequired false ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:description "Response format token (csv only for this example)." ;
                            schema1:valueName "format" ;
                            schema1:valuePattern "csv" ;
                            schema1:valueRequired false ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:description "Starting index for pagination." ;
                            schema1:valueName "offset" ;
                            schema1:valueRequired false ] ;
                    schema1:result [ a cdi:PhysicalDataSet,
                                cdi:TabularTextDataSet,
                                schema1:DataDownload ;
                            schema1:contentSize "0.5 MB" ;
                            schema1:contentUrl "https://example.org/api/v1/collections/vitals/items?f=csv" ;
                            schema1:encodingFormat "text/csv" ;
                            schema1:name "Vitals API response (long format)" ;
                            cdif:characterSet "UTF-8" ;
                            cdif:delimiter "," ;
                            cdif:hasHeader true ;
                            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                                    cdif:format "ISO8601" ;
                                    cdif:formatsInstanceVariable <https://example.org/var/observedAt> ;
                                    cdif:index 3 ;
                                    cdif:physicalDataType "dateTime" ],
                                [ a cdif:TextMapping ;
                                    cdif:format "decimal" ;
                                    cdif:formatsInstanceVariable <https://example.org/var/measureValue> ;
                                    cdif:index 2 ;
                                    cdif:physicalDataType "decimal" ],
                                [ a cdif:TextMapping ;
                                    cdif:format "string" ;
                                    cdif:formatsInstanceVariable <https://example.org/var/measureName> ;
                                    cdif:index 1 ;
                                    cdif:physicalDataType "string" ],
                                [ a cdif:TextMapping ;
                                    cdif:format "string" ;
                                    cdif:formatsInstanceVariable <https://example.org/var/patientId> ;
                                    cdif:index 0 ;
                                    cdif:physicalDataType "string" ] ;
                            cdif:headerRowCount 1 ;
                            cdif:isDelimited true ;
                            cdif:isStructuredBy <https://example.org/struct/vitalsLong> ] ;
                    schema1:target [ a schema1:EntryPoint ;
                            schema1:contentType "text/csv" ;
                            schema1:description "OGC API Features endpoint returning vitals observations as long-format CSV." ;
                            schema1:httpMethod "GET" ;
                            schema1:urlTemplate "https://example.org/api/v1/collections/vitals/items?f={format}&limit={limit}&offset={offset}" ] ] ;
            schema1:serviceType [ a schema1:DefinedTerm ;
                    schema1:identifier "https://www.ogc.org/standard/ogcapi-features/" ;
                    schema1:name "OGC API - Features" ;
                    schema1:termCode "ogcapi-features" ] ;
            schema1:termsOfService "Open access, no authentication required." ] ;
    schema1:funding <https://example.org/grant/nih-R01-XXXX> ;
    schema1:identifier "https://doi.org/10.1234/vitals-long-2025" ;
    schema1:inLanguage "en" ;
    schema1:keywords [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://loinc.org/> ;
                    schema1:url "https://loinc.org/8716-3/" ;
                    schema1:value "VS" ] ;
            schema1:inDefinedTermSet "https://loinc.org/" ;
            schema1:name "Vital signs" ;
            schema1:termCode "VS" ],
        "long format",
        "patient monitoring" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Patient vital signs (long-format observations)" ;
    schema1:provider <https://ror.org/0171mag52> ;
    schema1:publisher <https://ror.org/0171mag52> ;
    schema1:publishingPrinciples [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:description "Institutional FAIR data policy." ;
            schema1:name "FAIR data policy" ;
            schema1:url "https://example.org/policy/fair-policy.html" ] ;
    schema1:relatedLink [ a schema1:LinkRole ;
            schema1:linkRelationship "describedby" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:encodingFormat "text/html" ;
                    schema1:name "Long-format encoding rationale" ;
                    schema1:url "https://example.org/docs/long-vs-wide.html" ] ] ;
    schema1:sameAs [ a schema1:PropertyValue ;
            schema1:propertyID <urn:noaa-ghcnd:station-id> ;
            schema1:url "https://example.org/aliases/DEMO-LONG-2025" ;
            schema1:value "DEMO-LONG-2025" ] ;
    schema1:subjectOf <https://example.org/dataset/vitalsLong/metadata> ;
    schema1:url "https://example.org/datasets/vitals-long-2025" ;
    schema1:variableMeasured <https://example.org/var/measureName>,
        <https://example.org/var/measureValue>,
        <https://example.org/var/observedAt>,
        <https://example.org/var/patientId> ;
    schema1:version "1.0" ;
    prov:wasDerivedFrom [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:description "Source EHR system from which the long-format observations were derived." ;
            schema1:name "EHR clinical encounters export, 2024-2025" ;
            schema1:url "https://example.org/sources/clinical-encounters-2024-2025" ] ;
    prov:wasGeneratedBy <https://example.org/act/vitals-aggregation> ;
    cdif:hasPrimaryKey <https://example.org/dataset/vitalsLong/pk> ;
    cdif:statistics [ a cdi:Statistics ;
            cdif:statistic [ cdif:computationBase "Total" ;
                    cdif:content 12450 ;
                    cdif:typeOfNumericValue "decimal" ] ;
            cdif:typeOfStatistic [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://ddialliance.org/vocab/statistic-types" ;
                    schema1:name "Count" ;
                    schema1:termCode "count" ] ] .

<https://example.org/dataset/vitalsLong/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/data_structure/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about <https://example.org/dataset/vitalsLong> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/dataset/vitalsLong/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/measureName> ;
            cdif:value 2 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/observedAt> ;
            cdif:value 3 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes <https://example.org/var/patientId> ;
            cdif:value 1 ] .

<https://example.org/grant/nih-R01-XXXX> a schema1:MonetaryGrant ;
    schema1:funder <https://ror.org/01cwqze88> ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://reporter.nih.gov> ;
            schema1:url "https://reporter.nih.gov/search/?term=R01-XXXX" ;
            schema1:value "R01-XXXX" ] ;
    schema1:name "NIH Award R01-XXXX" .

<https://example.org/struct/vitalsLong/comp/measureName> a cdi:VariableDescriptorComponent ;
    cdif:isDefinedByDescriptorVariable <https://example.org/struct/vitalsLong/dv/measureName> ;
    cdif:refersTo <https://example.org/struct/vitalsLong/comp/measureValue> .

<https://example.org/struct/vitalsLong/comp/observedAt> a cdi:AttributeComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/observedAt> ;
    cdif:qualifies <https://example.org/struct/vitalsLong/comp/measureValue> .

<https://example.org/struct/vitalsLong/comp/patientId> a cdi:IdentifierComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/patientId> .

<https://example.org/struct/vitalsLong/dv/measureName> a cdi:DescriptorVariable ;
    schema1:name "measure_name" ;
    cdif:hasValuesFrom <https://example.org/struct/vitalsLong/vd/measureName> .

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

<https://example.org/struct/vitalsLong/rv/diastolicBP> a cdi:RepresentedVariable ;
    schema1:name "diastolic_blood_pressure" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:simpleUnitOfMeasure "mmHg" .

<https://example.org/struct/vitalsLong/rv/heartRate> a cdi:RepresentedVariable ;
    schema1:name "heart_rate" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:simpleUnitOfMeasure "bpm" .

<https://example.org/struct/vitalsLong/rv/systolicBP> a cdi:RepresentedVariable ;
    schema1:name "systolic_blood_pressure" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:simpleUnitOfMeasure "mmHg" .

<https://example.org/struct/vitalsLong/rv/temperatureC> a cdi:RepresentedVariable ;
    schema1:name "body_temperature_celsius" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:simpleUnitOfMeasure "Cel" .

<https://example.org/struct/vitalsLong/vd/measureName> a cdi:DescriptorValueDomain ;
    cdif:takesValuesFrom [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/diastolicBP> ;
            cdif:value "diastolic_bp" ],
        [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/heartRate> ;
            cdif:value "heart_rate" ],
        [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/systolicBP> ;
            cdif:value "systolic_bp" ],
        [ cdif:isDefinedBy <https://example.org/struct/vitalsLong/rv/temperatureC> ;
            cdif:value "temp_c" ] .

<https://orcid.org/0000-0001-8898-3457> a schema1:Person ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-8898-3457" ;
            schema1:value "0000-0001-8898-3457" ] ;
    schema1:name "Mojarro, Angel" .

<https://orcid.org/0000-0002-7933-2154> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "smr@example.org" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0002-7933-2154" ;
            schema1:value "0000-0002-7933-2154" ] ;
    schema1:name "Richard, Stephen M." .

<https://ror.org/01cwqze88> a schema1:Organization ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/01cwqze88" ;
            schema1:value "01cwqze88" ] ;
    schema1:name "National Institutes of Health" .

<https://example.org/struct/vitalsLong> a cdi:LongDataStructure ;
    cdif:hasDataStructureComponent <https://example.org/struct/vitalsLong/comp/measureName>,
        <https://example.org/struct/vitalsLong/comp/measureValue>,
        <https://example.org/struct/vitalsLong/comp/observedAt>,
        <https://example.org/struct/vitalsLong/comp/patientId> ;
    cdif:hasPrimaryKey <https://example.org/struct/vitalsLong/pk> .

<https://example.org/struct/vitalsLong/rv/measureValue> a cdi:RepresentedVariable ;
    schema1:name "measure_value" ;
    cdif:definition "Numeric value of the vital sign named by measure_name." ;
    cdif:hasIntendedDataType "xsd:decimal" .

<https://example.org/struct/vitalsLong/rv/observedAt> a cdi:RepresentedVariable ;
    schema1:name "observed_at" ;
    cdif:definition "Timestamp of the observation; qualifies measure_value." ;
    cdif:hasIntendedDataType "xsd:dateTime" .

<https://example.org/struct/vitalsLong/rv/patientId> a cdi:RepresentedVariable ;
    schema1:name "patient_id" ;
    cdif:definition "Pseudonymous patient identifier." ;
    cdif:hasIntendedDataType "xsd:string" .

<https://ror.org/0171mag52> a schema1:Organization ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/0171mag52" ;
            schema1:value "0171mag52" ],
        [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/0171mag52" ;
            schema1:value "0171mag52" ] ;
    schema1:name "Demo Health Data Repository" .

<https://example.org/struct/vitalsLong/comp/measureValue> a cdi:VariableValueComponent ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/measureValue> .

<https://example.org/var/measureValue> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "measure_value" ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/measureValue> ;
    cdif:physicalDataType "xsd:decimal" .

<https://example.org/var/measureName> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "measure_name" ;
    cdif:physicalDataType "xsd:string" .

<https://example.org/var/observedAt> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "observed_at" ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/observedAt> ;
    cdif:physicalDataType "xsd:dateTime" .

<https://example.org/var/patientId> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "patient_id" ;
    cdif:isDefinedByRepresentedVariable <https://example.org/struct/vitalsLong/rv/patientId> ;
    cdif:physicalDataType "xsd:string" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
title: CDIF Data Structure metadata profile
description: 'CDIF Data Structure profile. Extends the Data Description profile with
  full DDI-CDI structural complexity: composing cdifDataStructure (DataStructure +
  Dimensional/Long/Wide variants), cdifDataStructureComponent (component subclasses),
  cdifRepresentedVariable, and cdifValueDomain. Distributions are expected to carry
  cdif:isStructuredBy pointing at a Data Structure node.'
allOf:
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCore/schema.yaml
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDiscovery/schema.yaml
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/schema.yaml
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataStructure/schema.yaml
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifCompositeProfile.DiscoveryDataDescriptionStructure
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-17'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "odrl": "http://www.w3.org/ns/odrl/2/",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "cdifa1": "cdif:access/profile1/",
    "cdif": "https://w3id.org/cdif/",
    "prov": "http://www.w3.org/ns/prov#",
    "ex": "https://example.org/",
    "time": "http://www.w3.org/2006/time#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "spdx": "http://spdx.org/rdf/terms#",
    "xas": "cdif:xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "ada": "https://ada.astromat.org/metadata/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifCompositeProfile/DiscoveryDataDescriptionStructure`

