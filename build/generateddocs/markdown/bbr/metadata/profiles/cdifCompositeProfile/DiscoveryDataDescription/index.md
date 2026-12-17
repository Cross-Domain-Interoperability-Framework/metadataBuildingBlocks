
# CDIF discovery and data description metadata (Schema)

`cdif.bbr.metadata.profiles.cdifCompositeProfile.DiscoveryDataDescription` *v0.1*

Schema extends data discovery with properties to desribe data structures for tabular and structured (grid, datacube, hierarchialc) datasets

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## CDIF Data Description Metadata Profile

Profile for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) data description profile. Composes cdifCore with discovery properties and data description extensions.

### Composition

- **cdifCore** -- all required and optional core metadata properties
- **Discovery properties** -- measurement technique, variables measured, spatial/temporal coverage, quality measurements
- **Data description extensions**:
  - `schema:variableMeasured` items at this level require `cdi:InstanceVariable` typing; `cdif:physicalDataType` is optional but recommended
  - `schema:distribution` items may include `cdif:characterSet`, `schema:contentSize` (file size, a string such as `"1.2 MB"`) and `spdx:checksum`
  - `cdif:hasPrimaryKey` points at a `cdif:PrimaryKey` node (via the `cdifKey` building block)
  - `cdif:statistics` carries one or more `cdi:Statistics` bundles or a `cdi:StatisticsCollection` (via the `cdifStatistics` building block)

### Conformance

Metadata conforming to this profile declares conformance to `https://w3id.org/cdif/core/2.0`, `https://w3id.org/cdif/discovery/2.0`, and `https://w3id.org/cdif/data_description/2.0`.

## Examples

### CDIF data description example record.
Example CDIF metadata with data description extensions for distributions
(single-file, archive with hasPart, and WebAPI) and optional tabular/dataCube
physical mappings.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "geosparql": "http://www.opengis.net/ont/geosparql#",
    "sf": "http://www.opengis.net/ont/sf#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "time": "http://www.w3.org/2006/time#",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#"
  },
  "@id": "ex:YOPx",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Test dataset",
  "schema:description": "Auto generated from JSON schema, values are gobbledegoop. For testing",
  "schema:additionalType": [
    "test data description"
  ],
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": "uSNzhqeEQPKhCj",
    "schema:url": "http://identifiers.org/sandbox/uSNzhqeEQPKhCj"
  },
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:idorg:test"
      },
      "schema:value": "urn:idorg:test:p45689"
    }
  ],
  "schema:version": "OVVAYgJhmFkXyVyedlVo",
  "schema:url": "http://example.com/resource?foo=bar#fragment",
  "schema:inLanguage": "bYiJT",
  "schema:dateModified": "2020-10-15",
  "schema:datePublished": "2021-09-05",
  "schema:conditionsOfAccess": [
    "ihYojbwJyw",
    "jNv",
    "LCY",
    "tfmbDGeiuEnuhfKBvk"
  ],
  "schema:license": [
    "dXhuFoqL",
    "Kmp"
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "lfCzUaoftdtTPAhMnpC",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:encodingFormat": [
          "gompgHAN"
        ],
        "schema:name": "oAuxEutsTEiB",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "BOoRREnpDEUrdNaV",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:encodingFormat": [
          "FNoslhw"
        ],
        "schema:name": "atsDYJxuhHpivqLmw",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    }
  ],
  "schema:publishingPrinciples": [
    "rxZsrPAbJrIGGgDVJ"
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "MiSqvcp",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:rIPXjaCPQX"
        },
        "schema:value": "PVSajGtBPsLzeCTLv",
        "schema:url": "http://example.com/resource/PVSajGtBPsLzeCTLvt"
      },
      "schema:inDefinedTermSet": "EfagQEQtAkwMBDvfKznc",
      "schema:termCode": "bzOl"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "TiMuawt",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://resource.org/identifier"
        },
        "schema:value": "tdUMYBItIwdJe",
        "schema:url": "http://example.com/resource/tdUMYBItIwdJe"
      },
      "schema:inDefinedTermSet": "sqH",
      "schema:termCode": "RUUxHY"
    }
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "ex:mxxInaV",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "AEbcNvM",
        "schema:alternateName": [
          "MwsoNGVEp"
        ],
        "schema:affiliation": {
          "@id": "ex:xblzSwEYJKBPpkK",
          "@type": [
            "schema:Organization"
          ],
          "schema:additionalType": [
            {
              "@id": "schema:GovernmentOrganization"
            },
            {
              "@id": "schema:ResearchOrganization"
            },
            {
              "@id": "schema:ResearchOrganization"
            },
            {
              "@id": "schema:Project"
            }
          ],
          "schema:name": "mDjEBamofgiqGBqfQGfe",
          "schema:alternateName": [
            "TrAuXgjTOCmJVTaf"
          ],
          "schema:description": "wwcOQoCbUe",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": "oyvigoDvYFCGEkFc",
            "schema:value": "tMxtQyCUFptzpXj",
            "schema:url": "http://example.com/resource?foo=bar#fragment"
          },
          "schema:sameAs": [
            "K",
            "AsoXEfDoLipcJw"
          ]
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "tready@email.ocm"
        },
        "schema:description": "ypZ",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": "ciZyuOzfhVSPdWi",
          "schema:value": "JqLmJhoyFPhsmW",
          "schema:url": "http://example.com/resource?foo=bar#fragment"
        },
        "schema:sameAs": [
          "ex:pMPylNhiMvfC",
          "ex:IgH"
        ]
      },
      {
        "@id": "ex:jP",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Doe, Jane",
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "jdoe@example.org"
        }
      }
    ]
  },
  "schema:contributor": [
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": "editor",
      "schema:contributor": {
        "@id": "ex:PersonExample_zZc_asContributor",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Joe B. Test",
        "schema:alternateName": [
          "Test, J. B."
        ],
        "schema:affiliation": {
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "The Big Manufacturing Co."
        },
        "schema:description": "Metadata specialist, based in Portland, Maine",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "iY",
          "schema:url": "https://orcid.org/iY"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "joe@bmanuco.org"
        },
        "schema:sameAs": [
          "https://ark.org/46737",
          "uri:test:43737"
        ]
      }
    },
    {
      "@id": "ex:NyMWPlRtQizAFE"
    }
  ],
  "schema:publisher": {
    "@id": "ex:exampleOrg_fW",
    "@type": [
      "schema:Organization"
    ],
    "schema:additionalType": [
      {
        "@id": "schema:ResearchOrganization"
      },
      "university"
    ],
    "schema:name": "University of Arizona",
    "schema:alternateName": [
      "UAz"
    ],
    "schema:description": "University in Tucson, Arizona",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/ror"
      },
      "schema:value": "03m2x1q45",
      "schema:url": "https://ror.org/03m2x1q45"
    },
    "schema:sameAs": [
      "Wildcats"
    ]
  },
  "schema:provider": [
    {
      "@id": "ex:gDiAxjl",
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "Example Data Center"
    },
    {
      "@id": "ex:ihjJtFPNEKnGSFBcgS",
      "@type": [
        "schema:Person"
      ],
      "schema:name": "Smith, Robert",
      "schema:contactPoint": {
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "rsmith@example.org"
      }
    },
    {
      "@id": "https://ada.org/person/5489",
      "@type": [
        "schema:Person"
      ],
      "schema:contactPoint": {
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "a.king@nhm.ac.uk"
      },
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://orcid.org"
        },
        "schema:value": "0000-0001-6113-5417",
        "schema:url": "https://orcid.org/0000-0001-6113-5417"
      },
      "schema:name": "King, Ashley"
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "lieopgXuumP"
      },
      "schema:name": "fhhbzh",
      "schema:funder": {
        "@id": "https://ror.org/3572wjht"
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "fMuiBjneudpV"
      },
      "schema:name": "MWoPQAqRYHobey",
      "schema:funder": {
        "@id": "https://ror.org/fnjrj68"
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "LZpo"
      },
      "schema:name": "ekckpBtI",
      "schema:funder": {
        "@id": "https://ror.org/sejer4w6u8"
      }
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "VwuIdrCrJSsrGATePg",
      "schema:contentUrl": "http://example.com/resource?foo=bar#fragment",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "MD5",
        "spdx:checksumValue": "e4d909c290d0fb1ca068ffaddf22cbd0"
      },
      "schema:provider": [
        {
          "@id": "ex:ABYcNWHKYhTiLLNEzJx",
          "@type": [
            "schema:Person"
          ],
          "schema:name": "Walker, Longin",
          "schema:alternateName": [
            "LWH"
          ],
          "schema:affiliation": {
            "@id": "ex:corzCgjNrGcH",
            "@type": [
              "schema:Organization"
            ],
            "schema:additionalType": [
              {
                "@id": "schema:NGO"
              }
            ],
            "schema:name": "Some Data Repository",
            "schema:alternateName": [
              "leJqYoxQIH"
            ],
            "schema:description": "vRzzUAmtNWLgZcgNIC",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "KSgJJfyAuQPEX",
              "schema:value": "iFSyBdjVAxHmFOZVFg"
            },
            "schema:sameAs": [
              "ex:ITXGFU",
              "urn:test:WWcBivQCAO"
            ]
          },
          "schema:contactPoint": {
            "@type": [
              "schema:ContactPoint"
            ],
            "schema:email": "tom@ngo.net"
          },
          "schema:description": "Data Curator",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://identifiers.org/orcid"
            },
            "schema:value": "NfaMinUfHeMDEFNc",
            "schema:url": "http://orcid.org/NfaMinUfHeMDEFNc"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "MVMpmnCGAggEnsoEgJXH",
      "schema:contentUrl": "http://example.com/resource?foo=bar#fragment",
      "schema:encodingFormat": [
        "tNdpXaJgDeWbFkNM",
        "kpZDvhyVo",
        "sMUGwSqxWzJOYEb"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "j",
        "spdx:checksumValue": "098f6bcd4621d373cade4e832627b4f6"
      },
      "schema:provider": [
        {
          "@id": "ex:kNKPZsCSWMc",
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "SdeMvoPFxEaJOvQy",
          "schema:alternateName": [
            "WFcslOjvGZY"
          ],
          "schema:description": "ztcLdOAkQTKSPLZ",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "ex:oFIYAymjuGCPjDnSgmB"
            },
            "schema:url": "http://example.com/resource/WPfhCJyxiDcwgdHMemJd"
          }
        },
        {
          "@id": "ex:sr68lgy",
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "Another Provider Org"
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Geochemistry analysis results",
      "schema:contentUrl": "http://example.com/data/geochem-results.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2"
      },
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "4.6 MB",
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:commentPrefix": "#",
      "cdif:skipRows": 0,
      "cdif:skipBlankRows": true,
      "cdif:quoteCharacter": "\"",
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
          "schema:value": 461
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
          "schema:value": 2
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:KJTFKurNFu"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "-9999",
          "cdif:defaultValue": "0.0",
          "cdif:decimalPositions": 4,
          "cdif:isRequired": false,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:OjHgIDO"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Gridded measurement data cube",
      "schema:contentUrl": "http://example.com/data/measurement-cube.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5"
      },
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:locator": "/measurements/wavelength",
          "cdif:nullSequence": "NaN",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:KJTFKurNFu"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:locator": "/measurements/intensity",
          "cdif:scale": 1000,
          "cdif:decimalPositions": 6,
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:OjHgIDO"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:WebAPI"
      ],
      "schema:serviceType": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "OGC API - Features",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://www.ogc.org/standards"
            },
            "schema:value": "ogcapi-features-1",
            "schema:url": "https://www.ogc.org/standard/ogcapi-features/"
          },
          "schema:inDefinedTermSet": "https://www.ogc.org/standards",
          "schema:termCode": "ogcapi-features"
        }
      ],
      "schema:termsOfService": [
        "Open access, no authentication required"
      ],
      "schema:documentation": {
        "@type": [
          "schema:CreativeWork",
          "dcat:Relationship"
        ],
        "schema:name": "OpenAPI specification for geochemistry data service",
        "schema:url": "http://example.com/api/v1/openapi.json"
      },
      "schema:potentialAction": [
        {
          "@type": [
            "schema:Action"
          ],
          "schema:name": "Query geochemistry features",
          "schema:target": {
            "@type": [
              "schema:EntryPoint"
            ],
            "schema:description": "OGC API Features endpoint returning geochemistry observations as CSV",
            "schema:urlTemplate": "http://example.com/api/v1/collections/geochem/items?f={format}&limit={limit}&offset={offset}",
            "schema:httpMethod": [
              "GET"
            ],
            "schema:contentType": [
              "text/csv",
              "application/geo+json"
            ]
          },
          "schema:result": {
            "@type": [
              "schema:DataDownload",
              "cdi:TabularTextDataSet",
              "cdi:PhysicalDataSet"
            ],
            "schema:name": "Geochemistry query results",
            "schema:contentUrl": "http://example.com/api/v1/collections/geochem/items?f=csv",
            "schema:encodingFormat": [
              "text/csv"
            ],
            "cdif:characterSet": "UTF-8",
            "schema:contentSize": "0.8 MB",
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
                "cdif:format": "decimal",
                "cdif:physicalDataType": "float64",
                "cdif:isRequired": true,
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:KJTFKurNFu"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 1,
                "cdif:format": "decimal",
                "cdif:physicalDataType": "float64",
                "cdif:isRequired": false,
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:OjHgIDO"
                }
              }
            ],
            "dcterms:conformsTo": [
              {
                "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
              }
            ]
          },
          "schema:object": {
            "@type": [
              "schema:DataFeed"
            ],
            "schema:description": "Geochemistry observations collection"
          },
          "schema:query-input": [
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "format",
              "schema:description": "Response format: csv or geojson",
              "schema:valueRequired": false,
              "schema:valuePattern": "csv|geojson"
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "limit",
              "schema:description": "Maximum number of features to return (default 100)",
              "schema:valueRequired": false
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "offset",
              "schema:description": "Starting index for pagination",
              "schema:valueRequired": false
            }
          ]
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "@id": "ex:KJTFKurNFu",
      "schema:name": "RbMivCtraTmzms",
      "schema:description": "EcbPmKQnMCgWozw",
      "schema:propertyID": [
        {
          "@id": "urn:test:GigjbPysIJ"
        },
        {
          "@id": "https://ark.org/bXEOCTwvICRc"
        }
      ],
      "schema:measurementTechnique": "some measurement technique",
      "schema:unitText": "furlongs",
      "schema:unitCode": "F",
      "schema:minValue": 67.0,
      "schema:maxValue": 98.0,
      "schema:url": "http://example.com/resource?foo=bar#furlong",
      "schema:identifier": "ex:KJTFKurNFu",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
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
      "cdif:simpleUnitOfMeasure": "Cel",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    },
    {
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "@id": "ex:OjHgIDO",
      "schema:name": "jzgZCegiTFYBSmsSh",
      "schema:description": "RGKBMBkScTTNQ",
      "schema:propertyID": [
        {
          "@id": "urn:properties:tzysaGTv"
        },
        {
          "@id": "ex:CUXfWZLdRkEAG"
        }
      ],
      "schema:measurementTechnique": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "a good technique",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://identifiers.org"
          },
          "schema:value": "igcJkZMJiKehgkPjMCp",
          "schema:url": "https://identifiers.org/technique/igcJkZMJiKehgkPjMCp"
        },
        "schema:inDefinedTermSet": "https://identifiers.org/technique/vocabulary",
        "schema:termCode": "agt"
      },
      "schema:unitText": "stone",
      "schema:unitCode": "S",
      "schema:minValue": 36.0,
      "schema:maxValue": 74.0,
      "schema:url": "http://example.com/resource?foo=bar#stone",
      "schema:identifier": "ex:OjHgIDO",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Measurement Depth"
      ],
      "cdif:simpleUnitOfMeasure": "m",
      "cdif:qualifies": {
        "@id": "ex:KJTFKurNFu"
      }
    }
  ],
  "schema:measurementTechnique": [
    "Conductivity-Temperature-Depth (CTD) profiler",
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CTD profiler",
      "schema:identifier": "https://example.org/techniques/ctd",
      "schema:inDefinedTermSet": "https://example.org/techniques",
      "schema:termCode": "ctd"
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:identifier": "https://www.geonames.org/4965561",
      "schema:additionalType": [
        "marine-region"
      ],
      "schema:alternateName": [
        "Maine Gulf"
      ],
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      },
      "geosparql:hasGeometry": {
        "@type": [
          "sf:Polygon"
        ],
        "geosparql:asWKT": [
          {
            "@type": "geosparql:wktLiteral",
            "@value": "POLYGON((-71 41,-65 41,-65 45,-71 45,-71 41))"
          }
        ]
      }
    },
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Station GoM-A1",
      "schema:geo": {
        "@type": [
          "schema:GeoCoordinates"
        ],
        "schema:latitude": 43.5,
        "schema:longitude": -68.0
      }
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2025-09-01",
    {
      "@context": {
        "time": "http://www.w3.org/2006/time#",
        "schema": "http://schema.org/"
      },
      "@type": [
        "time:ProperInterval"
      ],
      "schema:description": "Monitoring window for ocean temperature 2024-2025 release",
      "time:hasBeginning": {
        "@type": [
          "time:Instant"
        ],
        "time:inTimePosition": {
          "@type": [
            "time:TimePosition"
          ],
          "time:hasTRS": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian",
          "time:numericPosition": 2024.0
        }
      },
      "time:hasEnd": {
        "@type": [
          "time:Instant"
        ],
        "time:inTimePosition": {
          "@type": [
            "time:TimePosition"
          ],
          "time:hasTRS": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian",
          "time:numericPosition": 2025.67
        }
      }
    }
  ],
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "completeness",
      "dqv:value": "0.987"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@id": "https://example.org/quality/temperatureAccuracy"
      },
      "dqv:value": "high accuracy"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "QARTOD primary level pass rate",
        "schema:identifier": "https://example.org/quality/qartod-pass-rate"
      },
      "dqv:value": "0.96"
    }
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
    "@id": "ex:BAaR",
    "schema:about": {
      "@id": "ex:YOPx"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ],
    "schema:maintainer": {
      "@id": "ex:PersonExample_zZc",
      "@type": [
        "schema:Person"
      ],
      "schema:name": "Joe Test",
      "schema:alternateName": [
        "Test, Joe"
      ],
      "schema:affiliation": {
        "@id": "ex:maintainerAffiliation_3456",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Test organization"
      },
      "schema:description": "Metadata specialist, based in Portland, Maine",
      "schema:identifier": {
        "@id": "ex:maintainerIdentifier_3456",
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://doi.org"
        },
        "schema:value": "iY",
        "schema:url": "https://doi.org/iY"
      },
      "schema:contactPoint": {
        "@id": "ex:maintainerContactPoint_3456",
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "joe@bmanuco.org"
      },
      "schema:sameAs": [
        "https://ark.org/46737",
        "uri:test:43737"
      ]
    },
    "schema:sdDatePublished": "2025-10-25",
    "schema:includedInDataCatalog": {
      "@id": "ex:lIZkH",
      "@type": [
        "schema:DataCatalog"
      ],
      "schema:name": "naEEWHEjgvNFJy",
      "schema:url": "http://example.com/resource?foo=bar#fragment",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:fGSg"
        },
        "schema:value": "vPADlYJkJuGgI",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    }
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "geosparql": "http://www.opengis.net/ont/geosparql#",
      "sf": "http://www.opengis.net/ont/sf#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "time": "http://www.w3.org/2006/time#",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#"
    }
  ],
  "@id": "ex:YOPx",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Test dataset",
  "schema:description": "Auto generated from JSON schema, values are gobbledegoop. For testing",
  "schema:additionalType": [
    "test data description"
  ],
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": "uSNzhqeEQPKhCj",
    "schema:url": "http://identifiers.org/sandbox/uSNzhqeEQPKhCj"
  },
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:idorg:test"
      },
      "schema:value": "urn:idorg:test:p45689"
    }
  ],
  "schema:version": "OVVAYgJhmFkXyVyedlVo",
  "schema:url": "http://example.com/resource?foo=bar#fragment",
  "schema:inLanguage": "bYiJT",
  "schema:dateModified": "2020-10-15",
  "schema:datePublished": "2021-09-05",
  "schema:conditionsOfAccess": [
    "ihYojbwJyw",
    "jNv",
    "LCY",
    "tfmbDGeiuEnuhfKBvk"
  ],
  "schema:license": [
    "dXhuFoqL",
    "Kmp"
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "lfCzUaoftdtTPAhMnpC",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:encodingFormat": [
          "gompgHAN"
        ],
        "schema:name": "oAuxEutsTEiB",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "BOoRREnpDEUrdNaV",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:encodingFormat": [
          "FNoslhw"
        ],
        "schema:name": "atsDYJxuhHpivqLmw",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    }
  ],
  "schema:publishingPrinciples": [
    "rxZsrPAbJrIGGgDVJ"
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "MiSqvcp",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:rIPXjaCPQX"
        },
        "schema:value": "PVSajGtBPsLzeCTLv",
        "schema:url": "http://example.com/resource/PVSajGtBPsLzeCTLvt"
      },
      "schema:inDefinedTermSet": "EfagQEQtAkwMBDvfKznc",
      "schema:termCode": "bzOl"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "TiMuawt",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://resource.org/identifier"
        },
        "schema:value": "tdUMYBItIwdJe",
        "schema:url": "http://example.com/resource/tdUMYBItIwdJe"
      },
      "schema:inDefinedTermSet": "sqH",
      "schema:termCode": "RUUxHY"
    }
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "ex:mxxInaV",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "AEbcNvM",
        "schema:alternateName": [
          "MwsoNGVEp"
        ],
        "schema:affiliation": {
          "@id": "ex:xblzSwEYJKBPpkK",
          "@type": [
            "schema:Organization"
          ],
          "schema:additionalType": [
            {
              "@id": "schema:GovernmentOrganization"
            },
            {
              "@id": "schema:ResearchOrganization"
            },
            {
              "@id": "schema:ResearchOrganization"
            },
            {
              "@id": "schema:Project"
            }
          ],
          "schema:name": "mDjEBamofgiqGBqfQGfe",
          "schema:alternateName": [
            "TrAuXgjTOCmJVTaf"
          ],
          "schema:description": "wwcOQoCbUe",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": "oyvigoDvYFCGEkFc",
            "schema:value": "tMxtQyCUFptzpXj",
            "schema:url": "http://example.com/resource?foo=bar#fragment"
          },
          "schema:sameAs": [
            "K",
            "AsoXEfDoLipcJw"
          ]
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "tready@email.ocm"
        },
        "schema:description": "ypZ",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": "ciZyuOzfhVSPdWi",
          "schema:value": "JqLmJhoyFPhsmW",
          "schema:url": "http://example.com/resource?foo=bar#fragment"
        },
        "schema:sameAs": [
          "ex:pMPylNhiMvfC",
          "ex:IgH"
        ]
      },
      {
        "@id": "ex:jP",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Doe, Jane",
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "jdoe@example.org"
        }
      }
    ]
  },
  "schema:contributor": [
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": "editor",
      "schema:contributor": {
        "@id": "ex:PersonExample_zZc_asContributor",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Joe B. Test",
        "schema:alternateName": [
          "Test, J. B."
        ],
        "schema:affiliation": {
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "The Big Manufacturing Co."
        },
        "schema:description": "Metadata specialist, based in Portland, Maine",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "iY",
          "schema:url": "https://orcid.org/iY"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "joe@bmanuco.org"
        },
        "schema:sameAs": [
          "https://ark.org/46737",
          "uri:test:43737"
        ]
      }
    },
    {
      "@id": "ex:NyMWPlRtQizAFE"
    }
  ],
  "schema:publisher": {
    "@id": "ex:exampleOrg_fW",
    "@type": [
      "schema:Organization"
    ],
    "schema:additionalType": [
      {
        "@id": "schema:ResearchOrganization"
      },
      "university"
    ],
    "schema:name": "University of Arizona",
    "schema:alternateName": [
      "UAz"
    ],
    "schema:description": "University in Tucson, Arizona",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/ror"
      },
      "schema:value": "03m2x1q45",
      "schema:url": "https://ror.org/03m2x1q45"
    },
    "schema:sameAs": [
      "Wildcats"
    ]
  },
  "schema:provider": [
    {
      "@id": "ex:gDiAxjl",
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "Example Data Center"
    },
    {
      "@id": "ex:ihjJtFPNEKnGSFBcgS",
      "@type": [
        "schema:Person"
      ],
      "schema:name": "Smith, Robert",
      "schema:contactPoint": {
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "rsmith@example.org"
      }
    },
    {
      "@id": "https://ada.org/person/5489",
      "@type": [
        "schema:Person"
      ],
      "schema:contactPoint": {
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "a.king@nhm.ac.uk"
      },
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://orcid.org"
        },
        "schema:value": "0000-0001-6113-5417",
        "schema:url": "https://orcid.org/0000-0001-6113-5417"
      },
      "schema:name": "King, Ashley"
    }
  ],
  "schema:funding": [
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "lieopgXuumP"
      },
      "schema:name": "fhhbzh",
      "schema:funder": {
        "@id": "https://ror.org/3572wjht"
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "fMuiBjneudpV"
      },
      "schema:name": "MWoPQAqRYHobey",
      "schema:funder": {
        "@id": "https://ror.org/fnjrj68"
      }
    },
    {
      "@type": [
        "schema:MonetaryGrant"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "grant-id",
        "schema:value": "LZpo"
      },
      "schema:name": "ekckpBtI",
      "schema:funder": {
        "@id": "https://ror.org/sejer4w6u8"
      }
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "VwuIdrCrJSsrGATePg",
      "schema:contentUrl": "http://example.com/resource?foo=bar#fragment",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "MD5",
        "spdx:checksumValue": "e4d909c290d0fb1ca068ffaddf22cbd0"
      },
      "schema:provider": [
        {
          "@id": "ex:ABYcNWHKYhTiLLNEzJx",
          "@type": [
            "schema:Person"
          ],
          "schema:name": "Walker, Longin",
          "schema:alternateName": [
            "LWH"
          ],
          "schema:affiliation": {
            "@id": "ex:corzCgjNrGcH",
            "@type": [
              "schema:Organization"
            ],
            "schema:additionalType": [
              {
                "@id": "schema:NGO"
              }
            ],
            "schema:name": "Some Data Repository",
            "schema:alternateName": [
              "leJqYoxQIH"
            ],
            "schema:description": "vRzzUAmtNWLgZcgNIC",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": "KSgJJfyAuQPEX",
              "schema:value": "iFSyBdjVAxHmFOZVFg"
            },
            "schema:sameAs": [
              "ex:ITXGFU",
              "urn:test:WWcBivQCAO"
            ]
          },
          "schema:contactPoint": {
            "@type": [
              "schema:ContactPoint"
            ],
            "schema:email": "tom@ngo.net"
          },
          "schema:description": "Data Curator",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://identifiers.org/orcid"
            },
            "schema:value": "NfaMinUfHeMDEFNc",
            "schema:url": "http://orcid.org/NfaMinUfHeMDEFNc"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "MVMpmnCGAggEnsoEgJXH",
      "schema:contentUrl": "http://example.com/resource?foo=bar#fragment",
      "schema:encodingFormat": [
        "tNdpXaJgDeWbFkNM",
        "kpZDvhyVo",
        "sMUGwSqxWzJOYEb"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "j",
        "spdx:checksumValue": "098f6bcd4621d373cade4e832627b4f6"
      },
      "schema:provider": [
        {
          "@id": "ex:kNKPZsCSWMc",
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "SdeMvoPFxEaJOvQy",
          "schema:alternateName": [
            "WFcslOjvGZY"
          ],
          "schema:description": "ztcLdOAkQTKSPLZ",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "ex:oFIYAymjuGCPjDnSgmB"
            },
            "schema:url": "http://example.com/resource/WPfhCJyxiDcwgdHMemJd"
          }
        },
        {
          "@id": "ex:sr68lgy",
          "@type": [
            "schema:Organization"
          ],
          "schema:name": "Another Provider Org"
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Geochemistry analysis results",
      "schema:contentUrl": "http://example.com/data/geochem-results.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2"
      },
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "4.6 MB",
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:commentPrefix": "#",
      "cdif:skipRows": 0,
      "cdif:skipBlankRows": true,
      "cdif:quoteCharacter": "\"",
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
          "schema:value": 461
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
          "schema:value": 2
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:KJTFKurNFu"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "-9999",
          "cdif:defaultValue": "0.0",
          "cdif:decimalPositions": 4,
          "cdif:isRequired": false,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:OjHgIDO"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Gridded measurement data cube",
      "schema:contentUrl": "http://example.com/data/measurement-cube.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5"
      },
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:locator": "/measurements/wavelength",
          "cdif:nullSequence": "NaN",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:KJTFKurNFu"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:locator": "/measurements/intensity",
          "cdif:scale": 1000,
          "cdif:decimalPositions": 6,
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:OjHgIDO"
          }
        }
      ],
      "dcterms:conformsTo": [
        {
          "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
        }
      ]
    },
    {
      "@type": [
        "schema:WebAPI"
      ],
      "schema:serviceType": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "OGC API - Features",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://www.ogc.org/standards"
            },
            "schema:value": "ogcapi-features-1",
            "schema:url": "https://www.ogc.org/standard/ogcapi-features/"
          },
          "schema:inDefinedTermSet": "https://www.ogc.org/standards",
          "schema:termCode": "ogcapi-features"
        }
      ],
      "schema:termsOfService": [
        "Open access, no authentication required"
      ],
      "schema:documentation": {
        "@type": [
          "schema:CreativeWork",
          "dcat:Relationship"
        ],
        "schema:name": "OpenAPI specification for geochemistry data service",
        "schema:url": "http://example.com/api/v1/openapi.json"
      },
      "schema:potentialAction": [
        {
          "@type": [
            "schema:Action"
          ],
          "schema:name": "Query geochemistry features",
          "schema:target": {
            "@type": [
              "schema:EntryPoint"
            ],
            "schema:description": "OGC API Features endpoint returning geochemistry observations as CSV",
            "schema:urlTemplate": "http://example.com/api/v1/collections/geochem/items?f={format}&limit={limit}&offset={offset}",
            "schema:httpMethod": [
              "GET"
            ],
            "schema:contentType": [
              "text/csv",
              "application/geo+json"
            ]
          },
          "schema:result": {
            "@type": [
              "schema:DataDownload",
              "cdi:TabularTextDataSet",
              "cdi:PhysicalDataSet"
            ],
            "schema:name": "Geochemistry query results",
            "schema:contentUrl": "http://example.com/api/v1/collections/geochem/items?f=csv",
            "schema:encodingFormat": [
              "text/csv"
            ],
            "cdif:characterSet": "UTF-8",
            "schema:contentSize": "0.8 MB",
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
                "cdif:format": "decimal",
                "cdif:physicalDataType": "float64",
                "cdif:isRequired": true,
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:KJTFKurNFu"
                }
              },
              {
                "@type": [
                  "cdif:TextMapping"
                ],
                "cdif:index": 1,
                "cdif:format": "decimal",
                "cdif:physicalDataType": "float64",
                "cdif:isRequired": false,
                "cdif:formatsInstanceVariable": {
                  "@id": "ex:OjHgIDO"
                }
              }
            ],
            "dcterms:conformsTo": [
              {
                "@id": "http://www.opengis.net/def/nil/OGC/0/missing"
              }
            ]
          },
          "schema:object": {
            "@type": [
              "schema:DataFeed"
            ],
            "schema:description": "Geochemistry observations collection"
          },
          "schema:query-input": [
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "format",
              "schema:description": "Response format: csv or geojson",
              "schema:valueRequired": false,
              "schema:valuePattern": "csv|geojson"
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "limit",
              "schema:description": "Maximum number of features to return (default 100)",
              "schema:valueRequired": false
            },
            {
              "@type": [
                "schema:PropertyValueSpecification"
              ],
              "schema:valueName": "offset",
              "schema:description": "Starting index for pagination",
              "schema:valueRequired": false
            }
          ]
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "@id": "ex:KJTFKurNFu",
      "schema:name": "RbMivCtraTmzms",
      "schema:description": "EcbPmKQnMCgWozw",
      "schema:propertyID": [
        {
          "@id": "urn:test:GigjbPysIJ"
        },
        {
          "@id": "https://ark.org/bXEOCTwvICRc"
        }
      ],
      "schema:measurementTechnique": "some measurement technique",
      "schema:unitText": "furlongs",
      "schema:unitCode": "F",
      "schema:minValue": 67.0,
      "schema:maxValue": 98.0,
      "schema:url": "http://example.com/resource?foo=bar#furlong",
      "schema:identifier": "ex:KJTFKurNFu",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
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
      "cdif:simpleUnitOfMeasure": "Cel",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    },
    {
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "@id": "ex:OjHgIDO",
      "schema:name": "jzgZCegiTFYBSmsSh",
      "schema:description": "RGKBMBkScTTNQ",
      "schema:propertyID": [
        {
          "@id": "urn:properties:tzysaGTv"
        },
        {
          "@id": "ex:CUXfWZLdRkEAG"
        }
      ],
      "schema:measurementTechnique": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "a good technique",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://identifiers.org"
          },
          "schema:value": "igcJkZMJiKehgkPjMCp",
          "schema:url": "https://identifiers.org/technique/igcJkZMJiKehgkPjMCp"
        },
        "schema:inDefinedTermSet": "https://identifiers.org/technique/vocabulary",
        "schema:termCode": "agt"
      },
      "schema:unitText": "stone",
      "schema:unitCode": "S",
      "schema:minValue": 36.0,
      "schema:maxValue": 74.0,
      "schema:url": "http://example.com/resource?foo=bar#stone",
      "schema:identifier": "ex:OjHgIDO",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Measurement Depth"
      ],
      "cdif:simpleUnitOfMeasure": "m",
      "cdif:qualifies": {
        "@id": "ex:KJTFKurNFu"
      }
    }
  ],
  "schema:measurementTechnique": [
    "Conductivity-Temperature-Depth (CTD) profiler",
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "CTD profiler",
      "schema:identifier": "https://example.org/techniques/ctd",
      "schema:inDefinedTermSet": "https://example.org/techniques",
      "schema:termCode": "ctd"
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:identifier": "https://www.geonames.org/4965561",
      "schema:additionalType": [
        "marine-region"
      ],
      "schema:alternateName": [
        "Maine Gulf"
      ],
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      },
      "geosparql:hasGeometry": {
        "@type": [
          "sf:Polygon"
        ],
        "geosparql:asWKT": [
          {
            "@type": "geosparql:wktLiteral",
            "@value": "POLYGON((-71 41,-65 41,-65 45,-71 45,-71 41))"
          }
        ]
      }
    },
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Station GoM-A1",
      "schema:geo": {
        "@type": [
          "schema:GeoCoordinates"
        ],
        "schema:latitude": 43.5,
        "schema:longitude": -68.0
      }
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2025-09-01",
    {
      "@context": {
        "time": "http://www.w3.org/2006/time#",
        "schema": "http://schema.org/"
      },
      "@type": [
        "time:ProperInterval"
      ],
      "schema:description": "Monitoring window for ocean temperature 2024-2025 release",
      "time:hasBeginning": {
        "@type": [
          "time:Instant"
        ],
        "time:inTimePosition": {
          "@type": [
            "time:TimePosition"
          ],
          "time:hasTRS": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian",
          "time:numericPosition": 2024.0
        }
      },
      "time:hasEnd": {
        "@type": [
          "time:Instant"
        ],
        "time:inTimePosition": {
          "@type": [
            "time:TimePosition"
          ],
          "time:hasTRS": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian",
          "time:numericPosition": 2025.67
        }
      }
    }
  ],
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": "completeness",
      "dqv:value": "0.987"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@id": "https://example.org/quality/temperatureAccuracy"
      },
      "dqv:value": "high accuracy"
    },
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "dqv:isMeasurementOf": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "QARTOD primary level pass rate",
        "schema:identifier": "https://example.org/quality/qartod-pass-rate"
      },
      "dqv:value": "0.96"
    }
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
    "@id": "ex:BAaR",
    "schema:about": {
      "@id": "ex:YOPx"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
      }
    ],
    "schema:maintainer": {
      "@id": "ex:PersonExample_zZc",
      "@type": [
        "schema:Person"
      ],
      "schema:name": "Joe Test",
      "schema:alternateName": [
        "Test, Joe"
      ],
      "schema:affiliation": {
        "@id": "ex:maintainerAffiliation_3456",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Test organization"
      },
      "schema:description": "Metadata specialist, based in Portland, Maine",
      "schema:identifier": {
        "@id": "ex:maintainerIdentifier_3456",
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://doi.org"
        },
        "schema:value": "iY",
        "schema:url": "https://doi.org/iY"
      },
      "schema:contactPoint": {
        "@id": "ex:maintainerContactPoint_3456",
        "@type": [
          "schema:ContactPoint"
        ],
        "schema:email": "joe@bmanuco.org"
      },
      "schema:sameAs": [
        "https://ark.org/46737",
        "uri:test:43737"
      ]
    },
    "schema:sdDatePublished": "2025-10-25",
    "schema:includedInDataCatalog": {
      "@id": "ex:lIZkH",
      "@type": [
        "schema:DataCatalog"
      ],
      "schema:name": "naEEWHEjgvNFJy",
      "schema:url": "http://example.com/resource?foo=bar#fragment",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "ex:fGSg"
        },
        "schema:value": "vPADlYJkJuGgI",
        "schema:url": "http://example.com/resource?foo=bar#fragment"
      }
    }
  }
}
```

#### ttl
```ttl
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix ex: <https://example.org/> .
@prefix geosparql: <http://www.opengis.net/ont/geosparql#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix sf: <http://www.opengis.net/ont/sf#> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://ada.org/person/5489> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "a.king@nhm.ac.uk" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-6113-5417" ;
            schema1:value "0000-0001-6113-5417" ] ;
    schema1:name "King, Ashley" .

ex:ABYcNWHKYhTiLLNEzJx a schema1:Person ;
    schema1:affiliation ex:corzCgjNrGcH ;
    schema1:alternateName "LWH" ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "tom@ngo.net" ] ;
    schema1:description "Data Curator" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://identifiers.org/orcid> ;
            schema1:url "http://orcid.org/NfaMinUfHeMDEFNc" ;
            schema1:value "NfaMinUfHeMDEFNc" ] ;
    schema1:name "Walker, Longin" .

ex:BAaR a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:YOPx ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:includedInDataCatalog ex:lIZkH ;
    schema1:maintainer ex:PersonExample_zZc ;
    schema1:sdDatePublished "2025-10-25" .

ex:PersonExample_zZc a schema1:Person ;
    schema1:affiliation ex:maintainerAffiliation_3456 ;
    schema1:alternateName "Test, Joe" ;
    schema1:contactPoint ex:maintainerContactPoint_3456 ;
    schema1:description "Metadata specialist, based in Portland, Maine" ;
    schema1:identifier ex:maintainerIdentifier_3456 ;
    schema1:name "Joe Test" ;
    schema1:sameAs "https://ark.org/46737",
        "uri:test:43737" .

ex:PersonExample_zZc_asContributor a schema1:Person ;
    schema1:affiliation [ a schema1:Organization ;
            schema1:name "The Big Manufacturing Co." ] ;
    schema1:alternateName "Test, J. B." ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "joe@bmanuco.org" ] ;
    schema1:description "Metadata specialist, based in Portland, Maine" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/iY" ;
            schema1:value "iY" ] ;
    schema1:name "Joe B. Test" ;
    schema1:sameAs "https://ark.org/46737",
        "uri:test:43737" .

ex:YOPx a schema1:Dataset ;
    schema1:additionalType "test data description" ;
    schema1:conditionsOfAccess "LCY",
        "ihYojbwJyw",
        "jNv",
        "tfmbDGeiuEnuhfKBvk" ;
    schema1:contributor [ a schema1:Role ;
            schema1:contributor ex:PersonExample_zZc_asContributor ;
            schema1:roleName "editor" ],
        ex:NyMWPlRtQizAFE ;
    schema1:creator ( ex:mxxInaV ex:jP ) ;
    schema1:dateModified "2020-10-15" ;
    schema1:datePublished "2021-09-05" ;
    schema1:description "Auto generated from JSON schema, values are gobbledegoop. For testing" ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:TabularTextDataSet,
                schema1:DataDownload ;
            dcterms:conformsTo <http://www.opengis.net/def/nil/OGC/0/missing> ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "countColumns" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
                    schema1:value 2 ],
                [ a schema1:PropertyValue ;
                    schema1:name "countRows" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
                    schema1:value 461 ] ;
            schema1:contentSize "4.6 MB" ;
            schema1:contentUrl "http://example.com/data/geochem-results.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "Geochemistry analysis results" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2" ] ;
            cdif:characterSet "UTF-8" ;
            cdif:commentPrefix "#" ;
            cdif:delimiter "," ;
            cdif:hasHeader true ;
            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                    cdif:decimalPositions 4 ;
                    cdif:defaultValue "0.0" ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:OjHgIDO ;
                    cdif:index 1 ;
                    cdif:isRequired false ;
                    cdif:nullSequence "-9999" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:KJTFKurNFu ;
                    cdif:index 0 ;
                    cdif:isRequired true ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ] ;
            cdif:headerRowCount 1 ;
            cdif:isDelimited true ;
            cdif:quoteCharacter "\"" ;
            cdif:skipBlankRows true ;
            cdif:skipRows 0 ],
        [ a cdi:PhysicalDataSet,
                cdi:StructuredDataSet,
                schema1:DataDownload ;
            dcterms:conformsTo <http://www.opengis.net/def/nil/OGC/0/missing> ;
            schema1:contentUrl "http://example.com/data/measurement-cube.nc" ;
            schema1:encodingFormat "application/x-netcdf" ;
            schema1:name "Gridded measurement data cube" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5" ] ;
            cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
                    cdif:decimalPositions 6 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:OjHgIDO ;
                    cdif:isRequired true ;
                    cdif:locator "/measurements/intensity" ;
                    cdif:physicalDataType "float32" ;
                    cdif:scale 1000 ],
                [ a cdif:LocatorMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:KJTFKurNFu ;
                    cdif:isRequired true ;
                    cdif:locator "/measurements/wavelength" ;
                    cdif:nullSequence "NaN" ;
                    cdif:physicalDataType "float32" ] ],
        [ a cdi:PhysicalDataSet,
                schema1:DataDownload ;
            dcterms:conformsTo <http://www.opengis.net/def/nil/OGC/0/missing> ;
            schema1:contentUrl "http://example.com/resource?foo=bar#fragment" ;
            schema1:encodingFormat "kpZDvhyVo",
                "sMUGwSqxWzJOYEb",
                "tNdpXaJgDeWbFkNM" ;
            schema1:name "MVMpmnCGAggEnsoEgJXH" ;
            schema1:provider ex:kNKPZsCSWMc,
                ex:sr68lgy ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "j" ;
                    spdx:checksumValue "098f6bcd4621d373cade4e832627b4f6" ] ],
        [ a cdi:PhysicalDataSet,
                schema1:DataDownload ;
            dcterms:conformsTo <http://www.opengis.net/def/nil/OGC/0/missing> ;
            schema1:contentUrl "http://example.com/resource?foo=bar#fragment" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "VwuIdrCrJSsrGATePg" ;
            schema1:provider ex:ABYcNWHKYhTiLLNEzJx ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "MD5" ;
                    spdx:checksumValue "e4d909c290d0fb1ca068ffaddf22cbd0" ] ],
        [ a schema1:WebAPI ;
            schema1:documentation [ a schema1:CreativeWork,
                        dcat:Relationship ;
                    schema1:name "OpenAPI specification for geochemistry data service" ;
                    schema1:url "http://example.com/api/v1/openapi.json" ] ;
            schema1:potentialAction [ a schema1:Action ;
                    schema1:name "Query geochemistry features" ;
                    schema1:object [ a schema1:DataFeed ;
                            schema1:description "Geochemistry observations collection" ] ;
                    schema1:query-input [ a schema1:PropertyValueSpecification ;
                            schema1:description "Maximum number of features to return (default 100)" ;
                            schema1:valueName "limit" ;
                            schema1:valueRequired false ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:description "Response format: csv or geojson" ;
                            schema1:valueName "format" ;
                            schema1:valuePattern "csv|geojson" ;
                            schema1:valueRequired false ],
                        [ a schema1:PropertyValueSpecification ;
                            schema1:description "Starting index for pagination" ;
                            schema1:valueName "offset" ;
                            schema1:valueRequired false ] ;
                    schema1:result [ a cdi:PhysicalDataSet,
                                cdi:TabularTextDataSet,
                                schema1:DataDownload ;
                            dcterms:conformsTo <http://www.opengis.net/def/nil/OGC/0/missing> ;
                            schema1:contentSize "0.8 MB" ;
                            schema1:contentUrl "http://example.com/api/v1/collections/geochem/items?f=csv" ;
                            schema1:encodingFormat "text/csv" ;
                            schema1:name "Geochemistry query results" ;
                            cdif:characterSet "UTF-8" ;
                            cdif:delimiter "," ;
                            cdif:hasHeader true ;
                            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                                    cdif:format "decimal" ;
                                    cdif:formatsInstanceVariable ex:KJTFKurNFu ;
                                    cdif:index 0 ;
                                    cdif:isRequired true ;
                                    cdif:physicalDataType "float64" ],
                                [ a cdif:TextMapping ;
                                    cdif:format "decimal" ;
                                    cdif:formatsInstanceVariable ex:OjHgIDO ;
                                    cdif:index 1 ;
                                    cdif:isRequired false ;
                                    cdif:physicalDataType "float64" ] ;
                            cdif:headerRowCount 1 ;
                            cdif:isDelimited true ] ;
                    schema1:target [ a schema1:EntryPoint ;
                            schema1:contentType "application/geo+json",
                                "text/csv" ;
                            schema1:description "OGC API Features endpoint returning geochemistry observations as CSV" ;
                            schema1:httpMethod "GET" ;
                            schema1:urlTemplate "http://example.com/api/v1/collections/geochem/items?f={format}&limit={limit}&offset={offset}" ] ] ;
            schema1:serviceType [ a schema1:DefinedTerm ;
                    schema1:identifier [ a schema1:PropertyValue ;
                            schema1:propertyID <https://www.ogc.org/standards> ;
                            schema1:url "https://www.ogc.org/standard/ogcapi-features/" ;
                            schema1:value "ogcapi-features-1" ] ;
                    schema1:inDefinedTermSet "https://www.ogc.org/standards" ;
                    schema1:name "OGC API - Features" ;
                    schema1:termCode "ogcapi-features" ] ;
            schema1:termsOfService "Open access, no authentication required" ] ;
    schema1:funding [ a schema1:MonetaryGrant ;
            schema1:funder <https://ror.org/3572wjht> ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID "grant-id" ;
                    schema1:value "lieopgXuumP" ] ;
            schema1:name "fhhbzh" ],
        [ a schema1:MonetaryGrant ;
            schema1:funder <https://ror.org/fnjrj68> ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID "grant-id" ;
                    schema1:value "fMuiBjneudpV" ] ;
            schema1:name "MWoPQAqRYHobey" ],
        [ a schema1:MonetaryGrant ;
            schema1:funder <https://ror.org/sejer4w6u8> ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID "grant-id" ;
                    schema1:value "LZpo" ] ;
            schema1:name "ekckpBtI" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "uSNzhqeEQPKhCj" ;
            schema1:url "http://identifiers.org/sandbox/uSNzhqeEQPKhCj" ] ;
    schema1:inLanguage "bYiJT" ;
    schema1:keywords [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID ex:rIPXjaCPQX ;
                    schema1:url "http://example.com/resource/PVSajGtBPsLzeCTLvt" ;
                    schema1:value "PVSajGtBPsLzeCTLv" ] ;
            schema1:inDefinedTermSet "EfagQEQtAkwMBDvfKznc" ;
            schema1:name "MiSqvcp" ;
            schema1:termCode "bzOl" ],
        [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://resource.org/identifier> ;
                    schema1:url "http://example.com/resource/tdUMYBItIwdJe" ;
                    schema1:value "tdUMYBItIwdJe" ] ;
            schema1:inDefinedTermSet "sqH" ;
            schema1:name "TiMuawt" ;
            schema1:termCode "RUUxHY" ] ;
    schema1:license "Kmp",
        "dXhuFoqL" ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:identifier "https://example.org/techniques/ctd" ;
            schema1:inDefinedTermSet "https://example.org/techniques" ;
            schema1:name "CTD profiler" ;
            schema1:termCode "ctd" ],
        "Conductivity-Temperature-Depth (CTD) profiler" ;
    schema1:name "Test dataset" ;
    schema1:provider <https://ada.org/person/5489>,
        ex:gDiAxjl,
        ex:ihjJtFPNEKnGSFBcgS ;
    schema1:publisher ex:exampleOrg_fW ;
    schema1:publishingPrinciples "rxZsrPAbJrIGGgDVJ" ;
    schema1:relatedLink [ a schema1:LinkRole ;
            schema1:linkRelationship "BOoRREnpDEUrdNaV" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:encodingFormat "FNoslhw" ;
                    schema1:name "atsDYJxuhHpivqLmw" ;
                    schema1:url "http://example.com/resource?foo=bar#fragment" ] ],
        [ a schema1:LinkRole ;
            schema1:linkRelationship "lfCzUaoftdtTPAhMnpC" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:encodingFormat "gompgHAN" ;
                    schema1:name "oAuxEutsTEiB" ;
                    schema1:url "http://example.com/resource?foo=bar#fragment" ] ] ;
    schema1:sameAs [ a schema1:PropertyValue ;
            schema1:propertyID <urn:idorg:test> ;
            schema1:value "urn:idorg:test:p45689" ] ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:additionalType "marine-region" ;
            schema1:alternateName "Maine Gulf" ;
            schema1:geo [ a schema1:GeoShape ;
                    schema1:box "41.0 -71.0 45.0 -65.0" ] ;
            schema1:identifier "https://www.geonames.org/4965561" ;
            schema1:name "Gulf of Maine" ;
            geosparql:hasGeometry [ a sf:Polygon ;
                    geosparql:asWKT "POLYGON((-71 41,-65 41,-65 45,-71 45,-71 41))"^^geosparql:wktLiteral ] ],
        [ a schema1:Place ;
            schema1:geo [ a schema1:GeoCoordinates ;
                    schema1:latitude 4.35e+01 ;
                    schema1:longitude -6.8e+01 ] ;
            schema1:name "Station GoM-A1" ] ;
    schema1:subjectOf ex:BAaR ;
    schema1:temporalCoverage [ a time:ProperInterval ;
            schema1:description "Monitoring window for ocean temperature 2024-2025 release" ;
            time:hasBeginning [ a time:Instant ;
                    time:inTimePosition [ a time:TimePosition ;
                            time:hasTRS "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian" ;
                            time:numericPosition 2.024e+03 ] ] ;
            time:hasEnd [ a time:Instant ;
                    time:inTimePosition [ a time:TimePosition ;
                            time:hasTRS "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian" ;
                            time:numericPosition 2.02567e+03 ] ] ],
        "2024-01-01/2025-09-01" ;
    schema1:url "http://example.com/resource?foo=bar#fragment" ;
    schema1:variableMeasured ex:KJTFKurNFu,
        ex:OjHgIDO ;
    schema1:version "OVVAYgJhmFkXyVyedlVo" ;
    dqv:hasQualityMeasurement [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf "completeness" ;
            dqv:value "0.987" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf <https://example.org/quality/temperatureAccuracy> ;
            dqv:value "high accuracy" ],
        [ a dqv:QualityMeasurement ;
            dqv:isMeasurementOf [ a schema1:DefinedTerm ;
                    schema1:identifier "https://example.org/quality/qartod-pass-rate" ;
                    schema1:name "QARTOD primary level pass rate" ] ;
            dqv:value "0.96" ] .

ex:corzCgjNrGcH a schema1:Organization ;
    schema1:additionalType schema1:NGO ;
    schema1:alternateName "leJqYoxQIH" ;
    schema1:description "vRzzUAmtNWLgZcgNIC" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "KSgJJfyAuQPEX" ;
            schema1:value "iFSyBdjVAxHmFOZVFg" ] ;
    schema1:name "Some Data Repository" ;
    schema1:sameAs "ex:ITXGFU",
        "urn:test:WWcBivQCAO" .

ex:exampleOrg_fW a schema1:Organization ;
    schema1:additionalType schema1:ResearchOrganization,
        "university" ;
    schema1:alternateName "UAz" ;
    schema1:description "University in Tucson, Arizona" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/ror> ;
            schema1:url "https://ror.org/03m2x1q45" ;
            schema1:value "03m2x1q45" ] ;
    schema1:name "University of Arizona" ;
    schema1:sameAs "Wildcats" .

ex:gDiAxjl a schema1:Organization ;
    schema1:name "Example Data Center" .

ex:ihjJtFPNEKnGSFBcgS a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "rsmith@example.org" ] ;
    schema1:name "Smith, Robert" .

ex:jP a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "jdoe@example.org" ] ;
    schema1:name "Doe, Jane" .

ex:kNKPZsCSWMc a schema1:Organization ;
    schema1:alternateName "WFcslOjvGZY" ;
    schema1:description "ztcLdOAkQTKSPLZ" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID ex:oFIYAymjuGCPjDnSgmB ;
            schema1:url "http://example.com/resource/WPfhCJyxiDcwgdHMemJd" ] ;
    schema1:name "SdeMvoPFxEaJOvQy" .

ex:lIZkH a schema1:DataCatalog ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID ex:fGSg ;
            schema1:url "http://example.com/resource?foo=bar#fragment" ;
            schema1:value "vPADlYJkJuGgI" ] ;
    schema1:name "naEEWHEjgvNFJy" ;
    schema1:url "http://example.com/resource?foo=bar#fragment" .

ex:maintainerAffiliation_3456 a schema1:Organization ;
    schema1:name "Test organization" .

ex:maintainerContactPoint_3456 a schema1:ContactPoint ;
    schema1:email "joe@bmanuco.org" .

ex:maintainerIdentifier_3456 a schema1:PropertyValue ;
    schema1:propertyID <https://doi.org> ;
    schema1:url "https://doi.org/iY" ;
    schema1:value "iY" .

ex:mxxInaV a schema1:Organization ;
    schema1:affiliation ex:xblzSwEYJKBPpkK ;
    schema1:alternateName "MwsoNGVEp" ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "tready@email.ocm" ] ;
    schema1:description "ypZ" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "ciZyuOzfhVSPdWi" ;
            schema1:url "http://example.com/resource?foo=bar#fragment" ;
            schema1:value "JqLmJhoyFPhsmW" ] ;
    schema1:name "AEbcNvM" ;
    schema1:sameAs "ex:IgH",
        "ex:pMPylNhiMvfC" .

ex:sr68lgy a schema1:Organization ;
    schema1:name "Another Provider Org" .

ex:xblzSwEYJKBPpkK a schema1:Organization ;
    schema1:additionalType schema1:GovernmentOrganization,
        schema1:Project,
        schema1:ResearchOrganization ;
    schema1:alternateName "TrAuXgjTOCmJVTaf" ;
    schema1:description "wwcOQoCbUe" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "oyvigoDvYFCGEkFc" ;
            schema1:url "http://example.com/resource?foo=bar#fragment" ;
            schema1:value "tMxtQyCUFptzpXj" ] ;
    schema1:name "mDjEBamofgiqGBqfQGfe" ;
    schema1:sameAs "AsoXEfDoLipcJw",
        "K" .

ex:OjHgIDO a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "RGKBMBkScTTNQ" ;
    schema1:identifier "ex:OjHgIDO" ;
    schema1:maxValue 7.4e+01 ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://identifiers.org> ;
                    schema1:url "https://identifiers.org/technique/igcJkZMJiKehgkPjMCp" ;
                    schema1:value "igcJkZMJiKehgkPjMCp" ] ;
            schema1:inDefinedTermSet "https://identifiers.org/technique/vocabulary" ;
            schema1:name "a good technique" ;
            schema1:termCode "agt" ] ;
    schema1:minValue 3.6e+01 ;
    schema1:name "jzgZCegiTFYBSmsSh" ;
    schema1:propertyID ex:CUXfWZLdRkEAG,
        <urn:properties:tzysaGTv> ;
    schema1:unitCode "S" ;
    schema1:unitText "stone" ;
    schema1:url "http://example.com/resource?foo=bar#stone" ;
    cdif:displayLabel "Measurement Depth" ;
    cdif:hasIntendedDataType "xsd:float" ;
    cdif:physicalDataType "float32" ;
    cdif:qualifies ex:KJTFKurNFu ;
    cdif:role "Dimension" ;
    cdif:simpleUnitOfMeasure "m" .

ex:KJTFKurNFu a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "EcbPmKQnMCgWozw" ;
    schema1:identifier "ex:KJTFKurNFu" ;
    schema1:maxValue 9.8e+01 ;
    schema1:measurementTechnique "some measurement technique" ;
    schema1:minValue 6.7e+01 ;
    schema1:name "RbMivCtraTmzms" ;
    schema1:propertyID <https://ark.org/bXEOCTwvICRc>,
        <urn:test:GigjbPysIJ> ;
    schema1:unitCode "F" ;
    schema1:unitText "furlongs" ;
    schema1:url "http://example.com/resource?foo=bar#furlong" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:inDefinedTermSet "http://qudt.org/vocab/unit/" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea Water Temperature" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "Cel" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/> .


```


### Dimensional (data cube) example.
Gridded sea-water temperature in a single NetCDF file. The distribution is
typed as cdi:StructuredDataSet and the four dimension variables (time, depth,
latitude, longitude) plus the temperature measure are declared as
InstanceVariables with cdif:role of Dimension or Measure. Physical mappings
use cdif:locator to point at the NetCDF variable paths.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:gom-temp-cube-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine gridded sea temperature, 2024-2025",
  "schema:description": "Monthly sea-water temperature regridded onto a 0.1-degree lat/lon mesh at 24 standard depth levels. Single NetCDF file with a 4-D measurement array indexed by time, depth, latitude, and longitude.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.4242424",
    "schema:url": "https://doi.org/10.5281/zenodo.4242424"
  },
  "schema:version": "1.0.0",
  "schema:dateModified": "2025-10-02",
  "schema:datePublished": "2025-10-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "ocean temperature",
    "Gulf of Maine",
    "gridded data",
    "reanalysis"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Gulf of Maine temperature cube (NetCDF-4)",
      "schema:contentUrl": "https://example.org/data/gom-temp-cube-2025.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "schema:contentSize": "184.6 MB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "9f3c1a0b4e8d2f1e7a6c5b4d3a2918f0e1d2c3b4a5968778a9b0c1d2e3f40516"
      },
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/time",
          "cdif:format": "days since 2024-01-01",
          "cdif:physicalDataType": "int32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-time"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/depth",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-depth"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/lat",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-lat"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/lon",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-lon"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/temperature",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:nullSequence": "NaN",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-time",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "time",
      "schema:description": "Mid-month timestamp of the monthly mean field.",
      "cdif:physicalDataType": "int32",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Time"
      ],
      "cdif:simpleUnitOfMeasure": "d",
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "days since 2024-01-01",
        "schema:identifier": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian"
      }
    },
    {
      "@id": "ex:var-depth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "depth",
      "schema:description": "Standard ocean depth level below sea surface.",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": 0.0,
      "schema:maxValue": 4000.0,
      "cdif:displayLabel": [
        "Depth below sea surface"
      ],
      "cdif:simpleUnitOfMeasure": "m",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/DEPHPR01/"
        }
      ]
    },
    {
      "@id": "ex:var-lat",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "latitude",
      "schema:description": "Cell-centre latitude (WGS84).",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": 41.0,
      "schema:maxValue": 45.0,
      "cdif:displayLabel": [
        "Latitude"
      ],
      "cdif:simpleUnitOfMeasure": "deg",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P02/current/SDN_LAT/"
        }
      ]
    },
    {
      "@id": "ex:var-lon",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "longitude",
      "schema:description": "Cell-centre longitude (WGS84).",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": -71.0,
      "schema:maxValue": -65.0,
      "cdif:displayLabel": [
        "Longitude"
      ],
      "cdif:simpleUnitOfMeasure": "deg",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P02/current/SDN_LON/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sea_water_temperature",
      "schema:description": "Monthly mean in-situ sea-water temperature for the cell.",
      "schema:measurementTechnique": "Optimal interpolation of CTD and ARGO float observations",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ],
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 28.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2025-09-30"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-temp-cube-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-temp-cube-2025"
    },
    "schema:sdDatePublished": "2025-10-15",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:gom-temp-cube-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine gridded sea temperature, 2024-2025",
  "schema:description": "Monthly sea-water temperature regridded onto a 0.1-degree lat/lon mesh at 24 standard depth levels. Single NetCDF file with a 4-D measurement array indexed by time, depth, latitude, and longitude.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.4242424",
    "schema:url": "https://doi.org/10.5281/zenodo.4242424"
  },
  "schema:version": "1.0.0",
  "schema:dateModified": "2025-10-02",
  "schema:datePublished": "2025-10-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "ocean temperature",
    "Gulf of Maine",
    "gridded data",
    "reanalysis"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:StructuredDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Gulf of Maine temperature cube (NetCDF-4)",
      "schema:contentUrl": "https://example.org/data/gom-temp-cube-2025.nc",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "schema:contentSize": "184.6 MB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "9f3c1a0b4e8d2f1e7a6c5b4d3a2918f0e1d2c3b4a5968778a9b0c1d2e3f40516"
      },
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/time",
          "cdif:format": "days since 2024-01-01",
          "cdif:physicalDataType": "int32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-time"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/depth",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-depth"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/lat",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-lat"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/lon",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-lon"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/temperature",
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float32",
          "cdif:nullSequence": "NaN",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-time",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "time",
      "schema:description": "Mid-month timestamp of the monthly mean field.",
      "cdif:physicalDataType": "int32",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Time"
      ],
      "cdif:simpleUnitOfMeasure": "d",
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "days since 2024-01-01",
        "schema:identifier": "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian"
      }
    },
    {
      "@id": "ex:var-depth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "depth",
      "schema:description": "Standard ocean depth level below sea surface.",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": 0.0,
      "schema:maxValue": 4000.0,
      "cdif:displayLabel": [
        "Depth below sea surface"
      ],
      "cdif:simpleUnitOfMeasure": "m",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/DEPHPR01/"
        }
      ]
    },
    {
      "@id": "ex:var-lat",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "latitude",
      "schema:description": "Cell-centre latitude (WGS84).",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": 41.0,
      "schema:maxValue": 45.0,
      "cdif:displayLabel": [
        "Latitude"
      ],
      "cdif:simpleUnitOfMeasure": "deg",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P02/current/SDN_LAT/"
        }
      ]
    },
    {
      "@id": "ex:var-lon",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "longitude",
      "schema:description": "Cell-centre longitude (WGS84).",
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Dimension",
      "schema:minValue": -71.0,
      "schema:maxValue": -65.0,
      "cdif:displayLabel": [
        "Longitude"
      ],
      "cdif:simpleUnitOfMeasure": "deg",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P02/current/SDN_LON/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sea_water_temperature",
      "schema:description": "Monthly mean in-situ sea-water temperature for the cell.",
      "schema:measurementTechnique": "Optimal interpolation of CTD and ARGO float observations",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ],
      "cdif:physicalDataType": "float32",
      "cdif:hasIntendedDataType": "xsd:float",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 28.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/"
        }
      ]
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2025-09-30"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-temp-cube-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-temp-cube-2025"
    },
    "schema:sdDatePublished": "2025-10-15",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix ex: <https://example.org/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:gom-temp-cube-2025 a schema1:Dataset ;
    schema1:creator ( <https://ror.org/03m2x1q45> ) ;
    schema1:dateModified "2025-10-02" ;
    schema1:datePublished "2025-10-15" ;
    schema1:description "Monthly sea-water temperature regridded onto a 0.1-degree lat/lon mesh at 24 standard depth levels. Single NetCDF file with a 4-D measurement array indexed by time, depth, latitude, and longitude." ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:StructuredDataSet,
                schema1:DataDownload ;
            schema1:contentSize "184.6 MB" ;
            schema1:contentUrl "https://example.org/data/gom-temp-cube-2025.nc" ;
            schema1:encodingFormat "application/x-netcdf" ;
            schema1:name "Gulf of Maine temperature cube (NetCDF-4)" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "9f3c1a0b4e8d2f1e7a6c5b4d3a2918f0e1d2c3b4a5968778a9b0c1d2e3f40516" ] ;
            cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-lat ;
                    cdif:isRequired true ;
                    cdif:locator "/lat" ;
                    cdif:physicalDataType "float32" ],
                [ a cdif:LocatorMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-lon ;
                    cdif:isRequired true ;
                    cdif:locator "/lon" ;
                    cdif:physicalDataType "float32" ],
                [ a cdif:LocatorMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-temperature ;
                    cdif:isRequired true ;
                    cdif:locator "/temperature" ;
                    cdif:nullSequence "NaN" ;
                    cdif:physicalDataType "float32" ],
                [ a cdif:LocatorMapping ;
                    cdif:format "days since 2024-01-01" ;
                    cdif:formatsInstanceVariable ex:var-time ;
                    cdif:isRequired true ;
                    cdif:locator "/time" ;
                    cdif:physicalDataType "int32" ],
                [ a cdif:LocatorMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-depth ;
                    cdif:isRequired true ;
                    cdif:locator "/depth" ;
                    cdif:physicalDataType "float32" ] ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.5281/zenodo.4242424" ;
            schema1:value "10.5281/zenodo.4242424" ] ;
    schema1:keywords "Gulf of Maine",
        "gridded data",
        "ocean temperature",
        "reanalysis" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Gulf of Maine gridded sea temperature, 2024-2025" ;
    schema1:publisher <https://ror.org/03m2x1q45> ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:geo [ a schema1:GeoShape ;
                    schema1:box "41.0 -71.0 45.0 -65.0" ] ;
            schema1:name "Gulf of Maine" ] ;
    schema1:subjectOf <https://example.org/gom-temp-cube-2025/catalog-record> ;
    schema1:temporalCoverage "2024-01-01/2025-09-30" ;
    schema1:variableMeasured ex:var-depth,
        ex:var-lat,
        ex:var-lon,
        ex:var-temperature,
        ex:var-time ;
    schema1:version "1.0.0" .

<https://example.org/gom-temp-cube-2025/catalog-record> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:gom-temp-cube-2025 ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:sdDatePublished "2025-10-15" .

ex:var-depth a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Standard ocean depth level below sea surface." ;
    schema1:maxValue 4e+03 ;
    schema1:minValue 0e+00 ;
    schema1:name "depth" ;
    cdif:displayLabel "Depth below sea surface" ;
    cdif:hasIntendedDataType "xsd:float" ;
    cdif:physicalDataType "float32" ;
    cdif:role "Dimension" ;
    cdif:simpleUnitOfMeasure "m" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/DEPHPR01/> .

ex:var-lat a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Cell-centre latitude (WGS84)." ;
    schema1:maxValue 4.5e+01 ;
    schema1:minValue 4.1e+01 ;
    schema1:name "latitude" ;
    cdif:displayLabel "Latitude" ;
    cdif:hasIntendedDataType "xsd:float" ;
    cdif:physicalDataType "float32" ;
    cdif:role "Dimension" ;
    cdif:simpleUnitOfMeasure "deg" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P02/current/SDN_LAT/> .

ex:var-lon a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Cell-centre longitude (WGS84)." ;
    schema1:maxValue -6.5e+01 ;
    schema1:minValue -7.1e+01 ;
    schema1:name "longitude" ;
    cdif:displayLabel "Longitude" ;
    cdif:hasIntendedDataType "xsd:float" ;
    cdif:physicalDataType "float32" ;
    cdif:role "Dimension" ;
    cdif:simpleUnitOfMeasure "deg" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P02/current/SDN_LON/> .

ex:var-temperature a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Monthly mean in-situ sea-water temperature for the cell." ;
    schema1:maxValue 2.8e+01 ;
    schema1:measurementTechnique "Optimal interpolation of CTD and ARGO float observations" ;
    schema1:minValue -2e+00 ;
    schema1:name "sea_water_temperature" ;
    schema1:propertyID <http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/> ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea-water temperature" ;
    cdif:hasIntendedDataType "xsd:float" ;
    cdif:physicalDataType "float32" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "Cel" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/TEMPST01/> .

ex:var-time a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Mid-month timestamp of the monthly mean field." ;
    schema1:name "time" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian" ;
            schema1:name "days since 2024-01-01" ] ;
    cdif:displayLabel "Time" ;
    cdif:hasIntendedDataType "xsd:date" ;
    cdif:physicalDataType "int32" ;
    cdif:role "Dimension" ;
    cdif:simpleUnitOfMeasure "d" .

<https://ror.org/03m2x1q45> a schema1:Organization ;
    schema1:name "University of Arizona" .


```


### Wide (one row per unit) example.
Monthly water-quality observations in wide form: one row per (station,
sample_date) and one column per measured parameter. Distribution is typed as
cdi:TabularTextDataSet. InstanceVariable roles are UnitIdentifier (station),
Attribute (date), and Measure (pH, temperature, salinity, dissolved oxygen).
cdif:hasPrimaryKey wires the (station, sample_date) composite key.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:description": "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.5151515",
    "schema:url": "https://doi.org/10.5281/zenodo.5151515"
  },
  "schema:version": "2025.10",
  "schema:dateModified": "2025-10-20",
  "schema:datePublished": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "monitoring",
    "wide format"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Wide-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "312 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"}
          ],
          "schema:name": "countRows",
          "schema:value": 144
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"}
          ],
          "schema:name": "countColumns",
          "schema:value": 6
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 3,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; primary key component.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected; primary key component.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH of the water sample (unitless).",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ],
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Sea-water temperature at sample depth.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity (PSU).",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen concentration in water.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:gom-water-quality-wide-2025/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-station"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-sample-date"
        },
        "cdif:value": 2
      }
    ]
  },
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:description": "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.5151515",
    "schema:url": "https://doi.org/10.5281/zenodo.5151515"
  },
  "schema:version": "2025.10",
  "schema:dateModified": "2025-10-20",
  "schema:datePublished": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "monitoring",
    "wide format"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Wide-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "312 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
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
          "schema:value": 144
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
          "schema:value": 6
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 3,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; primary key component.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected; primary key component.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH of the water sample (unitless).",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ],
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Sea-water temperature at sample depth.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity (PSU).",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen concentration in water.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:gom-water-quality-wide-2025/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-station"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-sample-date"
        },
        "cdif:value": 2
      }
    ]
  },
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix ex: <https://example.org/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:gom-water-quality-wide-2025 a schema1:Dataset ;
    schema1:creator ( <https://ror.org/03m2x1q45> ) ;
    schema1:dateModified "2025-10-20" ;
    schema1:datePublished "2025-10-20" ;
    schema1:description "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair." ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:TabularTextDataSet,
                schema1:DataDownload ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "countColumns" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
                    schema1:value 6 ],
                [ a schema1:PropertyValue ;
                    schema1:name "countRows" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
                    schema1:value 144 ] ;
            schema1:contentSize "312 KB" ;
            schema1:contentUrl "https://example.org/data/gom-water-quality-wide-2025.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "Wide-form water-quality observations (CSV)" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e" ] ;
            cdif:characterSet "UTF-8" ;
            cdif:delimiter "," ;
            cdif:hasHeader true ;
            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-oxygen ;
                    cdif:index 5 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-ph ;
                    cdif:index 2 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-temperature ;
                    cdif:index 3 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 3 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-salinity ;
                    cdif:index 4 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:format "YYYY-MM-DD" ;
                    cdif:formatsInstanceVariable ex:var-sample-date ;
                    cdif:index 1 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "date" ],
                [ a cdif:TextMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable ex:var-station ;
                    cdif:index 0 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "string" ] ;
            cdif:headerRowCount 1 ;
            cdif:isDelimited true ;
            cdif:quoteCharacter "\"" ;
            cdif:skipBlankRows true ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.5281/zenodo.5151515" ;
            schema1:value "10.5281/zenodo.5151515" ] ;
    schema1:keywords "Gulf of Maine",
        "monitoring",
        "water quality",
        "wide format" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:measurementTechnique "CTD profiler",
        "Glass electrode pH meter",
        "Optode dissolved-oxygen sensor" ;
    schema1:name "Gulf of Maine water-quality monitoring stations, 2025 (wide form)" ;
    schema1:publisher <https://ror.org/03m2x1q45> ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:geo [ a schema1:GeoShape ;
                    schema1:box "41.0 -71.0 45.0 -65.0" ] ;
            schema1:name "Gulf of Maine" ] ;
    schema1:subjectOf <https://example.org/gom-water-quality-wide-2025/catalog-record> ;
    schema1:temporalCoverage "2025-01-01/2025-12-31" ;
    schema1:variableMeasured ex:var-oxygen,
        ex:var-ph,
        ex:var-salinity,
        ex:var-sample-date,
        ex:var-station,
        ex:var-temperature ;
    schema1:version "2025.10" ;
    cdif:hasPrimaryKey <https://example.org/gom-water-quality-wide-2025/pk> .

<https://example.org/gom-water-quality-wide-2025/catalog-record> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:gom-water-quality-wide-2025 ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:sdDatePublished "2025-10-20" .

<https://example.org/gom-water-quality-wide-2025/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes ex:var-sample-date ;
            cdif:value 2 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes ex:var-station ;
            cdif:value 1 ] .

ex:var-oxygen a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Dissolved oxygen concentration in water." ;
    schema1:maxValue 1.5e+01 ;
    schema1:measurementTechnique "Optode sensor" ;
    schema1:minValue 0e+00 ;
    schema1:name "dissolved_oxygen" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/MilliGM-PER-L" ;
            schema1:name "milligram per litre" ] ;
    cdif:displayLabel "Dissolved oxygen" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "mg/L" .

ex:var-ph a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "pH of the water sample (unitless)." ;
    schema1:maxValue 1.4e+01 ;
    schema1:measurementTechnique "Glass electrode, two-point calibration" ;
    schema1:minValue 0e+00 ;
    schema1:name "ph" ;
    schema1:propertyID <http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/> ;
    cdif:displayLabel "pH" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/> .

ex:var-salinity a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Practical salinity (PSU)." ;
    schema1:maxValue 4.2e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue 0e+00 ;
    schema1:name "salinity" ;
    cdif:displayLabel "Practical salinity" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/> .

ex:var-temperature a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Sea-water temperature at sample depth." ;
    schema1:maxValue 3e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue -2e+00 ;
    schema1:name "temperature" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea-water temperature" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "Cel" .

<https://ror.org/03m2x1q45> a schema1:Organization ;
    schema1:name "University of Arizona" .

ex:var-sample-date a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Date the water sample was collected; primary key component." ;
    schema1:name "sample_date" ;
    cdif:displayLabel "Sampling date" ;
    cdif:hasIntendedDataType "xsd:date" ;
    cdif:physicalDataType "date" ;
    cdif:role "Dimension" .

ex:var-station a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Monitoring station identifier; primary key component." ;
    schema1:name "station_id" ;
    cdif:displayLabel "Monitoring station" ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:role "UnitIdentifier" .


```


### Wide example with a plain-string identifier.
The same wide-form record as above, differing in exactly two respects:
schema:identifier is a bare DOI string rather than a structured
schema:PropertyValue carrying propertyID / value / url, and schema:version and
schema:datePublished are omitted. No other path differs in value. Read it
against the previous example when deciding which identifier form to emit --
both validate.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:description": "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair.",
  "schema:identifier": "https://doi.org/10.5281/zenodo.5151515",

  "schema:dateModified": "2025-10-20",

  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "monitoring",
    "wide format"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Wide-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "312 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"}
          ],
          "schema:name": "countRows",
          "schema:value": 144
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity"}
          ],
          "schema:name": "countColumns",
          "schema:value": 6
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 3,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; primary key component.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected; primary key component.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH of the water sample (unitless).",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ],
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Sea-water temperature at sample depth.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity (PSU).",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen concentration in water.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:gom-water-quality-wide-2025/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-station"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-sample-date"
        },
        "cdif:value": 2
      }
    ]
  },
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:description": "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair.",
  "schema:identifier": "https://doi.org/10.5281/zenodo.5151515",
  "schema:dateModified": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "monitoring",
    "wide format"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Wide-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "312 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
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
          "schema:value": 144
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
          "schema:value": 6
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 3,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:decimalPositions": 2,
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; primary key component.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected; primary key component.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH of the water sample (unitless).",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "schema:propertyID": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ],
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Sea-water temperature at sample depth.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity (PSU).",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen concentration in water.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "cdif:hasPrimaryKey": {
    "@type": [
      "cdif:PrimaryKey"
    ],
    "@id": "ex:gom-water-quality-wide-2025/pk",
    "cdif:isComposedOf": [
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-station"
        },
        "cdif:value": 1
      },
      {
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var-sample-date"
        },
        "cdif:value": 2
      }
    ]
  },
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix ex: <https://example.org/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:gom-water-quality-wide-2025 a schema1:Dataset ;
    schema1:creator ( <https://ror.org/03m2x1q45> ) ;
    schema1:dateModified "2025-10-20" ;
    schema1:description "Monthly water-quality observations from 12 monitoring buoys. One row per station-visit; one column per measured parameter (pH, temperature, salinity, dissolved oxygen). Primary key is the (station, sample_date) pair." ;
    schema1:distribution [ a cdi:PhysicalDataSet,
                cdi:TabularTextDataSet,
                schema1:DataDownload ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "countColumns" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
                    schema1:value 6 ],
                [ a schema1:PropertyValue ;
                    schema1:name "countRows" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
                    schema1:value 144 ] ;
            schema1:contentSize "312 KB" ;
            schema1:contentUrl "https://example.org/data/gom-water-quality-wide-2025.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "Wide-form water-quality observations (CSV)" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "2c8e4f1a6d7b9c0e3f5a1b2c4d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e" ] ;
            cdif:characterSet "UTF-8" ;
            cdif:delimiter "," ;
            cdif:hasHeader true ;
            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-ph ;
                    cdif:index 2 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-temperature ;
                    cdif:index 3 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 3 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-salinity ;
                    cdif:index 4 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:TextMapping ;
                    cdif:format "YYYY-MM-DD" ;
                    cdif:formatsInstanceVariable ex:var-sample-date ;
                    cdif:index 1 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "date" ],
                [ a cdif:TextMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable ex:var-station ;
                    cdif:index 0 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "string" ],
                [ a cdif:TextMapping ;
                    cdif:decimalPositions 2 ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-oxygen ;
                    cdif:index 5 ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ] ;
            cdif:headerRowCount 1 ;
            cdif:isDelimited true ;
            cdif:quoteCharacter "\"" ;
            cdif:skipBlankRows true ] ;
    schema1:identifier "https://doi.org/10.5281/zenodo.5151515" ;
    schema1:keywords "Gulf of Maine",
        "monitoring",
        "water quality",
        "wide format" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:measurementTechnique "CTD profiler",
        "Glass electrode pH meter",
        "Optode dissolved-oxygen sensor" ;
    schema1:name "Gulf of Maine water-quality monitoring stations, 2025 (wide form)" ;
    schema1:publisher <https://ror.org/03m2x1q45> ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:geo [ a schema1:GeoShape ;
                    schema1:box "41.0 -71.0 45.0 -65.0" ] ;
            schema1:name "Gulf of Maine" ] ;
    schema1:subjectOf <https://example.org/gom-water-quality-wide-2025/catalog-record> ;
    schema1:temporalCoverage "2025-01-01/2025-12-31" ;
    schema1:variableMeasured ex:var-oxygen,
        ex:var-ph,
        ex:var-salinity,
        ex:var-sample-date,
        ex:var-station,
        ex:var-temperature ;
    cdif:hasPrimaryKey <https://example.org/gom-water-quality-wide-2025/pk> .

<https://example.org/gom-water-quality-wide-2025/catalog-record> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:gom-water-quality-wide-2025 ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:sdDatePublished "2025-10-20" .

<https://example.org/gom-water-quality-wide-2025/pk> a cdif:PrimaryKey ;
    cdif:isComposedOf [ a cdi:ComponentPosition ;
            cdif:indexes ex:var-sample-date ;
            cdif:value 2 ],
        [ a cdi:ComponentPosition ;
            cdif:indexes ex:var-station ;
            cdif:value 1 ] .

ex:var-oxygen a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Dissolved oxygen concentration in water." ;
    schema1:maxValue 1.5e+01 ;
    schema1:measurementTechnique "Optode sensor" ;
    schema1:minValue 0e+00 ;
    schema1:name "dissolved_oxygen" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/MilliGM-PER-L" ;
            schema1:name "milligram per litre" ] ;
    cdif:displayLabel "Dissolved oxygen" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "mg/L" .

ex:var-ph a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "pH of the water sample (unitless)." ;
    schema1:maxValue 1.4e+01 ;
    schema1:measurementTechnique "Glass electrode, two-point calibration" ;
    schema1:minValue 0e+00 ;
    schema1:name "ph" ;
    schema1:propertyID <http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/> ;
    cdif:displayLabel "pH" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/> .

ex:var-salinity a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Practical salinity (PSU)." ;
    schema1:maxValue 4.2e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue 0e+00 ;
    schema1:name "salinity" ;
    cdif:displayLabel "Practical salinity" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/> .

ex:var-temperature a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Sea-water temperature at sample depth." ;
    schema1:maxValue 3e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue -2e+00 ;
    schema1:name "temperature" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea-water temperature" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "Cel" .

<https://ror.org/03m2x1q45> a schema1:Organization ;
    schema1:name "University of Arizona" .

ex:var-sample-date a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Date the water sample was collected; primary key component." ;
    schema1:name "sample_date" ;
    cdif:displayLabel "Sampling date" ;
    cdif:hasIntendedDataType "xsd:date" ;
    cdif:physicalDataType "date" ;
    cdif:role "Dimension" .

ex:var-station a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Monitoring station identifier; primary key component." ;
    schema1:name "station_id" ;
    cdif:displayLabel "Monitoring station" ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:role "UnitIdentifier" .


```


### Wide example stripped to what the composite requires.
The record above reduced to the properties the profile actually demands: ten at
the root instead of twenty-two, each of the six InstanceVariables cut to @id,
@type, schema:name and cdif:physicalDataType, and six physical mappings cut to
cdif:index plus cdif:formatsInstanceVariable. Unlike the hand-written minimal
record below, this one is a reduction of a specific richer record, so the
difference between the two files is exactly what the profile treats as optional.
Note that the floor it reaches is lower than it ought to be: @context,
schema:license and schema:distribution are required keys with no constraint on
their contents, so an empty object or array satisfies them.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:identifier": "https://doi.org/10.5281/zenodo.5151515",
  "schema:dateModified": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet"
      ],
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isDelimited": true,
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "cdif:physicalDataType": "string"
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "cdif:physicalDataType": "date"
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "cdif:physicalDataType": "float64"
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:gom-water-quality-wide-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (wide form)",
  "schema:identifier": "https://doi.org/10.5281/zenodo.5151515",
  "schema:dateModified": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:TabularTextDataSet"
      ],
      "schema:contentUrl": "https://example.org/data/gom-water-quality-wide-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isDelimited": true,
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-ph"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-temperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-salinity"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 5,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-oxygen"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "cdif:physicalDataType": "string"
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "cdif:physicalDataType": "date"
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "cdif:physicalDataType": "float64"
    },
    {
      "@id": "ex:var-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "cdif:physicalDataType": "float64"
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-wide-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-wide-2025"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:gom-water-quality-wide-2025 a schema1:Dataset ;
    schema1:dateModified "2025-10-20" ;
    schema1:distribution [ a cdi:TabularTextDataSet,
                schema1:DataDownload ;
            schema1:contentUrl "https://example.org/data/gom-water-quality-wide-2025.csv" ;
            schema1:encodingFormat "text/csv" ;
            cdif:hasPhysicalMapping [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-oxygen ;
                    cdif:index 5 ],
                [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-ph ;
                    cdif:index 2 ],
                [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-salinity ;
                    cdif:index 4 ],
                [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-sample-date ;
                    cdif:index 1 ],
                [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-station ;
                    cdif:index 0 ],
                [ a cdif:TextMapping ;
                    cdif:formatsInstanceVariable ex:var-temperature ;
                    cdif:index 3 ] ;
            cdif:isDelimited true ] ;
    schema1:identifier "https://doi.org/10.5281/zenodo.5151515" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Gulf of Maine water-quality monitoring stations, 2025 (wide form)" ;
    schema1:subjectOf <https://example.org/gom-water-quality-wide-2025/catalog-record> ;
    schema1:variableMeasured ex:var-oxygen,
        ex:var-ph,
        ex:var-salinity,
        ex:var-sample-date,
        ex:var-station,
        ex:var-temperature .

<https://example.org/gom-water-quality-wide-2025/catalog-record> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:gom-water-quality-wide-2025 ;
    schema1:additionalType dcat:CatalogRecord .

ex:var-oxygen a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "dissolved_oxygen" ;
    cdif:physicalDataType "float64" .

ex:var-ph a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "ph" ;
    cdif:physicalDataType "float64" .

ex:var-salinity a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "salinity" ;
    cdif:physicalDataType "float64" .

ex:var-sample-date a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "sample_date" ;
    cdif:physicalDataType "date" .

ex:var-station a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "station_id" ;
    cdif:physicalDataType "string" .

ex:var-temperature a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "temperature" ;
    cdif:physicalDataType "float64" .


```


### Long (descriptor/value) example.
The same water-quality observations cast in long form: each row is one
observation with a parameter-name column (cdif:role Descriptor) and a value
column (cdif:role ReferenceVariable). The four named parameters remain in
schema:variableMeasured as Measure InstanceVariables; wiring descriptor codes
to them is a Data Structure profile concern, not a data description one.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "ex": "https://example.org/",
    "cdif": "https://w3id.org/cdif/"
  },
  "@id": "ex:gom-water-quality-long-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (long form)",
  "schema:description": "Same monthly water-quality observations from 12 buoys as the wide-form release, recast in long (narrow) form. Each row is one observation: station, date, parameter name (descriptor), value, and reporting unit.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.5151516",
    "schema:url": "https://doi.org/10.5281/zenodo.5151516"
  },
  "schema:version": "2025.10",
  "schema:dateModified": "2025-10-20",
  "schema:datePublished": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "long format",
    "tidy data"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "prov:wasDerivedFrom": [
    {
      "@id": "ex:gom-water-quality-wide-2025"
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:LongStructureDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Long-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-long-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "712 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "8b1a7c3e5d9f0a2b4c6d8e0f1a3b5c7d9e1f2a4b6c8d0e2f4a6b8c0d2e4f6a8b"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            {"@id": "http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity"}
          ],
          "schema:name": "countRows",
          "schema:value": 576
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
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-parameter"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-value"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-unit"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; unit of observation.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-parameter",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "parameter",
      "schema:description": "Descriptor column. Each value names the measured property whose numeric reading is recorded in the value column. Permitted codes are ph, temperature, salinity, dissolved_oxygen.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "Descriptor",
      "cdif:displayLabel": [
        "Parameter"
      ]
    },
    {
      "@id": "ex:var-value",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "value",
      "schema:description": "Reference column. Holds the numeric value of whichever parameter is named in the descriptor column for that row.",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "ReferenceVariable",
      "cdif:displayLabel": [
        "Measured value"
      ]
    },
    {
      "@id": "ex:var-unit",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "unit",
      "schema:description": "Reporting unit symbol for the row's value (e.g., Cel, 1, mg/L).",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "Attribute",
      "cdif:displayLabel": [
        "Unit of measure"
      ],
      "cdif:qualifies": {
        "@id": "ex:var-value"
      }
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH parameter. Rows whose descriptor column equals 'ph' record values for this variable.",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Temperature parameter. Rows whose descriptor column equals 'temperature' record values for this variable.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity parameter. Rows whose descriptor column equals 'salinity' record values for this variable.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-dissolved-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen parameter. Rows whose descriptor column equals 'dissolved_oxygen' record values for this variable.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-long-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-long-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "ex": "https://example.org/",
      "cdif": "https://w3id.org/cdif/"
    }
  ],
  "@id": "ex:gom-water-quality-long-2025",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Gulf of Maine water-quality monitoring stations, 2025 (long form)",
  "schema:description": "Same monthly water-quality observations from 12 buoys as the wide-form release, recast in long (narrow) form. Each row is one observation: station, date, parameter name (descriptor), value, and reporting unit.",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.5281/zenodo.5151516",
    "schema:url": "https://doi.org/10.5281/zenodo.5151516"
  },
  "schema:version": "2025.10",
  "schema:dateModified": "2025-10-20",
  "schema:datePublished": "2025-10-20",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    "water quality",
    "Gulf of Maine",
    "long format",
    "tidy data"
  ],
  "schema:creator": {
    "@list": [
      {
        "@id": "https://ror.org/03m2x1q45",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "University of Arizona"
      }
    ]
  },
  "schema:publisher": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona"
  },
  "prov:wasDerivedFrom": [
    {
      "@id": "ex:gom-water-quality-wide-2025"
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:LongStructureDataSet",
        "cdi:PhysicalDataSet"
      ],
      "schema:name": "Long-form water-quality observations (CSV)",
      "schema:contentUrl": "https://example.org/data/gom-water-quality-long-2025.csv",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:characterSet": "UTF-8",
      "schema:contentSize": "712 KB",
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "SHA256",
        "spdx:checksumValue": "8b1a7c3e5d9f0a2b4c6d8e0f1a3b5c7d9e1f2a4b6c8d0e2f4a6b8c0d2e4f6a8b"
      },
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "cdif:quoteCharacter": "\"",
      "cdif:skipBlankRows": true,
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
          "schema:value": 576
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
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-station"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-sample-date"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-parameter"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-value"
          }
        },
        {
          "@type": [
            "cdif:PhysicalMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var-unit"
          }
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var-station",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "station_id",
      "schema:description": "Monitoring station identifier; unit of observation.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "UnitIdentifier",
      "cdif:displayLabel": [
        "Monitoring station"
      ]
    },
    {
      "@id": "ex:var-sample-date",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "sample_date",
      "schema:description": "Date the water sample was collected.",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:role": "Dimension",
      "cdif:displayLabel": [
        "Sampling date"
      ]
    },
    {
      "@id": "ex:var-parameter",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "parameter",
      "schema:description": "Descriptor column. Each value names the measured property whose numeric reading is recorded in the value column. Permitted codes are ph, temperature, salinity, dissolved_oxygen.",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "Descriptor",
      "cdif:displayLabel": [
        "Parameter"
      ]
    },
    {
      "@id": "ex:var-value",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "value",
      "schema:description": "Reference column. Holds the numeric value of whichever parameter is named in the descriptor column for that row.",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "ReferenceVariable",
      "cdif:displayLabel": [
        "Measured value"
      ]
    },
    {
      "@id": "ex:var-unit",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "unit",
      "schema:description": "Reporting unit symbol for the row's value (e.g., Cel, 1, mg/L).",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:role": "Attribute",
      "cdif:displayLabel": [
        "Unit of measure"
      ],
      "cdif:qualifies": {
        "@id": "ex:var-value"
      }
    },
    {
      "@id": "ex:var-ph",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "ph",
      "schema:description": "pH parameter. Rows whose descriptor column equals 'ph' record values for this variable.",
      "schema:measurementTechnique": "Glass electrode, two-point calibration",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 14.0,
      "cdif:displayLabel": [
        "pH"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/"
        }
      ]
    },
    {
      "@id": "ex:var-temperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "temperature",
      "schema:description": "Temperature parameter. Rows whose descriptor column equals 'temperature' record values for this variable.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": -2.0,
      "schema:maxValue": 30.0,
      "cdif:displayLabel": [
        "Sea-water temperature"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:identifier": "http://qudt.org/vocab/unit/DEG_C"
      },
      "cdif:simpleUnitOfMeasure": "Cel"
    },
    {
      "@id": "ex:var-salinity",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "salinity",
      "schema:description": "Practical salinity parameter. Rows whose descriptor column equals 'salinity' record values for this variable.",
      "schema:measurementTechnique": "CTD profiler",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 42.0,
      "cdif:displayLabel": [
        "Practical salinity"
      ],
      "cdif:simpleUnitOfMeasure": "1",
      "cdif:usesConcept": [
        {
          "@id": "http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/"
        }
      ]
    },
    {
      "@id": "ex:var-dissolved-oxygen",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "dissolved_oxygen",
      "schema:description": "Dissolved oxygen parameter. Rows whose descriptor column equals 'dissolved_oxygen' record values for this variable.",
      "schema:measurementTechnique": "Optode sensor",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:role": "Measure",
      "schema:minValue": 0.0,
      "schema:maxValue": 15.0,
      "cdif:displayLabel": [
        "Dissolved oxygen"
      ],
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "milligram per litre",
        "schema:identifier": "http://qudt.org/vocab/unit/MilliGM-PER-L"
      },
      "cdif:simpleUnitOfMeasure": "mg/L"
    }
  ],
  "schema:measurementTechnique": [
    "CTD profiler",
    "Glass electrode pH meter",
    "Optode dissolved-oxygen sensor"
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:name": "Gulf of Maine",
      "schema:geo": {
        "@type": [
          "schema:GeoShape"
        ],
        "schema:box": "41.0 -71.0 45.0 -65.0"
      }
    }
  ],
  "schema:temporalCoverage": [
    "2025-01-01/2025-12-31"
  ],
  "schema:subjectOf": {
    "@id": "ex:gom-water-quality-long-2025/catalog-record",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:gom-water-quality-long-2025"
    },
    "schema:sdDatePublished": "2025-10-20",
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/discovery/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix ex: <https://example.org/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:gom-water-quality-long-2025 a schema1:Dataset ;
    schema1:creator ( <https://ror.org/03m2x1q45> ) ;
    schema1:dateModified "2025-10-20" ;
    schema1:datePublished "2025-10-20" ;
    schema1:description "Same monthly water-quality observations from 12 buoys as the wide-form release, recast in long (narrow) form. Each row is one observation: station, date, parameter name (descriptor), value, and reporting unit." ;
    schema1:distribution [ a cdi:LongStructureDataSet,
                cdi:PhysicalDataSet,
                schema1:DataDownload ;
            schema1:additionalProperty [ a schema1:PropertyValue ;
                    schema1:name "countColumns" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#variableQuantity> ;
                    schema1:value 5 ],
                [ a schema1:PropertyValue ;
                    schema1:name "countRows" ;
                    schema1:propertyID <http://rdf-vocabulary.ddialliance.org/discovery#caseQuantity> ;
                    schema1:value 576 ] ;
            schema1:contentSize "712 KB" ;
            schema1:contentUrl "https://example.org/data/gom-water-quality-long-2025.csv" ;
            schema1:encodingFormat "text/csv" ;
            schema1:name "Long-form water-quality observations (CSV)" ;
            spdx:checksum [ a spdx:Checksum ;
                    spdx:algorithm "SHA256" ;
                    spdx:checksumValue "8b1a7c3e5d9f0a2b4c6d8e0f1a3b5c7d9e1f2a4b6c8d0e2f4a6b8c0d2e4f6a8b" ] ;
            cdif:characterSet "UTF-8" ;
            cdif:delimiter "," ;
            cdif:hasHeader true ;
            cdif:hasPhysicalMapping [ a cdif:PhysicalMapping ;
                    cdif:format "YYYY-MM-DD" ;
                    cdif:formatsInstanceVariable ex:var-sample-date ;
                    cdif:index 1 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "date" ],
                [ a cdif:PhysicalMapping ;
                    cdif:format "decimal" ;
                    cdif:formatsInstanceVariable ex:var-value ;
                    cdif:index 3 ;
                    cdif:isRequired true ;
                    cdif:nullSequence "NA" ;
                    cdif:physicalDataType "float64" ],
                [ a cdif:PhysicalMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable ex:var-parameter ;
                    cdif:index 2 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "string" ],
                [ a cdif:PhysicalMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable ex:var-station ;
                    cdif:index 0 ;
                    cdif:isRequired true ;
                    cdif:physicalDataType "string" ],
                [ a cdif:PhysicalMapping ;
                    cdif:format "string" ;
                    cdif:formatsInstanceVariable ex:var-unit ;
                    cdif:index 4 ;
                    cdif:physicalDataType "string" ] ;
            cdif:headerRowCount 1 ;
            cdif:isDelimited true ;
            cdif:quoteCharacter "\"" ;
            cdif:skipBlankRows true ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.5281/zenodo.5151516" ;
            schema1:value "10.5281/zenodo.5151516" ] ;
    schema1:keywords "Gulf of Maine",
        "long format",
        "tidy data",
        "water quality" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:measurementTechnique "CTD profiler",
        "Glass electrode pH meter",
        "Optode dissolved-oxygen sensor" ;
    schema1:name "Gulf of Maine water-quality monitoring stations, 2025 (long form)" ;
    schema1:publisher <https://ror.org/03m2x1q45> ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:geo [ a schema1:GeoShape ;
                    schema1:box "41.0 -71.0 45.0 -65.0" ] ;
            schema1:name "Gulf of Maine" ] ;
    schema1:subjectOf <https://example.org/gom-water-quality-long-2025/catalog-record> ;
    schema1:temporalCoverage "2025-01-01/2025-12-31" ;
    schema1:variableMeasured ex:var-dissolved-oxygen,
        ex:var-parameter,
        ex:var-ph,
        ex:var-salinity,
        ex:var-sample-date,
        ex:var-station,
        ex:var-temperature,
        ex:var-unit,
        ex:var-value ;
    schema1:version "2025.10" ;
    prov:wasDerivedFrom ex:gom-water-quality-wide-2025 .

<https://example.org/gom-water-quality-long-2025/catalog-record> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about ex:gom-water-quality-long-2025 ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:sdDatePublished "2025-10-20" .

ex:var-dissolved-oxygen a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Dissolved oxygen parameter. Rows whose descriptor column equals 'dissolved_oxygen' record values for this variable." ;
    schema1:maxValue 1.5e+01 ;
    schema1:measurementTechnique "Optode sensor" ;
    schema1:minValue 0e+00 ;
    schema1:name "dissolved_oxygen" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/MilliGM-PER-L" ;
            schema1:name "milligram per litre" ] ;
    cdif:displayLabel "Dissolved oxygen" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "mg/L" .

ex:var-ph a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "pH parameter. Rows whose descriptor column equals 'ph' record values for this variable." ;
    schema1:maxValue 1.4e+01 ;
    schema1:measurementTechnique "Glass electrode, two-point calibration" ;
    schema1:minValue 0e+00 ;
    schema1:name "ph" ;
    cdif:displayLabel "pH" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PHXXZZXX/> .

ex:var-salinity a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Practical salinity parameter. Rows whose descriptor column equals 'salinity' record values for this variable." ;
    schema1:maxValue 4.2e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue 0e+00 ;
    schema1:name "salinity" ;
    cdif:displayLabel "Practical salinity" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "1" ;
    cdif:usesConcept <http://vocab.nerc.ac.uk/collection/P01/current/PSALST01/> .

ex:var-temperature a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Temperature parameter. Rows whose descriptor column equals 'temperature' record values for this variable." ;
    schema1:maxValue 3e+01 ;
    schema1:measurementTechnique "CTD profiler" ;
    schema1:minValue -2e+00 ;
    schema1:name "temperature" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:identifier "http://qudt.org/vocab/unit/DEG_C" ;
            schema1:name "degree Celsius" ] ;
    cdif:displayLabel "Sea-water temperature" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "Cel" .

ex:var-parameter a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Descriptor column. Each value names the measured property whose numeric reading is recorded in the value column. Permitted codes are ph, temperature, salinity, dissolved_oxygen." ;
    schema1:name "parameter" ;
    cdif:displayLabel "Parameter" ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:role "Descriptor" .

ex:var-sample-date a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Date the water sample was collected." ;
    schema1:name "sample_date" ;
    cdif:displayLabel "Sampling date" ;
    cdif:hasIntendedDataType "xsd:date" ;
    cdif:physicalDataType "date" ;
    cdif:role "Dimension" .

ex:var-station a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Monitoring station identifier; unit of observation." ;
    schema1:name "station_id" ;
    cdif:displayLabel "Monitoring station" ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:role "UnitIdentifier" .

ex:var-unit a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Reporting unit symbol for the row's value (e.g., Cel, 1, mg/L)." ;
    schema1:name "unit" ;
    cdif:displayLabel "Unit of measure" ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:qualifies ex:var-value ;
    cdif:role "Attribute" .

<https://ror.org/03m2x1q45> a schema1:Organization ;
    schema1:name "University of Arizona" .

ex:var-value a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Reference column. Holds the numeric value of whichever parameter is named in the descriptor column for that row." ;
    schema1:name "value" ;
    cdif:displayLabel "Measured value" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "ReferenceVariable" .


```


### Minimal conforming record.
The least a record can carry and still conform: name, identifier,
dateModified, license, url, one InstanceVariable, and a catalog record
declaring core, discovery and data_description. Useful as the floor when
checking whether a constraint is really required.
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
  "@id": "ex:dataset/snowDepth-2024",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Snow depth in Northern Arizona, water year 2024",
  "schema:identifier": "https://doi.org/10.1234/snowdepth-az-2024",
  "schema:dateModified": "2024-10-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:url": "https://example.org/datasets/snowdepth-az-2024",
  "schema:variableMeasured": [
    {
      "@id": "ex:var/snowDepth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "snow_depth",
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Depth"
        }
      ],
      "schema:unitText": "cm"
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/snowDepth-2024/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/snowDepth-2024"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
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
  "@id": "ex:dataset/snowDepth-2024",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Snow depth in Northern Arizona, water year 2024",
  "schema:identifier": "https://doi.org/10.1234/snowdepth-az-2024",
  "schema:dateModified": "2024-10-15",
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:url": "https://example.org/datasets/snowdepth-az-2024",
  "schema:variableMeasured": [
    {
      "@id": "ex:var/snowDepth",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "snow_depth",
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Depth"
        }
      ],
      "schema:unitText": "cm"
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/snowDepth-2024/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/snowDepth-2024"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/dataset/snowDepth-2024> a schema1:Dataset ;
    schema1:dateModified "2024-10-15" ;
    schema1:identifier "https://doi.org/10.1234/snowdepth-az-2024" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Snow depth in Northern Arizona, water year 2024" ;
    schema1:subjectOf <https://example.org/dataset/snowDepth-2024/metadata> ;
    schema1:url "https://example.org/datasets/snowdepth-az-2024" ;
    schema1:variableMeasured <https://example.org/var/snowDepth> .

<https://example.org/dataset/snowDepth-2024/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about <https://example.org/dataset/snowDepth-2024> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/var/snowDepth> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:name "snow_depth" ;
    schema1:propertyID <https://qudt.org/vocab/quantitykind/Depth> ;
    schema1:unitText "cm" .


```


### Complete record, every optional slice populated.
Daily air temperature for Flagstaff, Arizona. Exercises the optional half of
the profile that the other examples leave out: agents (creator, contributor,
publisher, provider, funding), spatial and temporal coverage, quality
measurements, provenance (prov:wasGeneratedBy, prov:wasDerivedFrom),
cdif:hasPrimaryKey and cdif:statistics, and two distributions -- a delimited
cdi:TabularTextDataSet with checksum and a cdi:StructuredDataSet -- each with
its own cdif:hasPhysicalMapping.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "geosparql": "http://www.opengis.net/ont/geosparql#",
    "spdx": "http://spdx.org/rdf/terms#",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "dqv": "http://www.w3.org/ns/dqv#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "time": "http://www.w3.org/2006/time#",
    "dcat": "http://www.w3.org/ns/dcat#",
    "prov": "http://www.w3.org/ns/prov#",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@id": "ex:dataset/airTemperatureFlagstaff-2024",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Daily air temperature observations, Flagstaff Arizona, 2024",
  "schema:description": "Daily mean, min, and max air temperature measured at the Flagstaff Pulliam Airport weather station for the 2024 calendar year. Quality-controlled hourly observations are aggregated to daily summaries. This 'Complete' example is intended to exercise every Data Description profile property at least once.",
  "schema:additionalType": [
    {
      "@id": "https://www.wikidata.org/wiki/Q47652734"
    }
  ],
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.1234/airtemp-flg-2024",
    "schema:url": "https://doi.org/10.1234/airtemp-flg-2024"
  },
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:noaa-ghcnd:station-id"
      },
      "schema:value": "USW00003103",
      "schema:url": "https://www.ncei.noaa.gov/access/services/data/v1?stations=USW00003103"
    }
  ],
  "schema:version": "1.2",
  "schema:url": "https://example.org/datasets/airtemp-flg-2024",
  "schema:inLanguage": "en",
  "schema:dateModified": "2024-12-31",
  "schema:datePublished": "2025-01-15",
  "schema:conditionsOfAccess": [
    "Open access; no registration required."
  ],
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Air temperature",
      "schema:termCode": "AirTemp",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/P02/current/"
        },
        "schema:value": "AirTemp",
        "schema:url": "https://vocab.nerc.ac.uk/collection/P02/current/CTMP/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P02/current/"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Climate observation",
      "schema:termCode": "CLIMOBS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "CLIMOBS",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/CLIMOBS/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    },
    "weather",
    "Flagstaff"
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
        "schema:name": "Station metadata sheet (USW00003103)",
        "schema:url": "https://www.ncei.noaa.gov/access/homr/file/USW00003103.station.html",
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
      "schema:description": "Institutional FAIR data policy referenced by this catalog."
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
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "data-curation"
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
    "schema:name": "Northern Arizona University, Earth Science Data Archive",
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
      "schema:name": "Northern Arizona University, Earth Science Data Archive",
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
      "@id": "ex:grant/nsf-EAR-1234567",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://www.nsf.gov/awardsearch"
        },
        "schema:value": "EAR-1234567",
        "schema:url": "https://www.nsf.gov/awardsearch/showAward?AWD_ID=1234567"
      },
      "schema:name": "NSF Award EAR-1234567",
      "schema:funder": {
        "@id": "https://ror.org/021nxhr62",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "National Science Foundation",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://ror.org"
          },
          "schema:value": "021nxhr62",
          "schema:url": "https://ror.org/021nxhr62"
        }
      }
    }
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Resistance temperature detector",
      "schema:termCode": "RTD",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://www.wikidata.org/wiki/"
        },
        "schema:value": "RTD",
        "schema:url": "https://www.wikidata.org/wiki/Q1377889"
      },
      "schema:inDefinedTermSet": "https://www.wikidata.org/wiki/"
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:geo": {
        "@type": [
          "schema:GeoCoordinates"
        ],
        "schema:latitude": 35.1383,
        "schema:longitude": -111.6707
      },
      "schema:name": "Flagstaff Pulliam Airport, Arizona, USA"
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2024-12-31"
  ],
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "@id": "ex:qm/completeness-2024",
      "dqv:isMeasurementOf": {
        "@id": "ex:metric/temporalCompleteness"
      },
      "dqv:value": "0.998",
      "schema:description": "Fraction of expected daily observations present in 2024."
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet",
        "cdi:TabularTextDataSet"
      ],
      "@id": "ex:dist/airtemp-flg-2024.csv",
      "schema:name": "airtemp-flg-2024.csv",
      "schema:description": "Daily air temperature observations as delimited CSV text.",
      "schema:contentUrl": "https://example.org/downloads/airtemp-flg-2024.csv",
      "schema:contentSize": "421888",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "spdx:checksumAlgorithm_sha256",
        "spdx:checksumValue": "9a4ee2f7ba1b3c1d5a6f7b0e2f3a4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d"
      },
      "dcterms:conformsTo": [
        {
          "@id": "https://example.org/schemas/airtemp.csvw.json"
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:length": 10,
          "cdif:isRequired": true,
          "cdif:displayLabel": [
            "Observation date"
          ],
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observationDate"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:numberPattern": "#,##0.0",
          "cdif:defaultDecimalSeparator": ".",
          "cdif:defaultDigitGroupSeparator": ",",
          "cdif:length": 7,
          "cdif:minimumLength": 1,
          "cdif:maximumLength": 7,
          "cdif:scale": 1,
          "cdif:decimalPositions": 1,
          "cdif:defaultValue": "",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:displayLabel": [
            "Daily mean temperature (degC)"
          ],
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMeanTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMinTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMaxTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:nullSequence": "",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/qcFlag"
          }
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet",
        "cdi:StructuredDataSet"
      ],
      "@id": "ex:dist/airtemp-flg-2024.nc",
      "schema:name": "airtemp-flg-2024.nc",
      "schema:description": "Same observations packaged as a NetCDF-4 (HDF5) structured dataset; variables addressed by group/array path.",
      "schema:contentUrl": "https://example.org/downloads/airtemp-flg-2024.nc",
      "schema:contentSize": "528412",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/time",
          "cdif:physicalDataType": "int64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observationDate"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tavg",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMeanTemperature"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tmin",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMinTemperature"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tmax",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMaxTemperature"
          }
        }
      ]
    }
  ],
  "prov:wasGeneratedBy": [
    {
      "@type": [
        "prov:Activity"
      ],
      "@id": "ex:act/aggregation-2024",
      "prov:used": [
        {
          "@id": "ex:tool/noaa-aggregator"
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
      "schema:name": "NOAA Integrated Surface Database, hourly observations 2024",
      "schema:url": "https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database",
      "schema:description": "Source archive for the hourly inputs to this dataset."
    }
  ],
  "cdif:hasPrimaryKey": {
    "@id": "ex:key/airtemp-flg-2024",
    "@type": [
      "cdif:PrimaryKey"
    ],
    "cdif:isComposedOf": [
      {
        "@id": "ex:keycomp/observationDate",
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/observationDate"
        },
        "cdif:value": 1
      }
    ]
  },
  "cdif:statistics": [
    {
      "@id": "ex:stats/dataset-rowcount",
      "@type": [
        "cdi:Statistics"
      ],
      "cdif:typeOfStatistic": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Row count",
        "schema:termCode": "count",
        "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
      },
      "cdif:statistic": [
        {
          "cdif:computationBase": "Total",
          "cdif:content": 366,
          "cdif:isWeighted": false,
          "cdif:typeOfNumericValue": "decimal"
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/observationDate",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "obs_date",
      "schema:description": "ISO 8601 calendar date for the daily observation.",
      "schema:alternateName": [
        "date",
        "observation_date"
      ],
      "schema:propertyID": [
        {
          "@id": "http://purl.obolibrary.org/obo/NCIT_C25164"
        }
      ],
      "cdif:role": "UnitIdentifier",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:function": [
        "temporalDesignation"
      ],
      "cdif:usesConcept": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Date",
          "schema:inDefinedTermSet": "http://purl.obolibrary.org/obo/",
          "schema:termCode": "NCIT_C25164"
        }
      ]
    },
    {
      "@id": "ex:var/dailyMeanTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tavg",
      "schema:description": "Daily mean air temperature, degrees Celsius.",
      "schema:alternateName": [
        "mean_temp",
        "tavg"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:measurementTechnique": "Aggregation of QC'd hourly RTD observations to a daily mean.",
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -22.4,
      "schema:maxValue": 31.7,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:simpleUnitOfMeasure": "degree Celsius",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:termCode": "CEL",
        "schema:inDefinedTermSet": "https://qudt.org/vocab/unit/"
      },
      "cdif:platformType": "R statistical environment, v4.3",
      "cdif:source": "Aggregated from NOAA ISD hourly air temperature.",
      "cdif:usesConcept": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Air temperature",
          "schema:inDefinedTermSet": "https://qudt.org/vocab/quantitykind/",
          "schema:termCode": "Temperature"
        }
      ],
      "cdif:isDescribedByStatisticsCollection": {
        "@id": "ex:statcoll/tavg",
        "@type": [
          "cdi:StatisticsCollection"
        ],
        "cdif:hasWeight": {
          "@id": "ex:var/dailyMeanTemperature"
        },
        "cdif:hasStatistics": [
          {
            "@id": "ex:stats/tavg-count",
            "@type": [
              "cdi:Statistics"
            ],
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Valid observations",
              "schema:termCode": "count",
              "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 366,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@id": "ex:catstat/tavg-byMonth-jan",
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "January",
              "schema:description": "Observations in calendar month January."
            },
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Mean",
              "schema:termCode": "mean"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": -3.2,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@id": "ex:stats/tavg-meanstddev",
            "@type": [
              "cdi:Statistics"
            ],
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Standard deviation",
              "schema:termCode": "stdDev"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 9.84,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
      },
      "cdif:takesSubstantiveValuesFrom": {
        "@id": "ex:vd/temperature-substantive",
        "@type": [
          "cdif:SubstantiveValueDomain"
        ],
        "cdif:displayLabel": [
          "Air temperature in degrees Celsius"
        ],
        "cdif:recommendedDataType": [
          "xsd:decimal"
        ],
        "cdif:isDescribedBy": {
          "@id": "ex:vacd/temperature",
          "@type": [
            "cdi:ValueAndConceptDescription"
          ],
          "cdif:classificationLevel": "Interval",
          "cdif:description": "Real-valued air temperature in degrees Celsius within plausible surface bounds.",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://example.org/vacd"
            },
            "schema:value": "temperature-degC",
            "schema:url": "https://example.org/vacd/temperature-degC"
          },
          "cdif:formatPattern": "#,##0.0",
          "cdif:logicalExpression": "all reals x such that -90 <= x <= 60",
          "cdif:regularExpression": "^-?\\d{1,2}(\\.\\d)?$",
          "cdif:minimumValueInclusive": "-90.0",
          "cdif:maximumValueInclusive": "60.0"
        }
      },
      "cdif:takesSentinelValuesFrom": [
        {
          "@id": "ex:vd/temperature-sentinel",
          "@type": [
            "cdif:SentinelValueDomain"
          ],
          "cdif:displayLabel": [
            "Missing-value codes for temperature"
          ],
          "cdif:recommendedDataType": [
            "xsd:string"
          ],
          "cdif:takesValuesFrom": {
            "@id": "ex:enum/missingCodes",
            "@type": [
              "cdif:EnumerationDomain"
            ],
            "schema:name": "Temperature missing-value codes",
            "cdif:purpose": "Distinguish absent observations from valid measurements.",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": {
                "@id": "https://example.org/codelists"
              },
              "schema:value": "missingCodes",
              "schema:url": "https://example.org/codelists/missingCodes"
            },
            "cdif:references": {
              "@id": "https://example.org/codelists/missingCodes/scheme"
            }
          },
          "cdif:isDescribedBy": {
            "@id": "ex:vacd/temperature-sentinel",
            "@type": [
              "cdi:ValueAndConceptDescription"
            ],
            "cdif:classificationLevel": "Nominal",
            "cdif:description": "Sentinel codes used in the source file for missing or suspect values."
          }
        }
      ]
    },
    {
      "@id": "ex:var/dailyMinTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tmin",
      "schema:description": "Daily minimum air temperature, degrees Celsius.",
      "schema:alternateName": [
        "min_temp",
        "tmin"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -28.1,
      "schema:maxValue": 24.6,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal"
    },
    {
      "@id": "ex:var/dailyMaxTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tmax",
      "schema:description": "Daily maximum air temperature, degrees Celsius.",
      "schema:alternateName": [
        "max_temp",
        "tmax"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -15.3,
      "schema:maxValue": 38.9,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal"
    },
    {
      "@id": "ex:var/qcFlag",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "qc_flag",
      "schema:description": "Quality-control flag qualifying the daily mean temperature value.",
      "schema:propertyID": [
        {
          "@id": "https://example.org/props/qcFlag"
        }
      ],
      "cdif:role": "Attribute",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:qualifies": {
        "@id": "ex:var/dailyMeanTemperature"
      },
      "cdif:platformType": "R statistical environment, v4.3",
      "cdif:takesSubstantiveValuesFrom": {
        "@id": "ex:vd/qcFlag-substantive",
        "@type": [
          "cdif:SubstantiveValueDomain"
        ],
        "cdif:displayLabel": [
          "QC flag codes"
        ],
        "cdif:recommendedDataType": [
          "xsd:string"
        ],
        "cdif:takesValuesFrom": {
          "@id": "ex:enum/qcFlags",
          "@type": [
            "cdif:EnumerationDomain"
          ],
          "schema:name": "QC flag code list",
          "cdif:purpose": "Quality-control flags applied to daily aggregates.",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://example.org/codelists"
            },
            "schema:value": "qcFlags",
            "schema:url": "https://example.org/codelists/qcFlags"
          },
          "cdif:references": {
            "@id": "https://example.org/codelists/qcFlags/scheme"
          }
        }
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/airTemperatureFlagstaff-2024/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:name": "Catalog record for airtemp-flg-2024",
    "schema:dateModified": "2025-01-15",
    "schema:about": {
      "@id": "ex:dataset/airTemperatureFlagstaff-2024"
    },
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
          }
        }
      ]
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "geosparql": "http://www.opengis.net/ont/geosparql#",
      "spdx": "http://spdx.org/rdf/terms#",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "dqv": "http://www.w3.org/ns/dqv#",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "time": "http://www.w3.org/2006/time#",
      "dcat": "http://www.w3.org/ns/dcat#",
      "prov": "http://www.w3.org/ns/prov#",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    }
  ],
  "@id": "ex:dataset/airTemperatureFlagstaff-2024",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Daily air temperature observations, Flagstaff Arizona, 2024",
  "schema:description": "Daily mean, min, and max air temperature measured at the Flagstaff Pulliam Airport weather station for the 2024 calendar year. Quality-controlled hourly observations are aggregated to daily summaries. This 'Complete' example is intended to exercise every Data Description profile property at least once.",
  "schema:additionalType": [
    {
      "@id": "https://www.wikidata.org/wiki/Q47652734"
    }
  ],
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://doi.org"
    },
    "schema:value": "10.1234/airtemp-flg-2024",
    "schema:url": "https://doi.org/10.1234/airtemp-flg-2024"
  },
  "schema:sameAs": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "urn:noaa-ghcnd:station-id"
      },
      "schema:value": "USW00003103",
      "schema:url": "https://www.ncei.noaa.gov/access/services/data/v1?stations=USW00003103"
    }
  ],
  "schema:version": "1.2",
  "schema:url": "https://example.org/datasets/airtemp-flg-2024",
  "schema:inLanguage": "en",
  "schema:dateModified": "2024-12-31",
  "schema:datePublished": "2025-01-15",
  "schema:conditionsOfAccess": [
    "Open access; no registration required."
  ],
  "schema:license": [
    "https://creativecommons.org/licenses/by/4.0/"
  ],
  "schema:keywords": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Air temperature",
      "schema:termCode": "AirTemp",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/P02/current/"
        },
        "schema:value": "AirTemp",
        "schema:url": "https://vocab.nerc.ac.uk/collection/P02/current/CTMP/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/P02/current/"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Climate observation",
      "schema:termCode": "CLIMOBS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "CLIMOBS",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/CLIMOBS/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    },
    "weather",
    "Flagstaff"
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
        "schema:name": "Station metadata sheet (USW00003103)",
        "schema:url": "https://www.ncei.noaa.gov/access/homr/file/USW00003103.station.html",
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
      "schema:description": "Institutional FAIR data policy referenced by this catalog."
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
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "data-curation"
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
    "schema:name": "Northern Arizona University, Earth Science Data Archive",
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
      "schema:name": "Northern Arizona University, Earth Science Data Archive",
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
      "@id": "ex:grant/nsf-EAR-1234567",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://www.nsf.gov/awardsearch"
        },
        "schema:value": "EAR-1234567",
        "schema:url": "https://www.nsf.gov/awardsearch/showAward?AWD_ID=1234567"
      },
      "schema:name": "NSF Award EAR-1234567",
      "schema:funder": {
        "@id": "https://ror.org/021nxhr62",
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "National Science Foundation",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://ror.org"
          },
          "schema:value": "021nxhr62",
          "schema:url": "https://ror.org/021nxhr62"
        }
      }
    }
  ],
  "schema:measurementTechnique": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Resistance temperature detector",
      "schema:termCode": "RTD",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://www.wikidata.org/wiki/"
        },
        "schema:value": "RTD",
        "schema:url": "https://www.wikidata.org/wiki/Q1377889"
      },
      "schema:inDefinedTermSet": "https://www.wikidata.org/wiki/"
    }
  ],
  "schema:spatialCoverage": [
    {
      "@type": [
        "schema:Place"
      ],
      "schema:geo": {
        "@type": [
          "schema:GeoCoordinates"
        ],
        "schema:latitude": 35.1383,
        "schema:longitude": -111.6707
      },
      "schema:name": "Flagstaff Pulliam Airport, Arizona, USA"
    }
  ],
  "schema:temporalCoverage": [
    "2024-01-01/2024-12-31"
  ],
  "dqv:hasQualityMeasurement": [
    {
      "@type": [
        "dqv:QualityMeasurement"
      ],
      "@id": "ex:qm/completeness-2024",
      "dqv:isMeasurementOf": {
        "@id": "ex:metric/temporalCompleteness"
      },
      "dqv:value": "0.998",
      "schema:description": "Fraction of expected daily observations present in 2024."
    }
  ],
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet",
        "cdi:TabularTextDataSet"
      ],
      "@id": "ex:dist/airtemp-flg-2024.csv",
      "schema:name": "airtemp-flg-2024.csv",
      "schema:description": "Daily air temperature observations as delimited CSV text.",
      "schema:contentUrl": "https://example.org/downloads/airtemp-flg-2024.csv",
      "schema:contentSize": "421888",
      "schema:encodingFormat": [
        "text/csv"
      ],
      "cdif:isDelimited": true,
      "cdif:delimiter": ",",
      "cdif:hasHeader": true,
      "cdif:headerRowCount": 1,
      "spdx:checksum": {
        "@type": [
          "spdx:Checksum"
        ],
        "spdx:algorithm": "spdx:checksumAlgorithm_sha256",
        "spdx:checksumValue": "9a4ee2f7ba1b3c1d5a6f7b0e2f3a4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d"
      },
      "dcterms:conformsTo": [
        {
          "@id": "https://example.org/schemas/airtemp.csvw.json"
        }
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 0,
          "cdif:format": "YYYY-MM-DD",
          "cdif:physicalDataType": "date",
          "cdif:length": 10,
          "cdif:isRequired": true,
          "cdif:displayLabel": [
            "Observation date"
          ],
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observationDate"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 1,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:numberPattern": "#,##0.0",
          "cdif:defaultDecimalSeparator": ".",
          "cdif:defaultDigitGroupSeparator": ",",
          "cdif:length": 7,
          "cdif:minimumLength": 1,
          "cdif:maximumLength": 7,
          "cdif:scale": 1,
          "cdif:decimalPositions": 1,
          "cdif:defaultValue": "",
          "cdif:nullSequence": "NA",
          "cdif:isRequired": true,
          "cdif:displayLabel": [
            "Daily mean temperature (degC)"
          ],
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMeanTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 2,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMinTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 3,
          "cdif:format": "decimal",
          "cdif:physicalDataType": "float64",
          "cdif:nullSequence": "NA",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMaxTemperature"
          }
        },
        {
          "@type": [
            "cdif:TextMapping"
          ],
          "cdif:index": 4,
          "cdif:format": "string",
          "cdif:physicalDataType": "string",
          "cdif:nullSequence": "",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/qcFlag"
          }
        }
      ]
    },
    {
      "@type": [
        "schema:DataDownload",
        "cdi:PhysicalDataSet",
        "cdi:StructuredDataSet"
      ],
      "@id": "ex:dist/airtemp-flg-2024.nc",
      "schema:name": "airtemp-flg-2024.nc",
      "schema:description": "Same observations packaged as a NetCDF-4 (HDF5) structured dataset; variables addressed by group/array path.",
      "schema:contentUrl": "https://example.org/downloads/airtemp-flg-2024.nc",
      "schema:contentSize": "528412",
      "schema:encodingFormat": [
        "application/x-netcdf"
      ],
      "cdif:hasPhysicalMapping": [
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/time",
          "cdif:physicalDataType": "int64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/observationDate"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tavg",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMeanTemperature"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tmin",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMinTemperature"
          }
        },
        {
          "@type": [
            "cdif:LocatorMapping"
          ],
          "cdif:locator": "/measurements/tmax",
          "cdif:physicalDataType": "float64",
          "cdif:formatsInstanceVariable": {
            "@id": "ex:var/dailyMaxTemperature"
          }
        }
      ]
    }
  ],
  "prov:wasGeneratedBy": [
    {
      "@type": [
        "prov:Activity"
      ],
      "@id": "ex:act/aggregation-2024",
      "prov:used": [
        {
          "@id": "ex:tool/noaa-aggregator"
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
      "schema:name": "NOAA Integrated Surface Database, hourly observations 2024",
      "schema:url": "https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database",
      "schema:description": "Source archive for the hourly inputs to this dataset."
    }
  ],
  "cdif:hasPrimaryKey": {
    "@id": "ex:key/airtemp-flg-2024",
    "@type": [
      "cdif:PrimaryKey"
    ],
    "cdif:isComposedOf": [
      {
        "@id": "ex:keycomp/observationDate",
        "@type": [
          "cdi:ComponentPosition"
        ],
        "cdif:indexes": {
          "@id": "ex:var/observationDate"
        },
        "cdif:value": 1
      }
    ]
  },
  "cdif:statistics": [
    {
      "@id": "ex:stats/dataset-rowcount",
      "@type": [
        "cdi:Statistics"
      ],
      "cdif:typeOfStatistic": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "Row count",
        "schema:termCode": "count",
        "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
      },
      "cdif:statistic": [
        {
          "cdif:computationBase": "Total",
          "cdif:content": 366,
          "cdif:isWeighted": false,
          "cdif:typeOfNumericValue": "decimal"
        }
      ]
    }
  ],
  "schema:variableMeasured": [
    {
      "@id": "ex:var/observationDate",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "obs_date",
      "schema:description": "ISO 8601 calendar date for the daily observation.",
      "schema:alternateName": [
        "date",
        "observation_date"
      ],
      "schema:propertyID": [
        {
          "@id": "http://purl.obolibrary.org/obo/NCIT_C25164"
        }
      ],
      "cdif:role": "UnitIdentifier",
      "cdif:physicalDataType": "date",
      "cdif:hasIntendedDataType": "xsd:date",
      "cdif:function": [
        "temporalDesignation"
      ],
      "cdif:usesConcept": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Date",
          "schema:inDefinedTermSet": "http://purl.obolibrary.org/obo/",
          "schema:termCode": "NCIT_C25164"
        }
      ]
    },
    {
      "@id": "ex:var/dailyMeanTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tavg",
      "schema:description": "Daily mean air temperature, degrees Celsius.",
      "schema:alternateName": [
        "mean_temp",
        "tavg"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:measurementTechnique": "Aggregation of QC'd hourly RTD observations to a daily mean.",
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -22.4,
      "schema:maxValue": 31.7,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:simpleUnitOfMeasure": "degree Celsius",
      "cdif:hasIntendedDataType": "xsd:decimal",
      "cdif:describedUnitOfMeasure": {
        "@type": [
          "schema:DefinedTerm"
        ],
        "schema:name": "degree Celsius",
        "schema:termCode": "CEL",
        "schema:inDefinedTermSet": "https://qudt.org/vocab/unit/"
      },
      "cdif:platformType": "R statistical environment, v4.3",
      "cdif:source": "Aggregated from NOAA ISD hourly air temperature.",
      "cdif:usesConcept": [
        {
          "@type": [
            "schema:DefinedTerm"
          ],
          "schema:name": "Air temperature",
          "schema:inDefinedTermSet": "https://qudt.org/vocab/quantitykind/",
          "schema:termCode": "Temperature"
        }
      ],
      "cdif:isDescribedByStatisticsCollection": {
        "@id": "ex:statcoll/tavg",
        "@type": [
          "cdi:StatisticsCollection"
        ],
        "cdif:hasWeight": {
          "@id": "ex:var/dailyMeanTemperature"
        },
        "cdif:hasStatistics": [
          {
            "@id": "ex:stats/tavg-count",
            "@type": [
              "cdi:Statistics"
            ],
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Valid observations",
              "schema:termCode": "count",
              "schema:inDefinedTermSet": "https://ddialliance.org/vocab/statistic-types"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 366,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@id": "ex:catstat/tavg-byMonth-jan",
            "@type": [
              "cdi:CategoryStatistics"
            ],
            "cdif:for": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "January",
              "schema:description": "Observations in calendar month January."
            },
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Mean",
              "schema:termCode": "mean"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": -3.2,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          },
          {
            "@id": "ex:stats/tavg-meanstddev",
            "@type": [
              "cdi:Statistics"
            ],
            "cdif:typeOfStatistic": {
              "@type": [
                "schema:DefinedTerm"
              ],
              "schema:name": "Standard deviation",
              "schema:termCode": "stdDev"
            },
            "cdif:statistic": [
              {
                "cdif:computationBase": "ValidOnly",
                "cdif:content": 9.84,
                "cdif:isWeighted": false,
                "cdif:typeOfNumericValue": "decimal"
              }
            ]
          }
        ]
      },
      "cdif:takesSubstantiveValuesFrom": {
        "@id": "ex:vd/temperature-substantive",
        "@type": [
          "cdif:SubstantiveValueDomain"
        ],
        "cdif:displayLabel": [
          "Air temperature in degrees Celsius"
        ],
        "cdif:recommendedDataType": [
          "xsd:decimal"
        ],
        "cdif:isDescribedBy": {
          "@id": "ex:vacd/temperature",
          "@type": [
            "cdi:ValueAndConceptDescription"
          ],
          "cdif:classificationLevel": "Interval",
          "cdif:description": "Real-valued air temperature in degrees Celsius within plausible surface bounds.",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://example.org/vacd"
            },
            "schema:value": "temperature-degC",
            "schema:url": "https://example.org/vacd/temperature-degC"
          },
          "cdif:formatPattern": "#,##0.0",
          "cdif:logicalExpression": "all reals x such that -90 <= x <= 60",
          "cdif:regularExpression": "^-?\\d{1,2}(\\.\\d)?$",
          "cdif:minimumValueInclusive": "-90.0",
          "cdif:maximumValueInclusive": "60.0"
        }
      },
      "cdif:takesSentinelValuesFrom": [
        {
          "@id": "ex:vd/temperature-sentinel",
          "@type": [
            "cdif:SentinelValueDomain"
          ],
          "cdif:displayLabel": [
            "Missing-value codes for temperature"
          ],
          "cdif:recommendedDataType": [
            "xsd:string"
          ],
          "cdif:takesValuesFrom": {
            "@id": "ex:enum/missingCodes",
            "@type": [
              "cdif:EnumerationDomain"
            ],
            "schema:name": "Temperature missing-value codes",
            "cdif:purpose": "Distinguish absent observations from valid measurements.",
            "schema:identifier": {
              "@type": [
                "schema:PropertyValue"
              ],
              "schema:propertyID": {
                "@id": "https://example.org/codelists"
              },
              "schema:value": "missingCodes",
              "schema:url": "https://example.org/codelists/missingCodes"
            },
            "cdif:references": {
              "@id": "https://example.org/codelists/missingCodes/scheme"
            }
          },
          "cdif:isDescribedBy": {
            "@id": "ex:vacd/temperature-sentinel",
            "@type": [
              "cdi:ValueAndConceptDescription"
            ],
            "cdif:classificationLevel": "Nominal",
            "cdif:description": "Sentinel codes used in the source file for missing or suspect values."
          }
        }
      ]
    },
    {
      "@id": "ex:var/dailyMinTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tmin",
      "schema:description": "Daily minimum air temperature, degrees Celsius.",
      "schema:alternateName": [
        "min_temp",
        "tmin"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -28.1,
      "schema:maxValue": 24.6,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal"
    },
    {
      "@id": "ex:var/dailyMaxTemperature",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "tmax",
      "schema:description": "Daily maximum air temperature, degrees Celsius.",
      "schema:alternateName": [
        "max_temp",
        "tmax"
      ],
      "schema:propertyID": [
        {
          "@id": "https://qudt.org/vocab/quantitykind/Temperature"
        }
      ],
      "schema:unitText": "degC",
      "schema:unitCode": "CEL",
      "schema:minValue": -15.3,
      "schema:maxValue": 38.9,
      "cdif:role": "Measure",
      "cdif:physicalDataType": "float64",
      "cdif:hasIntendedDataType": "xsd:decimal"
    },
    {
      "@id": "ex:var/qcFlag",
      "@type": [
        "schema:PropertyValue",
        "cdi:InstanceVariable"
      ],
      "schema:name": "qc_flag",
      "schema:description": "Quality-control flag qualifying the daily mean temperature value.",
      "schema:propertyID": [
        {
          "@id": "https://example.org/props/qcFlag"
        }
      ],
      "cdif:role": "Attribute",
      "cdif:physicalDataType": "string",
      "cdif:hasIntendedDataType": "xsd:string",
      "cdif:qualifies": {
        "@id": "ex:var/dailyMeanTemperature"
      },
      "cdif:platformType": "R statistical environment, v4.3",
      "cdif:takesSubstantiveValuesFrom": {
        "@id": "ex:vd/qcFlag-substantive",
        "@type": [
          "cdif:SubstantiveValueDomain"
        ],
        "cdif:displayLabel": [
          "QC flag codes"
        ],
        "cdif:recommendedDataType": [
          "xsd:string"
        ],
        "cdif:takesValuesFrom": {
          "@id": "ex:enum/qcFlags",
          "@type": [
            "cdif:EnumerationDomain"
          ],
          "schema:name": "QC flag code list",
          "cdif:purpose": "Quality-control flags applied to daily aggregates.",
          "schema:identifier": {
            "@type": [
              "schema:PropertyValue"
            ],
            "schema:propertyID": {
              "@id": "https://example.org/codelists"
            },
            "schema:value": "qcFlags",
            "schema:url": "https://example.org/codelists/qcFlags"
          },
          "cdif:references": {
            "@id": "https://example.org/codelists/qcFlags/scheme"
          }
        }
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:dataset/airTemperatureFlagstaff-2024/metadata",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:name": "Catalog record for airtemp-flg-2024",
    "schema:dateModified": "2025-01-15",
    "schema:about": {
      "@id": "ex:dataset/airTemperatureFlagstaff-2024"
    },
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
          }
        }
      ]
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/core/2.0"
      },
      {
        "@id": "https://w3id.org/cdif/data_description/2.0"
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
@prefix dqv: <http://www.w3.org/ns/dqv#> .
@prefix ex: <https://example.org/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://example.org/act/aggregation-2024> a prov:Activity ;
    prov:used <https://example.org/tool/noaa-aggregator> .

<https://example.org/catstat/tavg-byMonth-jan> a cdi:CategoryStatistics ;
    cdif:for [ a schema1:DefinedTerm ;
            schema1:description "Observations in calendar month January." ;
            schema1:name "January" ] ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content -3.2e+00 ;
            cdif:isWeighted false ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic [ a schema1:DefinedTerm ;
            schema1:name "Mean" ;
            schema1:termCode "mean" ] .

<https://example.org/dataset/airTemperatureFlagstaff-2024> a schema1:Dataset ;
    schema1:additionalType <https://www.wikidata.org/wiki/Q47652734> ;
    schema1:conditionsOfAccess "Open access; no registration required." ;
    schema1:contributor [ a schema1:Role ;
            schema1:contributor <https://orcid.org/0000-0001-8898-3457> ;
            schema1:roleName [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://credit.niso.org/" ;
                    schema1:name "Curator" ;
                    schema1:termCode "data-curation" ] ] ;
    schema1:creator ( <https://orcid.org/0000-0002-7933-2154> ) ;
    schema1:dateModified "2024-12-31" ;
    schema1:datePublished "2025-01-15" ;
    schema1:description "Daily mean, min, and max air temperature measured at the Flagstaff Pulliam Airport weather station for the 2024 calendar year. Quality-controlled hourly observations are aggregated to daily summaries. This 'Complete' example is intended to exercise every Data Description profile property at least once." ;
    schema1:distribution <https://example.org/dist/airtemp-flg-2024.csv>,
        <https://example.org/dist/airtemp-flg-2024.nc> ;
    schema1:funding <https://example.org/grant/nsf-EAR-1234567> ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.1234/airtemp-flg-2024" ;
            schema1:value "10.1234/airtemp-flg-2024" ] ;
    schema1:inLanguage "en" ;
    schema1:keywords [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://vocab.nerc.ac.uk/collection/L05/current/> ;
                    schema1:url "https://vocab.nerc.ac.uk/collection/L05/current/CLIMOBS/" ;
                    schema1:value "CLIMOBS" ] ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/L05/current/" ;
            schema1:name "Climate observation" ;
            schema1:termCode "CLIMOBS" ],
        [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://vocab.nerc.ac.uk/collection/P02/current/> ;
                    schema1:url "https://vocab.nerc.ac.uk/collection/P02/current/CTMP/" ;
                    schema1:value "AirTemp" ] ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/P02/current/" ;
            schema1:name "Air temperature" ;
            schema1:termCode "AirTemp" ],
        "Flagstaff",
        "weather" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:measurementTechnique [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://www.wikidata.org/wiki/> ;
                    schema1:url "https://www.wikidata.org/wiki/Q1377889" ;
                    schema1:value "RTD" ] ;
            schema1:inDefinedTermSet "https://www.wikidata.org/wiki/" ;
            schema1:name "Resistance temperature detector" ;
            schema1:termCode "RTD" ] ;
    schema1:name "Daily air temperature observations, Flagstaff Arizona, 2024" ;
    schema1:provider <https://ror.org/0171mag52> ;
    schema1:publisher <https://ror.org/0171mag52> ;
    schema1:publishingPrinciples [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:description "Institutional FAIR data policy referenced by this catalog." ;
            schema1:name "FAIR data policy" ;
            schema1:url "https://example.org/policy/fair-policy.html" ] ;
    schema1:relatedLink [ a schema1:LinkRole ;
            schema1:linkRelationship "describedby" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:encodingFormat "text/html" ;
                    schema1:name "Station metadata sheet (USW00003103)" ;
                    schema1:url "https://www.ncei.noaa.gov/access/homr/file/USW00003103.station.html" ] ] ;
    schema1:sameAs [ a schema1:PropertyValue ;
            schema1:propertyID <urn:noaa-ghcnd:station-id> ;
            schema1:url "https://www.ncei.noaa.gov/access/services/data/v1?stations=USW00003103" ;
            schema1:value "USW00003103" ] ;
    schema1:spatialCoverage [ a schema1:Place ;
            schema1:geo [ a schema1:GeoCoordinates ;
                    schema1:latitude 3.51383e+01 ;
                    schema1:longitude -1.116707e+02 ] ;
            schema1:name "Flagstaff Pulliam Airport, Arizona, USA" ] ;
    schema1:subjectOf <https://example.org/dataset/airTemperatureFlagstaff-2024/metadata> ;
    schema1:temporalCoverage "2024-01-01/2024-12-31" ;
    schema1:url "https://example.org/datasets/airtemp-flg-2024" ;
    schema1:variableMeasured <https://example.org/var/dailyMaxTemperature>,
        <https://example.org/var/dailyMeanTemperature>,
        <https://example.org/var/dailyMinTemperature>,
        <https://example.org/var/observationDate>,
        <https://example.org/var/qcFlag> ;
    schema1:version "1.2" ;
    dqv:hasQualityMeasurement <https://example.org/qm/completeness-2024> ;
    prov:wasDerivedFrom [ a schema1:CreativeWork,
                dcat:Relationship ;
            schema1:description "Source archive for the hourly inputs to this dataset." ;
            schema1:name "NOAA Integrated Surface Database, hourly observations 2024" ;
            schema1:url "https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database" ] ;
    prov:wasGeneratedBy <https://example.org/act/aggregation-2024> ;
    cdif:hasPrimaryKey <https://example.org/key/airtemp-flg-2024> ;
    cdif:statistics <https://example.org/stats/dataset-rowcount> .

<https://example.org/dataset/airTemperatureFlagstaff-2024/metadata> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0>,
        <https://w3id.org/cdif/data_description/2.0>,
        <https://w3id.org/cdif/discovery/2.0> ;
    schema1:about <https://example.org/dataset/airTemperatureFlagstaff-2024> ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:creator ( <https://orcid.org/0000-0002-7933-2154> ) ;
    schema1:dateModified "2025-01-15" ;
    schema1:name "Catalog record for airtemp-flg-2024" .

<https://example.org/dist/airtemp-flg-2024.csv> a cdi:PhysicalDataSet,
        cdi:TabularTextDataSet,
        schema1:DataDownload ;
    dcterms:conformsTo <https://example.org/schemas/airtemp.csvw.json> ;
    schema1:contentSize "421888" ;
    schema1:contentUrl "https://example.org/downloads/airtemp-flg-2024.csv" ;
    schema1:description "Daily air temperature observations as delimited CSV text." ;
    schema1:encodingFormat "text/csv" ;
    schema1:name "airtemp-flg-2024.csv" ;
    spdx:checksum [ a spdx:Checksum ;
            spdx:algorithm "spdx:checksumAlgorithm_sha256" ;
            spdx:checksumValue "9a4ee2f7ba1b3c1d5a6f7b0e2f3a4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d" ] ;
    cdif:delimiter "," ;
    cdif:hasHeader true ;
    cdif:hasPhysicalMapping [ a cdif:TextMapping ;
            cdif:decimalPositions 1 ;
            cdif:defaultDecimalSeparator "." ;
            cdif:defaultDigitGroupSeparator "," ;
            cdif:defaultValue "" ;
            cdif:displayLabel "Daily mean temperature (degC)" ;
            cdif:format "decimal" ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMeanTemperature> ;
            cdif:index 1 ;
            cdif:isRequired true ;
            cdif:length 7 ;
            cdif:maximumLength 7 ;
            cdif:minimumLength 1 ;
            cdif:nullSequence "NA" ;
            cdif:numberPattern "#,##0.0" ;
            cdif:physicalDataType "float64" ;
            cdif:scale 1 ],
        [ a cdif:TextMapping ;
            cdif:displayLabel "Observation date" ;
            cdif:format "YYYY-MM-DD" ;
            cdif:formatsInstanceVariable <https://example.org/var/observationDate> ;
            cdif:index 0 ;
            cdif:isRequired true ;
            cdif:length 10 ;
            cdif:physicalDataType "date" ],
        [ a cdif:TextMapping ;
            cdif:format "decimal" ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMaxTemperature> ;
            cdif:index 3 ;
            cdif:nullSequence "NA" ;
            cdif:physicalDataType "float64" ],
        [ a cdif:TextMapping ;
            cdif:format "decimal" ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMinTemperature> ;
            cdif:index 2 ;
            cdif:nullSequence "NA" ;
            cdif:physicalDataType "float64" ],
        [ a cdif:TextMapping ;
            cdif:format "string" ;
            cdif:formatsInstanceVariable <https://example.org/var/qcFlag> ;
            cdif:index 4 ;
            cdif:nullSequence "" ;
            cdif:physicalDataType "string" ] ;
    cdif:headerRowCount 1 ;
    cdif:isDelimited true .

<https://example.org/dist/airtemp-flg-2024.nc> a cdi:PhysicalDataSet,
        cdi:StructuredDataSet,
        schema1:DataDownload ;
    schema1:contentSize "528412" ;
    schema1:contentUrl "https://example.org/downloads/airtemp-flg-2024.nc" ;
    schema1:description "Same observations packaged as a NetCDF-4 (HDF5) structured dataset; variables addressed by group/array path." ;
    schema1:encodingFormat "application/x-netcdf" ;
    schema1:name "airtemp-flg-2024.nc" ;
    cdif:hasPhysicalMapping [ a cdif:LocatorMapping ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMaxTemperature> ;
            cdif:locator "/measurements/tmax" ;
            cdif:physicalDataType "float64" ],
        [ a cdif:LocatorMapping ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMeanTemperature> ;
            cdif:locator "/measurements/tavg" ;
            cdif:physicalDataType "float64" ],
        [ a cdif:LocatorMapping ;
            cdif:formatsInstanceVariable <https://example.org/var/dailyMinTemperature> ;
            cdif:locator "/measurements/tmin" ;
            cdif:physicalDataType "float64" ],
        [ a cdif:LocatorMapping ;
            cdif:formatsInstanceVariable <https://example.org/var/observationDate> ;
            cdif:locator "/time" ;
            cdif:physicalDataType "int64" ] .

<https://example.org/enum/missingCodes> a cdif:EnumerationDomain ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID ex:codelists ;
            schema1:url "https://example.org/codelists/missingCodes" ;
            schema1:value "missingCodes" ] ;
    schema1:name "Temperature missing-value codes" ;
    cdif:purpose "Distinguish absent observations from valid measurements." ;
    cdif:references <https://example.org/codelists/missingCodes/scheme> .

<https://example.org/enum/qcFlags> a cdif:EnumerationDomain ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID ex:codelists ;
            schema1:url "https://example.org/codelists/qcFlags" ;
            schema1:value "qcFlags" ] ;
    schema1:name "QC flag code list" ;
    cdif:purpose "Quality-control flags applied to daily aggregates." ;
    cdif:references <https://example.org/codelists/qcFlags/scheme> .

<https://example.org/grant/nsf-EAR-1234567> a schema1:MonetaryGrant ;
    schema1:funder <https://ror.org/021nxhr62> ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://www.nsf.gov/awardsearch> ;
            schema1:url "https://www.nsf.gov/awardsearch/showAward?AWD_ID=1234567" ;
            schema1:value "EAR-1234567" ] ;
    schema1:name "NSF Award EAR-1234567" .

<https://example.org/key/airtemp-flg-2024> a cdif:PrimaryKey ;
    cdif:isComposedOf <https://example.org/keycomp/observationDate> .

<https://example.org/keycomp/observationDate> a cdi:ComponentPosition ;
    cdif:indexes <https://example.org/var/observationDate> ;
    cdif:value 1 .

<https://example.org/qm/completeness-2024> a dqv:QualityMeasurement ;
    schema1:description "Fraction of expected daily observations present in 2024." ;
    dqv:isMeasurementOf <https://example.org/metric/temporalCompleteness> ;
    dqv:value "0.998" .

<https://example.org/statcoll/tavg> a cdi:StatisticsCollection ;
    cdif:hasStatistics <https://example.org/catstat/tavg-byMonth-jan>,
        <https://example.org/stats/tavg-count>,
        <https://example.org/stats/tavg-meanstddev> ;
    cdif:hasWeight <https://example.org/var/dailyMeanTemperature> .

<https://example.org/stats/dataset-rowcount> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "Total" ;
            cdif:content 366 ;
            cdif:isWeighted false ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://ddialliance.org/vocab/statistic-types" ;
            schema1:name "Row count" ;
            schema1:termCode "count" ] .

<https://example.org/stats/tavg-count> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 366 ;
            cdif:isWeighted false ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://ddialliance.org/vocab/statistic-types" ;
            schema1:name "Valid observations" ;
            schema1:termCode "count" ] .

<https://example.org/stats/tavg-meanstddev> a cdi:Statistics ;
    cdif:statistic [ cdif:computationBase "ValidOnly" ;
            cdif:content 9.84e+00 ;
            cdif:isWeighted false ;
            cdif:typeOfNumericValue "decimal" ] ;
    cdif:typeOfStatistic [ a schema1:DefinedTerm ;
            schema1:name "Standard deviation" ;
            schema1:termCode "stdDev" ] .

<https://example.org/vacd/temperature> a cdi:ValueAndConceptDescription ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID ex:vacd ;
            schema1:url "https://example.org/vacd/temperature-degC" ;
            schema1:value "temperature-degC" ] ;
    cdif:classificationLevel "Interval" ;
    cdif:description "Real-valued air temperature in degrees Celsius within plausible surface bounds." ;
    cdif:formatPattern "#,##0.0" ;
    cdif:logicalExpression "all reals x such that -90 <= x <= 60" ;
    cdif:maximumValueInclusive "60.0" ;
    cdif:minimumValueInclusive "-90.0" ;
    cdif:regularExpression "^-?\\d{1,2}(\\.\\d)?$" .

<https://example.org/vacd/temperature-sentinel> a cdi:ValueAndConceptDescription ;
    cdif:classificationLevel "Nominal" ;
    cdif:description "Sentinel codes used in the source file for missing or suspect values." .

<https://example.org/vd/qcFlag-substantive> a cdif:SubstantiveValueDomain ;
    cdif:displayLabel "QC flag codes" ;
    cdif:recommendedDataType "xsd:string" ;
    cdif:takesValuesFrom <https://example.org/enum/qcFlags> .

<https://example.org/vd/temperature-sentinel> a cdif:SentinelValueDomain ;
    cdif:displayLabel "Missing-value codes for temperature" ;
    cdif:isDescribedBy <https://example.org/vacd/temperature-sentinel> ;
    cdif:recommendedDataType "xsd:string" ;
    cdif:takesValuesFrom <https://example.org/enum/missingCodes> .

<https://example.org/vd/temperature-substantive> a cdif:SubstantiveValueDomain ;
    cdif:displayLabel "Air temperature in degrees Celsius" ;
    cdif:isDescribedBy <https://example.org/vacd/temperature> ;
    cdif:recommendedDataType "xsd:decimal" .

<https://orcid.org/0000-0001-8898-3457> a schema1:Person ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-8898-3457" ;
            schema1:value "0000-0001-8898-3457" ] ;
    schema1:name "Mojarro, Angel" .

<https://ror.org/021nxhr62> a schema1:Organization ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/021nxhr62" ;
            schema1:value "021nxhr62" ] ;
    schema1:name "National Science Foundation" .

<https://example.org/var/qcFlag> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:description "Quality-control flag qualifying the daily mean temperature value." ;
    schema1:name "qc_flag" ;
    schema1:propertyID <https://example.org/props/qcFlag> ;
    cdif:hasIntendedDataType "xsd:string" ;
    cdif:physicalDataType "string" ;
    cdif:platformType "R statistical environment, v4.3" ;
    cdif:qualifies <https://example.org/var/dailyMeanTemperature> ;
    cdif:role "Attribute" ;
    cdif:takesSubstantiveValuesFrom <https://example.org/vd/qcFlag-substantive> .

<https://orcid.org/0000-0002-7933-2154> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "smr@example.org" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0002-7933-2154" ;
            schema1:value "0000-0002-7933-2154" ],
        [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0002-7933-2154" ;
            schema1:value "0000-0002-7933-2154" ] ;
    schema1:name "Richard, Stephen M." .

<https://ror.org/0171mag52> a schema1:Organization ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/0171mag52" ;
            schema1:value "0171mag52" ],
        [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/0171mag52" ;
            schema1:value "0171mag52" ] ;
    schema1:name "Northern Arizona University, Earth Science Data Archive" .

<https://example.org/var/dailyMaxTemperature> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:alternateName "max_temp",
        "tmax" ;
    schema1:description "Daily maximum air temperature, degrees Celsius." ;
    schema1:maxValue 3.89e+01 ;
    schema1:minValue -1.53e+01 ;
    schema1:name "tmax" ;
    schema1:propertyID <https://qudt.org/vocab/quantitykind/Temperature> ;
    schema1:unitCode "CEL" ;
    schema1:unitText "degC" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" .

<https://example.org/var/dailyMinTemperature> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:alternateName "min_temp",
        "tmin" ;
    schema1:description "Daily minimum air temperature, degrees Celsius." ;
    schema1:maxValue 2.46e+01 ;
    schema1:minValue -2.81e+01 ;
    schema1:name "tmin" ;
    schema1:propertyID <https://qudt.org/vocab/quantitykind/Temperature> ;
    schema1:unitCode "CEL" ;
    schema1:unitText "degC" ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:physicalDataType "float64" ;
    cdif:role "Measure" .

<https://example.org/var/observationDate> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:alternateName "date",
        "observation_date" ;
    schema1:description "ISO 8601 calendar date for the daily observation." ;
    schema1:name "obs_date" ;
    schema1:propertyID <http://purl.obolibrary.org/obo/NCIT_C25164> ;
    cdif:function "temporalDesignation" ;
    cdif:hasIntendedDataType "xsd:date" ;
    cdif:physicalDataType "date" ;
    cdif:role "UnitIdentifier" ;
    cdif:usesConcept [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "http://purl.obolibrary.org/obo/" ;
            schema1:name "Date" ;
            schema1:termCode "NCIT_C25164" ] .

<https://example.org/var/dailyMeanTemperature> a cdi:InstanceVariable,
        schema1:PropertyValue ;
    schema1:alternateName "mean_temp",
        "tavg" ;
    schema1:description "Daily mean air temperature, degrees Celsius." ;
    schema1:maxValue 3.17e+01 ;
    schema1:measurementTechnique "Aggregation of QC'd hourly RTD observations to a daily mean." ;
    schema1:minValue -2.24e+01 ;
    schema1:name "tavg" ;
    schema1:propertyID <https://qudt.org/vocab/quantitykind/Temperature> ;
    schema1:unitCode "CEL" ;
    schema1:unitText "degC" ;
    cdif:describedUnitOfMeasure [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://qudt.org/vocab/unit/" ;
            schema1:name "degree Celsius" ;
            schema1:termCode "CEL" ] ;
    cdif:hasIntendedDataType "xsd:decimal" ;
    cdif:isDescribedByStatisticsCollection <https://example.org/statcoll/tavg> ;
    cdif:physicalDataType "float64" ;
    cdif:platformType "R statistical environment, v4.3" ;
    cdif:role "Measure" ;
    cdif:simpleUnitOfMeasure "degree Celsius" ;
    cdif:source "Aggregated from NOAA ISD hourly air temperature." ;
    cdif:takesSentinelValuesFrom <https://example.org/vd/temperature-sentinel> ;
    cdif:takesSubstantiveValuesFrom <https://example.org/vd/temperature-substantive> ;
    cdif:usesConcept [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://qudt.org/vocab/quantitykind/" ;
            schema1:name "Air temperature" ;
            schema1:termCode "Temperature" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
title: CDIF Data Description metadata profile
description: CDIF Data Description profile. Composes cdifCore with discovery properties
  and data description extensions for detailed variable and structure documentation.
allOf:
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCore/schema.yaml
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDiscovery/schema.yaml
- $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDataDescription/schema.yaml
x-jsonld-prefixes:
  cdif: https://w3id.org/cdif/
  schema: http://schema.org/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
  dcterms: http://purl.org/dc/terms/
  geosparql: http://www.opengis.net/ont/geosparql#
  spdx: http://spdx.org/rdf/terms#
  time: http://www.w3.org/2006/time#
  skos: http://www.w3.org/2004/02/skos/core#
  prov: http://www.w3.org/ns/prov#
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifCompositeProfile.DiscoveryDataDescription
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-17'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/schema.yaml)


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
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "geosparql": "http://www.opengis.net/ont/geosparql#",
    "spdx": "http://spdx.org/rdf/terms#",
    "time": "http://www.w3.org/2006/time#",
    "xas": "cdif:xas/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "ada": "https://ada.astromat.org/metadata/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifCompositeProfile/DiscoveryDataDescription/context.jsonld)

## Sources

* [CDIF book](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#schema-org-implementation-of-cdif-metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifCompositeProfile/DiscoveryDataDescription`

