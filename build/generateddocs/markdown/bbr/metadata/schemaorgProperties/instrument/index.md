
# Instrument Description (Schema)

`cdif.bbr.metadata.schemaorgProperties.instrument` *v0.2*

Schema for describing laboratory instruments and instrument systems. Supports ownership (schema:contributor with roles), manufacturer, model, commissioning dates, instrument type classification, hierarchical sub-components via schema:hasPart, domain-specific properties, and related links. Uses building blocks: identifier, organization, person, definedTerm, agentInRole, additionalProperty (schemaorgProperties), labeledLink (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Instrument Description

Schema for describing laboratory instruments and instrument systems. Combines instrument identity, ownership, manufacturer/model, commissioning lifecycle, hierarchical sub-components, and domain-specific properties.

### Defined properties

- **@context** - JSON-LD context (requires schema prefix)
- **@id** - persistent identifier URI for this instrument record
- **@type** - must include schema:Product (schema:Thing is allowed, not required)
- **schema:additionalType** - domain-specific type classifications (e.g. wd:Q3099911 for scientific instrument)
- **schema:name** - human-readable name (min 3 characters)
- **schema:description** - text description of purpose and capabilities
- **schema:alternateName** - alternate names (make/model, abbreviation)
- **schema:identifier** - formal identifiers (PIDINST, serial number, inventory number)
- **schema:url** - landing page URL
- **schema:manufacturer** - organization that manufactured the instrument
- **schema:model** - product model (name, identifier)
- **schema:category** - instrument type from controlled vocabulary. Either this or
  **schema:additionalType** satisfies the classification check in `rules.shacl`
  (`cdifd:instrumentClassified`); most CDIF records use `schema:additionalType`, carrying an IRI
  such as `xas:xraymonochromator` or `nxs:base_classes/NXinstrument.html`.
- **schema:owner** - organization that owns the instrument
- **schema:contributor** - agents in roles (operator, custodian, PI — use schema:owner for ownership)
- **schema:additionalProperty** - instrument-specific properties (measured variables, detection limits, calibration, etc.)
- **schema:validFrom** / **schema:validThrough** - commissioned/decommissioned dates
- **schema:hasPart** - sub-components of the instrument system
- **schema:relatedLink** - links to manuals, datasheets, calibration records
- **schema:subjectOf** - catalog record metadata

### Dependencies

- [identifier](../identifier/) - structured identifier pattern
- [organization](../organization/) - organization schema
- [person](../person/) - person schema
- [definedTerm](../definedTerm/) - controlled vocabulary term
- [agentInRole](../agentInRole/) - agent with qualified role
- [additionalProperty](../additionalProperty/) - PropertyValue for extension properties
- [labeledLink](../labeledLink/) - typed link to related resource

## Examples

### Example Py-GC-MS/MS instrument system with sub-components.
NASA GSFC Astrobiology Analytical Lab Pyrolysis-GC-MS/MS system
demonstrating the full instrument description building block:
schema:Product + schema:Thing typing, manufacturer (Thermo Fisher),
model (TSQ 9000), category (NERC vocab), contributors with roles
(owner, PI, operator), additionalProperty (measured variables,
detection limits), validFrom (commissioned date), hasPart
sub-components (pyrolysis oven, gas chromatograph, mass spectrometer
each with their own manufacturer/model/properties), relatedLink
(manual, publication, calibration record), and subjectOf catalog record.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "spdx": "http://spdx.org/rdf/terms#",
    "wd": "https://www.wikidata.org/entity/",
    "ex": "https://example.org/",
    "dcat": "http://www.w3.org/ns/dcat#"
  },
  "@id": "ex:instrument-pygcmsms-gsfc-001",
  "@type": [
    "schema:Product",
    "schema:Thing"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q3099911"
    },
    {
      "@id": "wd:Q420427"
    }
  ],
  "schema:name": "Pyrolysis-GC-MS/MS System (NASA GSFC Astrobiology Analytical Lab)",
  "schema:description": "Integrated pyrolysis-gas chromatography-tandem mass spectrometry instrument system used for characterization of complex organic mixtures in bulk solid samples. Combines a flash pyrolysis front-end (up to 1300°C at 10°C/ms) with gas chromatographic separation and triple-quadrupole mass spectrometry with simultaneous full scan and timed SRM/MRM acquisition. Primary application: direct microanalysis of extraterrestrial materials without chemical pretreatment.",
  "schema:alternateName": [
    "Py-GC-MS/MS",
    "GSFC Astrobiology Lab Pyrolysis GC-MS System"
  ],
  "schema:identifier": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://doi.org"
      },
      "schema:value": "10.xxxx/instrument.pygcms.gsfc.001",
      "schema:url": "https://doi.org/10.xxxx/instrument.pygcms.gsfc.001"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "inventoryNumber",
      "schema:value": "GSFC-AAL-PYGCMS-001"
    }
  ],
  "schema:url": "https://science.gsfc.nasa.gov/sed/bio/jason.p.dworkin",
  "schema:manufacturer": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Thermo Fisher Scientific",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03x1z2w73",
      "schema:url": "https://ror.org/03x1z2w73"
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "info@thermofisher.com",
      "schema:url": "https://www.thermofisher.com/contact-us.html"
    }
  },
  "schema:model": {
    "@type": [
      "schema:ProductModel"
    ],
    "schema:name": "TSQ 9000 Triple Quadrupole GC-MS/MS",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "serialNumber",
      "schema:value": "TSQ96CI2301004"
    }
  },
  "schema:category": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Gas Chromatography Mass Spectrometry",
      "schema:termCode": "GCMS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "LAB02",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/LAB02/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Pyrolysis Gas Chromatography Mass Spectrometry",
      "schema:termCode": "Py-GC-MS",
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    }
  ],
  "schema:owner": {
    "@id": "https://ror.org/0171mag52",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "NASA Goddard Space Flight Center",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "0171mag52",
      "schema:url": "https://ror.org/0171mag52"
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "gsfc-aal@nasa.gov"
    }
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
        "schema:name": "Principal Investigator",
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "investigation"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0002-4805-7062",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Dworkin, Jason P.",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0002-4805-7062",
          "schema:url": "https://orcid.org/0000-0002-4805-7062"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "jason.p.dworkin@nasa.gov"
        }
      }
    },
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": "Operator",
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
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "angel.mojarro@nasa.gov"
        }
      }
    }
  ],
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "MeasuredVariable"
      ],
      "schema:name": "Measured variables",
      "schema:value": "mass-to-charge ratio (m/z); ion abundance; retention time"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "detectionLimit"
      ],
      "schema:name": "Full scan detection limit",
      "schema:value": "sub-nanogram",
      "schema:unitText": "ng"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "scanRange"
      ],
      "schema:name": "Full scan m/z range",
      "schema:value": "50-500"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "mrmCapability"
      ],
      "schema:name": "MRM target compounds",
      "schema:value": 38
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "ionizationMode"
      ],
      "schema:name": "Ionization mode",
      "schema:value": "Electron Ionization (EI), positive polarity"
    }
  ],
  "schema:validFrom": "2023-01-15",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-pyrolysis-oven",
      "schema:name": "Pyrolysis Oven",
      "schema:description": "Flash pyrolysis front-end interface coupled to GC-MS. Flash heats at 10°C/ms to temperatures up to 1300°C. Samples loaded in quartz tubes.",
      "schema:additionalType": [
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "CDS Analytical"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "Pyroprobe 6150"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "maxTemperature"
          ],
          "schema:name": "Maximum temperature",
          "schema:value": 1300,
          "schema:unitText": "°C"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "heatingRate"
          ],
          "schema:name": "Maximum heating rate",
          "schema:value": 10,
          "schema:unitText": "°C/ms"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-gas-chromatograph",
      "schema:name": "Gas Chromatograph with Rtx-5ms column",
      "schema:description": "GC with Rtx-5ms (5% diphenyl / 95% dimethyl polysiloxane) fused silica capillary column, 30 m × 0.250 mm × 0.50 µm, with 5 m × 0.250 mm guard column. Helium carrier gas at 1.500 mL/min.",
      "schema:additionalType": [
        {
          "@id": "wd:Q848143"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Thermo Fisher Scientific"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "TRACE 1310"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "columnType"
          ],
          "schema:name": "Column",
          "schema:value": "Rtx-5ms, 30 m × 0.250 mm × 0.50 µm + 5 m guard"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "carrierGas"
          ],
          "schema:name": "Carrier gas",
          "schema:value": "Helium"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "carrierGasFlow"
          ],
          "schema:name": "Carrier gas flow rate",
          "schema:value": 1.5,
          "schema:unitText": "mL/min"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-mass-spectrometer",
      "schema:name": "Thermo Scientific TSQ Triple-Quadrupole Mass Spectrometer",
      "schema:description": "TSQ triple-quadrupole MS operated in EI mode, positive polarity, with simultaneous full scan (m/z 50-500) and timed SRM/MRM capability targeting 38 organic compounds.",
      "schema:additionalType": [
        {
          "@id": "wd:Q180809"
        }
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "serialNumber",
        "schema:value": "TSQ96CI2301004"
      },
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Thermo Fisher Scientific"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "TSQ 9000"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "detectorGain"
          ],
          "schema:name": "Detector gain",
          "schema:value": 100000
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "scanTime"
          ],
          "schema:name": "Full scan time",
          "schema:value": 0.1,
          "schema:unitText": "s"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "ionSourceTemperature"
          ],
          "schema:name": "Ion source temperature",
          "schema:value": 300,
          "schema:unitText": "°C"
        }
      ]
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "user guide",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "TSQ 9000 User Guide",
        "schema:url": "https://www.thermofisher.com/document-connect/document-connect.html?url=https://assets.thermofisher.com/TFS-Assets/CMD/manuals/man-80000-97071-tsq-9000-user-guide.pdf",
        "schema:description": "User manual for the TSQ 9000 triple quadrupole GC-MS/MS system"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "publication reporting results from this instrument",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Dworkin et al. (2024) — Organic compounds in asteroid Bennu samples",
        "schema:url": "https://doi.org/10.1038/s41586-024-08335-1"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "calibration record",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "2023 annual calibration report",
        "schema:url": "https://example.org/calibration/pygcms-gsfc-2023.pdf"
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:metadata-instrument-pygcms-001",
    "@type": [
      "schema:DigitalDocument"
    ],
    "schema:dateModified": "2026-03-15",
    "schema:about": {
      "@id": "ex:instrument-pygcmsms-gsfc-001"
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
      "dcterms": "http://purl.org/dc/terms/",
      "wd": "https://www.wikidata.org/entity/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "spdx": "http://spdx.org/rdf/terms#",
      "wd": "https://www.wikidata.org/entity/",
      "ex": "https://example.org/",
      "dcat": "http://www.w3.org/ns/dcat#"
    }
  ],
  "@id": "ex:instrument-pygcmsms-gsfc-001",
  "@type": [
    "schema:Product",
    "schema:Thing"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q3099911"
    },
    {
      "@id": "wd:Q420427"
    }
  ],
  "schema:name": "Pyrolysis-GC-MS/MS System (NASA GSFC Astrobiology Analytical Lab)",
  "schema:description": "Integrated pyrolysis-gas chromatography-tandem mass spectrometry instrument system used for characterization of complex organic mixtures in bulk solid samples. Combines a flash pyrolysis front-end (up to 1300\u00b0C at 10\u00b0C/ms) with gas chromatographic separation and triple-quadrupole mass spectrometry with simultaneous full scan and timed SRM/MRM acquisition. Primary application: direct microanalysis of extraterrestrial materials without chemical pretreatment.",
  "schema:alternateName": [
    "Py-GC-MS/MS",
    "GSFC Astrobiology Lab Pyrolysis GC-MS System"
  ],
  "schema:identifier": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://doi.org"
      },
      "schema:value": "10.xxxx/instrument.pygcms.gsfc.001",
      "schema:url": "https://doi.org/10.xxxx/instrument.pygcms.gsfc.001"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "inventoryNumber",
      "schema:value": "GSFC-AAL-PYGCMS-001"
    }
  ],
  "schema:url": "https://science.gsfc.nasa.gov/sed/bio/jason.p.dworkin",
  "schema:manufacturer": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Thermo Fisher Scientific",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03x1z2w73",
      "schema:url": "https://ror.org/03x1z2w73"
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "info@thermofisher.com",
      "schema:url": "https://www.thermofisher.com/contact-us.html"
    }
  },
  "schema:model": {
    "@type": [
      "schema:ProductModel"
    ],
    "schema:name": "TSQ 9000 Triple Quadrupole GC-MS/MS",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "serialNumber",
      "schema:value": "TSQ96CI2301004"
    }
  },
  "schema:category": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Gas Chromatography Mass Spectrometry",
      "schema:termCode": "GCMS",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "LAB02",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/LAB02/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    },
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Pyrolysis Gas Chromatography Mass Spectrometry",
      "schema:termCode": "Py-GC-MS",
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    }
  ],
  "schema:owner": {
    "@id": "https://ror.org/0171mag52",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "NASA Goddard Space Flight Center",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "0171mag52",
      "schema:url": "https://ror.org/0171mag52"
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "gsfc-aal@nasa.gov"
    }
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
        "schema:name": "Principal Investigator",
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "investigation"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0002-4805-7062",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Dworkin, Jason P.",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0002-4805-7062",
          "schema:url": "https://orcid.org/0000-0002-4805-7062"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "jason.p.dworkin@nasa.gov"
        }
      }
    },
    {
      "@type": [
        "schema:Role"
      ],
      "schema:roleName": "Operator",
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
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "angel.mojarro@nasa.gov"
        }
      }
    }
  ],
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "MeasuredVariable"
      ],
      "schema:name": "Measured variables",
      "schema:value": "mass-to-charge ratio (m/z); ion abundance; retention time"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "detectionLimit"
      ],
      "schema:name": "Full scan detection limit",
      "schema:value": "sub-nanogram",
      "schema:unitText": "ng"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "scanRange"
      ],
      "schema:name": "Full scan m/z range",
      "schema:value": "50-500"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "mrmCapability"
      ],
      "schema:name": "MRM target compounds",
      "schema:value": 38
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "ionizationMode"
      ],
      "schema:name": "Ionization mode",
      "schema:value": "Electron Ionization (EI), positive polarity"
    }
  ],
  "schema:validFrom": "2023-01-15",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-pyrolysis-oven",
      "schema:name": "Pyrolysis Oven",
      "schema:description": "Flash pyrolysis front-end interface coupled to GC-MS. Flash heats at 10\u00b0C/ms to temperatures up to 1300\u00b0C. Samples loaded in quartz tubes.",
      "schema:additionalType": [
        {
          "@id": "wd:Q3099911"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "CDS Analytical"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "Pyroprobe 6150"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "maxTemperature"
          ],
          "schema:name": "Maximum temperature",
          "schema:value": 1300,
          "schema:unitText": "\u00b0C"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "heatingRate"
          ],
          "schema:name": "Maximum heating rate",
          "schema:value": 10,
          "schema:unitText": "\u00b0C/ms"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-gas-chromatograph",
      "schema:name": "Gas Chromatograph with Rtx-5ms column",
      "schema:description": "GC with Rtx-5ms (5% diphenyl / 95% dimethyl polysiloxane) fused silica capillary column, 30 m \u00d7 0.250 mm \u00d7 0.50 \u00b5m, with 5 m \u00d7 0.250 mm guard column. Helium carrier gas at 1.500 mL/min.",
      "schema:additionalType": [
        {
          "@id": "wd:Q848143"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Thermo Fisher Scientific"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "TRACE 1310"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "columnType"
          ],
          "schema:name": "Column",
          "schema:value": "Rtx-5ms, 30 m \u00d7 0.250 mm \u00d7 0.50 \u00b5m + 5 m guard"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "carrierGas"
          ],
          "schema:name": "Carrier gas",
          "schema:value": "Helium"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "carrierGasFlow"
          ],
          "schema:name": "Carrier gas flow rate",
          "schema:value": 1.5,
          "schema:unitText": "mL/min"
        }
      ]
    },
    {
      "@type": [
        "schema:Thing",
        "schema:Product"
      ],
      "@id": "ex:component-mass-spectrometer",
      "schema:name": "Thermo Scientific TSQ Triple-Quadrupole Mass Spectrometer",
      "schema:description": "TSQ triple-quadrupole MS operated in EI mode, positive polarity, with simultaneous full scan (m/z 50-500) and timed SRM/MRM capability targeting 38 organic compounds.",
      "schema:additionalType": [
        {
          "@id": "wd:Q180809"
        }
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "serialNumber",
        "schema:value": "TSQ96CI2301004"
      },
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Thermo Fisher Scientific"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "TSQ 9000"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "detectorGain"
          ],
          "schema:name": "Detector gain",
          "schema:value": 100000
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "scanTime"
          ],
          "schema:name": "Full scan time",
          "schema:value": 0.1,
          "schema:unitText": "s"
        },
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "ionSourceTemperature"
          ],
          "schema:name": "Ion source temperature",
          "schema:value": 300,
          "schema:unitText": "\u00b0C"
        }
      ]
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "user guide",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "TSQ 9000 User Guide",
        "schema:url": "https://www.thermofisher.com/document-connect/document-connect.html?url=https://assets.thermofisher.com/TFS-Assets/CMD/manuals/man-80000-97071-tsq-9000-user-guide.pdf",
        "schema:description": "User manual for the TSQ 9000 triple quadrupole GC-MS/MS system"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "publication reporting results from this instrument",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Dworkin et al. (2024) \u2014 Organic compounds in asteroid Bennu samples",
        "schema:url": "https://doi.org/10.1038/s41586-024-08335-1"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "calibration record",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "2023 annual calibration report",
        "schema:url": "https://example.org/calibration/pygcms-gsfc-2023.pdf"
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:metadata-instrument-pygcms-001",
    "@type": [
      "schema:DigitalDocument"
    ],
    "schema:dateModified": "2026-03-15",
    "schema:about": {
      "@id": "ex:instrument-pygcmsms-gsfc-001"
    }
  }
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix wd: <https://www.wikidata.org/entity/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:component-gas-chromatograph a schema1:Product,
        schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Carrier gas flow rate" ;
            schema1:propertyID "carrierGasFlow" ;
            schema1:unitText "mL/min" ;
            schema1:value 1.5e+00 ],
        [ a schema1:PropertyValue ;
            schema1:name "Carrier gas" ;
            schema1:propertyID "carrierGas" ;
            schema1:value "Helium" ],
        [ a schema1:PropertyValue ;
            schema1:name "Column" ;
            schema1:propertyID "columnType" ;
            schema1:value "Rtx-5ms, 30 m × 0.250 mm × 0.50 µm + 5 m guard" ] ;
    schema1:additionalType wd:Q848143 ;
    schema1:description "GC with Rtx-5ms (5% diphenyl / 95% dimethyl polysiloxane) fused silica capillary column, 30 m × 0.250 mm × 0.50 µm, with 5 m × 0.250 mm guard column. Helium carrier gas at 1.500 mL/min." ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Thermo Fisher Scientific" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "TRACE 1310" ] ;
    schema1:name "Gas Chromatograph with Rtx-5ms column" .

ex:component-mass-spectrometer a schema1:Product,
        schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Detector gain" ;
            schema1:propertyID "detectorGain" ;
            schema1:value 100000 ],
        [ a schema1:PropertyValue ;
            schema1:name "Full scan time" ;
            schema1:propertyID "scanTime" ;
            schema1:unitText "s" ;
            schema1:value 1e-01 ],
        [ a schema1:PropertyValue ;
            schema1:name "Ion source temperature" ;
            schema1:propertyID "ionSourceTemperature" ;
            schema1:unitText "°C" ;
            schema1:value 300 ] ;
    schema1:additionalType wd:Q180809 ;
    schema1:description "TSQ triple-quadrupole MS operated in EI mode, positive polarity, with simultaneous full scan (m/z 50-500) and timed SRM/MRM capability targeting 38 organic compounds." ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "serialNumber" ;
            schema1:value "TSQ96CI2301004" ] ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Thermo Fisher Scientific" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "TSQ 9000" ] ;
    schema1:name "Thermo Scientific TSQ Triple-Quadrupole Mass Spectrometer" .

ex:component-pyrolysis-oven a schema1:Product,
        schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Maximum heating rate" ;
            schema1:propertyID "heatingRate" ;
            schema1:unitText "°C/ms" ;
            schema1:value 10 ],
        [ a schema1:PropertyValue ;
            schema1:name "Maximum temperature" ;
            schema1:propertyID "maxTemperature" ;
            schema1:unitText "°C" ;
            schema1:value 1300 ] ;
    schema1:additionalType wd:Q3099911 ;
    schema1:description "Flash pyrolysis front-end interface coupled to GC-MS. Flash heats at 10°C/ms to temperatures up to 1300°C. Samples loaded in quartz tubes." ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "CDS Analytical" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "Pyroprobe 6150" ] ;
    schema1:name "Pyrolysis Oven" .

ex:instrument-pygcmsms-gsfc-001 a schema1:Product,
        schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Ionization mode" ;
            schema1:propertyID "ionizationMode" ;
            schema1:value "Electron Ionization (EI), positive polarity" ],
        [ a schema1:PropertyValue ;
            schema1:name "MRM target compounds" ;
            schema1:propertyID "mrmCapability" ;
            schema1:value 38 ],
        [ a schema1:PropertyValue ;
            schema1:name "Measured variables" ;
            schema1:propertyID "MeasuredVariable" ;
            schema1:value "mass-to-charge ratio (m/z); ion abundance; retention time" ],
        [ a schema1:PropertyValue ;
            schema1:name "Full scan detection limit" ;
            schema1:propertyID "detectionLimit" ;
            schema1:unitText "ng" ;
            schema1:value "sub-nanogram" ],
        [ a schema1:PropertyValue ;
            schema1:name "Full scan m/z range" ;
            schema1:propertyID "scanRange" ;
            schema1:value "50-500" ] ;
    schema1:additionalType wd:Q3099911,
        wd:Q420427 ;
    schema1:alternateName "GSFC Astrobiology Lab Pyrolysis GC-MS System",
        "Py-GC-MS/MS" ;
    schema1:category [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://vocab.nerc.ac.uk/collection/L05/current/> ;
                    schema1:url "https://vocab.nerc.ac.uk/collection/L05/current/LAB02/" ;
                    schema1:value "LAB02" ] ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/L05/current/" ;
            schema1:name "Gas Chromatography Mass Spectrometry" ;
            schema1:termCode "GCMS" ],
        [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/L05/current/" ;
            schema1:name "Pyrolysis Gas Chromatography Mass Spectrometry" ;
            schema1:termCode "Py-GC-MS" ] ;
    schema1:contributor [ a schema1:Role ;
            schema1:contributor <https://orcid.org/0000-0001-8898-3457> ;
            schema1:roleName "Operator" ],
        [ a schema1:Role ;
            schema1:contributor <https://orcid.org/0000-0002-4805-7062> ;
            schema1:roleName [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://credit.niso.org/" ;
                    schema1:name "Principal Investigator" ;
                    schema1:termCode "investigation" ] ] ;
    schema1:description "Integrated pyrolysis-gas chromatography-tandem mass spectrometry instrument system used for characterization of complex organic mixtures in bulk solid samples. Combines a flash pyrolysis front-end (up to 1300°C at 10°C/ms) with gas chromatographic separation and triple-quadrupole mass spectrometry with simultaneous full scan and timed SRM/MRM acquisition. Primary application: direct microanalysis of extraterrestrial materials without chemical pretreatment." ;
    schema1:hasPart ex:component-gas-chromatograph,
        ex:component-mass-spectrometer,
        ex:component-pyrolysis-oven ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "inventoryNumber" ;
            schema1:value "GSFC-AAL-PYGCMS-001" ],
        [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.xxxx/instrument.pygcms.gsfc.001" ;
            schema1:value "10.xxxx/instrument.pygcms.gsfc.001" ] ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:contactPoint [ a schema1:ContactPoint ;
                    schema1:email "info@thermofisher.com" ;
                    schema1:url "https://www.thermofisher.com/contact-us.html" ] ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://ror.org> ;
                    schema1:url "https://ror.org/03x1z2w73" ;
                    schema1:value "03x1z2w73" ] ;
            schema1:name "Thermo Fisher Scientific" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID "serialNumber" ;
                    schema1:value "TSQ96CI2301004" ] ;
            schema1:name "TSQ 9000 Triple Quadrupole GC-MS/MS" ] ;
    schema1:name "Pyrolysis-GC-MS/MS System (NASA GSFC Astrobiology Analytical Lab)" ;
    schema1:owner <https://ror.org/0171mag52> ;
    schema1:relatedLink [ a schema1:LinkRole ;
            schema1:linkRelationship "calibration record" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:name "2023 annual calibration report" ;
                    schema1:url "https://example.org/calibration/pygcms-gsfc-2023.pdf" ] ],
        [ a schema1:LinkRole ;
            schema1:linkRelationship "publication reporting results from this instrument" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:name "Dworkin et al. (2024) — Organic compounds in asteroid Bennu samples" ;
                    schema1:url "https://doi.org/10.1038/s41586-024-08335-1" ] ],
        [ a schema1:LinkRole ;
            schema1:linkRelationship "user guide" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:description "User manual for the TSQ 9000 triple quadrupole GC-MS/MS system" ;
                    schema1:name "TSQ 9000 User Guide" ;
                    schema1:url "https://www.thermofisher.com/document-connect/document-connect.html?url=https://assets.thermofisher.com/TFS-Assets/CMD/manuals/man-80000-97071-tsq-9000-user-guide.pdf" ] ] ;
    schema1:subjectOf ex:metadata-instrument-pygcms-001 ;
    schema1:url "https://science.gsfc.nasa.gov/sed/bio/jason.p.dworkin" ;
    schema1:validFrom "2023-01-15" .

ex:metadata-instrument-pygcms-001 a schema1:DigitalDocument ;
    schema1:about ex:instrument-pygcmsms-gsfc-001 ;
    schema1:dateModified "2026-03-15" .

<https://orcid.org/0000-0001-8898-3457> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "angel.mojarro@nasa.gov" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-8898-3457" ;
            schema1:value "0000-0001-8898-3457" ] ;
    schema1:name "Mojarro, Angel" .

<https://orcid.org/0000-0002-4805-7062> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "jason.p.dworkin@nasa.gov" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0002-4805-7062" ;
            schema1:value "0000-0002-4805-7062" ] ;
    schema1:name "Dworkin, Jason P." .

<https://ror.org/0171mag52> a schema1:Organization ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "gsfc-aal@nasa.gov" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/0171mag52" ;
            schema1:value "0171mag52" ] ;
    schema1:name "NASA Goddard Space Flight Center" .


```


### Complete ICP-MS instrument with decommissioning and @id sub-component reference.
Instrument instance exercising all properties including validThrough
(decommissioned instrument) and hasPart with both inline component
and @id-only reference. Covers: additionalType, name, description,
alternateName, identifier (multiple), url, manufacturer, model,
category, owner, contributor (with DefinedTerm roleName),
additionalProperty, validFrom, validThrough, hasPart (inline +
reference), relatedLink, and subjectOf catalog record.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "wd": "https://www.wikidata.org/entity/",
    "ex": "https://example.org/"
  },
  "@id": "ex:instrument-icpms-lab42",
  "@type": [
    "schema:Product",
    "schema:Thing"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q223767"
    }
  ],
  "schema:name": "ICP-MS System (Stable Isotope Geochemistry Lab)",
  "schema:description": "Inductively coupled plasma mass spectrometer for trace element and isotope ratio analysis of geological and environmental samples. Equipped with collision/reaction cell for polyatomic interference removal. Typical applications include REE patterns, U-Pb geochronology screening, and water quality trace metals.",
  "schema:alternateName": [
    "ICP-MS",
    "Lab 42 Quadrupole ICP-MS"
  ],
  "schema:identifier": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://doi.org"
      },
      "schema:value": "10.xxxx/instrument.icpms.lab42",
      "schema:url": "https://doi.org/10.xxxx/instrument.icpms.lab42"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "inventoryNumber",
      "schema:value": "GEOL-LAB42-ICPMS-003"
    }
  ],
  "schema:url": "https://example.org/facilities/lab42/icpms",
  "schema:manufacturer": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Agilent Technologies",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03kbsn367",
      "schema:url": "https://ror.org/03kbsn367"
    }
  },
  "schema:model": {
    "@type": [
      "schema:ProductModel"
    ],
    "schema:name": "Agilent 7900 ICP-MS",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "serialNumber",
      "schema:value": "JP19200456"
    }
  },
  "schema:category": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Inductively Coupled Plasma Mass Spectrometry",
      "schema:termCode": "LAB21",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "LAB21",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/LAB21/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    }
  ],
  "schema:owner": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03m2x1q45",
      "schema:url": "https://ror.org/03m2x1q45"
    }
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
        "schema:name": "Laboratory Manager",
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "resources"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0001-9876-5432",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Park, Soo-Jin",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0001-9876-5432",
          "schema:url": "https://orcid.org/0000-0001-9876-5432"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "spark@arizona.edu"
        }
      }
    }
  ],
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "detectionLimit"
      ],
      "schema:name": "Detection limit (most elements)",
      "schema:value": "sub-ppt",
      "schema:unitText": "parts per trillion"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "massRange"
      ],
      "schema:name": "Mass range",
      "schema:value": "2-260",
      "schema:unitText": "amu"
    }
  ],
  "schema:validFrom": "2019-06-01",
  "schema:validThrough": "2026-01-15",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing"
      ],
      "@id": "ex:component-autosampler-lab42",
      "schema:name": "Autosampler for ICP-MS",
      "schema:description": "Automated sample introduction system with 240-position sample tray and integrated rinse station",
      "schema:alternateName": [
        "ASX-560 Autosampler"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "serialNumber",
        "schema:value": "ASX-2019-0789"
      },
      "schema:additionalType": [
        {
          "@id": "wd:Q16653419"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Agilent Technologies"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "ASX-560"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "capacity"
          ],
          "schema:name": "Sample capacity",
          "schema:value": 240
        }
      ]
    },
    {
      "@id": "ex:component-chiller-lab42"
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "user manual",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Agilent 7900 ICP-MS User Manual",
        "schema:url": "https://www.agilent.com/cs/library/usermanuals/public/7900-icpms-manual.pdf",
        "schema:description": "Complete user and maintenance manual for the Agilent 7900 quadrupole ICP-MS system"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "calibration record",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "2025 Annual Calibration Report",
        "schema:url": "https://example.org/calibration/icpms-lab42-2025.pdf"
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:metadata-instrument-icpms-lab42",
    "@type": [
      "schema:DigitalDocument"
    ],
    "schema:dateModified": "2026-03-31",
    "schema:about": {
      "@id": "ex:instrument-icpms-lab42"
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
      "dcterms": "http://purl.org/dc/terms/",
      "wd": "https://www.wikidata.org/entity/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "wd": "https://www.wikidata.org/entity/",
      "ex": "https://example.org/"
    }
  ],
  "@id": "ex:instrument-icpms-lab42",
  "@type": [
    "schema:Product",
    "schema:Thing"
  ],
  "schema:additionalType": [
    {
      "@id": "wd:Q223767"
    }
  ],
  "schema:name": "ICP-MS System (Stable Isotope Geochemistry Lab)",
  "schema:description": "Inductively coupled plasma mass spectrometer for trace element and isotope ratio analysis of geological and environmental samples. Equipped with collision/reaction cell for polyatomic interference removal. Typical applications include REE patterns, U-Pb geochronology screening, and water quality trace metals.",
  "schema:alternateName": [
    "ICP-MS",
    "Lab 42 Quadrupole ICP-MS"
  ],
  "schema:identifier": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://doi.org"
      },
      "schema:value": "10.xxxx/instrument.icpms.lab42",
      "schema:url": "https://doi.org/10.xxxx/instrument.icpms.lab42"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "inventoryNumber",
      "schema:value": "GEOL-LAB42-ICPMS-003"
    }
  ],
  "schema:url": "https://example.org/facilities/lab42/icpms",
  "schema:manufacturer": {
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "Agilent Technologies",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03kbsn367",
      "schema:url": "https://ror.org/03kbsn367"
    }
  },
  "schema:model": {
    "@type": [
      "schema:ProductModel"
    ],
    "schema:name": "Agilent 7900 ICP-MS",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": "serialNumber",
      "schema:value": "JP19200456"
    }
  },
  "schema:category": [
    {
      "@type": [
        "schema:DefinedTerm"
      ],
      "schema:name": "Inductively Coupled Plasma Mass Spectrometry",
      "schema:termCode": "LAB21",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://vocab.nerc.ac.uk/collection/L05/current/"
        },
        "schema:value": "LAB21",
        "schema:url": "https://vocab.nerc.ac.uk/collection/L05/current/LAB21/"
      },
      "schema:inDefinedTermSet": "https://vocab.nerc.ac.uk/collection/L05/current/"
    }
  ],
  "schema:owner": {
    "@id": "https://ror.org/03m2x1q45",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://ror.org"
      },
      "schema:value": "03m2x1q45",
      "schema:url": "https://ror.org/03m2x1q45"
    }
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
        "schema:name": "Laboratory Manager",
        "schema:inDefinedTermSet": "https://credit.niso.org/",
        "schema:termCode": "resources"
      },
      "schema:contributor": {
        "@id": "https://orcid.org/0000-0001-9876-5432",
        "@type": [
          "schema:Person"
        ],
        "schema:name": "Park, Soo-Jin",
        "schema:identifier": {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": {
            "@id": "https://orcid.org"
          },
          "schema:value": "0000-0001-9876-5432",
          "schema:url": "https://orcid.org/0000-0001-9876-5432"
        },
        "schema:contactPoint": {
          "@type": [
            "schema:ContactPoint"
          ],
          "schema:email": "spark@arizona.edu"
        }
      }
    }
  ],
  "schema:additionalProperty": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "detectionLimit"
      ],
      "schema:name": "Detection limit (most elements)",
      "schema:value": "sub-ppt",
      "schema:unitText": "parts per trillion"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": [
        "massRange"
      ],
      "schema:name": "Mass range",
      "schema:value": "2-260",
      "schema:unitText": "amu"
    }
  ],
  "schema:validFrom": "2019-06-01",
  "schema:validThrough": "2026-01-15",
  "schema:hasPart": [
    {
      "@type": [
        "schema:Thing"
      ],
      "@id": "ex:component-autosampler-lab42",
      "schema:name": "Autosampler for ICP-MS",
      "schema:description": "Automated sample introduction system with 240-position sample tray and integrated rinse station",
      "schema:alternateName": [
        "ASX-560 Autosampler"
      ],
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": "serialNumber",
        "schema:value": "ASX-2019-0789"
      },
      "schema:additionalType": [
        {
          "@id": "wd:Q16653419"
        }
      ],
      "schema:manufacturer": {
        "@type": [
          "schema:Organization"
        ],
        "schema:name": "Agilent Technologies"
      },
      "schema:model": {
        "@type": [
          "schema:ProductModel"
        ],
        "schema:name": "ASX-560"
      },
      "schema:additionalProperty": [
        {
          "@type": [
            "schema:PropertyValue"
          ],
          "schema:propertyID": [
            "capacity"
          ],
          "schema:name": "Sample capacity",
          "schema:value": 240
        }
      ]
    },
    {
      "@id": "ex:component-chiller-lab42"
    }
  ],
  "schema:relatedLink": [
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "user manual",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "Agilent 7900 ICP-MS User Manual",
        "schema:url": "https://www.agilent.com/cs/library/usermanuals/public/7900-icpms-manual.pdf",
        "schema:description": "Complete user and maintenance manual for the Agilent 7900 quadrupole ICP-MS system"
      }
    },
    {
      "@type": [
        "schema:LinkRole"
      ],
      "schema:linkRelationship": "calibration record",
      "schema:target": {
        "@type": [
          "schema:EntryPoint"
        ],
        "schema:name": "2025 Annual Calibration Report",
        "schema:url": "https://example.org/calibration/icpms-lab42-2025.pdf"
      }
    }
  ],
  "schema:subjectOf": {
    "@id": "ex:metadata-instrument-icpms-lab42",
    "@type": [
      "schema:DigitalDocument"
    ],
    "schema:dateModified": "2026-03-31",
    "schema:about": {
      "@id": "ex:instrument-icpms-lab42"
    }
  }
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix wd: <https://www.wikidata.org/entity/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:component-autosampler-lab42 a schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Sample capacity" ;
            schema1:propertyID "capacity" ;
            schema1:value 240 ] ;
    schema1:additionalType wd:Q16653419 ;
    schema1:alternateName "ASX-560 Autosampler" ;
    schema1:description "Automated sample introduction system with 240-position sample tray and integrated rinse station" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "serialNumber" ;
            schema1:value "ASX-2019-0789" ] ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:name "Agilent Technologies" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:name "ASX-560" ] ;
    schema1:name "Autosampler for ICP-MS" .

ex:instrument-icpms-lab42 a schema1:Product,
        schema1:Thing ;
    schema1:additionalProperty [ a schema1:PropertyValue ;
            schema1:name "Detection limit (most elements)" ;
            schema1:propertyID "detectionLimit" ;
            schema1:unitText "parts per trillion" ;
            schema1:value "sub-ppt" ],
        [ a schema1:PropertyValue ;
            schema1:name "Mass range" ;
            schema1:propertyID "massRange" ;
            schema1:unitText "amu" ;
            schema1:value "2-260" ] ;
    schema1:additionalType wd:Q223767 ;
    schema1:alternateName "ICP-MS",
        "Lab 42 Quadrupole ICP-MS" ;
    schema1:category [ a schema1:DefinedTerm ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://vocab.nerc.ac.uk/collection/L05/current/> ;
                    schema1:url "https://vocab.nerc.ac.uk/collection/L05/current/LAB21/" ;
                    schema1:value "LAB21" ] ;
            schema1:inDefinedTermSet "https://vocab.nerc.ac.uk/collection/L05/current/" ;
            schema1:name "Inductively Coupled Plasma Mass Spectrometry" ;
            schema1:termCode "LAB21" ] ;
    schema1:contributor [ a schema1:Role ;
            schema1:contributor <https://orcid.org/0000-0001-9876-5432> ;
            schema1:roleName [ a schema1:DefinedTerm ;
                    schema1:inDefinedTermSet "https://credit.niso.org/" ;
                    schema1:name "Laboratory Manager" ;
                    schema1:termCode "resources" ] ] ;
    schema1:description "Inductively coupled plasma mass spectrometer for trace element and isotope ratio analysis of geological and environmental samples. Equipped with collision/reaction cell for polyatomic interference removal. Typical applications include REE patterns, U-Pb geochronology screening, and water quality trace metals." ;
    schema1:hasPart ex:component-autosampler-lab42,
        ex:component-chiller-lab42 ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID "inventoryNumber" ;
            schema1:value "GEOL-LAB42-ICPMS-003" ],
        [ a schema1:PropertyValue ;
            schema1:propertyID <https://doi.org> ;
            schema1:url "https://doi.org/10.xxxx/instrument.icpms.lab42" ;
            schema1:value "10.xxxx/instrument.icpms.lab42" ] ;
    schema1:manufacturer [ a schema1:Organization ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://ror.org> ;
                    schema1:url "https://ror.org/03kbsn367" ;
                    schema1:value "03kbsn367" ] ;
            schema1:name "Agilent Technologies" ] ;
    schema1:model [ a schema1:ProductModel ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID "serialNumber" ;
                    schema1:value "JP19200456" ] ;
            schema1:name "Agilent 7900 ICP-MS" ] ;
    schema1:name "ICP-MS System (Stable Isotope Geochemistry Lab)" ;
    schema1:owner <https://ror.org/03m2x1q45> ;
    schema1:relatedLink [ a schema1:LinkRole ;
            schema1:linkRelationship "calibration record" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:name "2025 Annual Calibration Report" ;
                    schema1:url "https://example.org/calibration/icpms-lab42-2025.pdf" ] ],
        [ a schema1:LinkRole ;
            schema1:linkRelationship "user manual" ;
            schema1:target [ a schema1:EntryPoint ;
                    schema1:description "Complete user and maintenance manual for the Agilent 7900 quadrupole ICP-MS system" ;
                    schema1:name "Agilent 7900 ICP-MS User Manual" ;
                    schema1:url "https://www.agilent.com/cs/library/usermanuals/public/7900-icpms-manual.pdf" ] ] ;
    schema1:subjectOf ex:metadata-instrument-icpms-lab42 ;
    schema1:url "https://example.org/facilities/lab42/icpms" ;
    schema1:validFrom "2019-06-01" ;
    schema1:validThrough "2026-01-15" .

ex:metadata-instrument-icpms-lab42 a schema1:DigitalDocument ;
    schema1:about ex:instrument-icpms-lab42 ;
    schema1:dateModified "2026-03-31" .

<https://orcid.org/0000-0001-9876-5432> a schema1:Person ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "spark@arizona.edu" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-9876-5432" ;
            schema1:value "0000-0001-9876-5432" ] ;
    schema1:name "Park, Soo-Jin" .

<https://ror.org/03m2x1q45> a schema1:Organization ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://ror.org> ;
            schema1:url "https://ror.org/03m2x1q45" ;
            schema1:value "03m2x1q45" ] ;
    schema1:name "University of Arizona" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Instrument Description
description: Schema for describing laboratory instruments and instrument systems.
  Supports ownership, manufacturer, model, commissioning dates, hierarchical sub-components
  via schema:hasPart, and domain-specific typing. Instruments may be standalone devices
  or complex systems with sub-components.
type: object
properties:
  '@context':
    type: object
    description: JSON-LD context declaring namespace prefixes.
    properties:
      schema:
        const: http://schema.org/
      dcterms:
        const: http://purl.org/dc/terms/
    required:
    - schema
  '@id':
    type: string
    description: Persistent identifier URI for this instrument metadata record.
  '@type':
    type: array
    items:
      type: string
    minItems: 1
    description: Must include schema:Product. schema:Thing is allowed but no longer
      required -- Product is a subclass of Thing, so it adds nothing. May include
      additional types.
    contains:
      const: schema:Product
  schema:additionalType:
    description: Domain-specific type classifications. Should include a scientific
      instrument type URI (e.g. wd:Q3099911 for Wikidata scientific instrument).
    type: array
    items:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
    minItems: 1
    x-jsonld-id: http://schema.org/additionalType
  schema:name:
    type: string
    minLength: 3
    description: Human-readable name for this instrument.
    x-jsonld-id: http://schema.org/name
  schema:description:
    type: string
    description: Text description of this instrument, its purpose, and capabilities.
    x-jsonld-id: http://schema.org/description
  schema:alternateName:
    description: Alternate name(s), e.g. specific make/model designation, common abbreviation.
    type: array
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://schema.org/alternateName
  schema:identifier:
    description: Formal identifier(s) for this instrument. Use PropertyValue for structured
      identifiers (e.g. PIDINST, serial number, inventory number).
    type: array
    items:
      anyOf:
      - type: string
      - $ref: '#/$defs/Identifier'
    x-jsonld-id: http://schema.org/identifier
  schema:url:
    type: string
    format: uri
    description: Landing page URL for this instrument.
    x-jsonld-id: http://schema.org/url
  schema:manufacturer:
    description: Organization that manufactured this instrument.
    $ref: '#/$defs/Organization'
    x-jsonld-id: http://schema.org/manufacturer
  schema:model:
    type: object
    description: Product model information for this instrument.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:ProductModel
        minItems: 1
      schema:name:
        type: string
        description: Model name or number.
        x-jsonld-id: http://schema.org/name
      schema:identifier:
        description: Model identifier.
        anyOf:
        - type: string
        - $ref: '#/$defs/Identifier'
        x-jsonld-id: http://schema.org/identifier
    required:
    - '@type'
    - schema:name
    x-jsonld-id: http://schema.org/model
  schema:category:
    description: Instrument type classification(s) from a controlled vocabulary, each
      a string, an @id reference, a schema:DefinedTerm or an inline skos:Concept (DefinedTerm
      only until 2026-12-14).
    type: array
    items:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
    x-jsonld-id: http://schema.org/category
  schema:owner:
    description: Organization that owns this instrument.
    $ref: '#/$defs/Organization'
    x-jsonld-id: http://schema.org/owner
  schema:contributor:
    description: Agents associated with this instrument in specific roles (e.g. operator,
      custodian, principal investigator). Use schema:owner for the owning organization.
    type: array
    items:
      $ref: '#/$defs/AgentInRole'
    x-jsonld-id: http://schema.org/contributor
  schema:additionalProperty:
    type: array
    description: Instrument-specific properties (measured variables, detection limits,
      calibration information, operating parameters, etc.). On a procedure / plan
      instrument (e.g. an instrument named directly on an ada:TAPPDefinition) these
      are schema:PropertyValueSpecification parameter templates (an overridable default);
      on an analysis-event instrument (an activity's schema:instrument) they are schema:PropertyValue
      concrete values. The JSON Schema accepts both; a profile SHACL rule pins which
      form applies in which context.
    items:
      anyOf:
      - $ref: '#/$defs/AdditionalProperty'
      - $ref: '#/$defs/AdditionalPropertySpecification'
    x-jsonld-id: http://schema.org/additionalProperty
  schema:validFrom:
    type: string
    description: Date the instrument was commissioned (ISO 8601).
    x-jsonld-id: http://schema.org/validFrom
  schema:validThrough:
    type: string
    description: Date the instrument was decommissioned (ISO 8601). Absent if still
      operational.
    x-jsonld-id: http://schema.org/validThrough
  schema:hasPart:
    type: array
    description: Sub-components of this instrument system. Each item is either an
      inline instrument description or an @id reference.
    items:
      anyOf:
      - $ref: '#/$defs/InstrumentComponent'
      - description: Reference to a sub-component defined elsewhere.
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://schema.org/hasPart
  schema:relatedLink:
    type: array
    description: Links to related resources (manuals, datasheets, calibration records,
      related instruments), each naming how the target relates to the instrument.
      Uses the same linkRole block as cdifCore; before 2026-09-23 this property was
      a labeled link here and a LinkRole there.
    items:
      $ref: '#/$defs/LinkRole'
    x-jsonld-id: http://schema.org/relatedLink
  schema:subjectOf:
    description: Catalog record metadata-about-metadata for this instrument description.
    type: object
    properties:
      '@id':
        type: string
      '@type':
        type: array
        items:
          type: string
      schema:dateModified:
        type: string
        description: Date this metadata record was last modified (ISO 8601; YYYY,
          YYYY-MM, YYYY-MM-DD, or a date-time such as 2024-05-17T13:45:00Z).
        pattern: ^[0-9]{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12][0-9]|3[01])(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9](\.[0-9]+)?)?(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])?)?)?)?$
        x-jsonld-id: http://schema.org/dateModified
      schema:about:
        description: Reference back to the instrument @id.
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/about
      dcterms:conformsTo:
        description: Schema or profile this metadata record conforms to.
        type: array
        items:
          anyOf:
          - type: string
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    required:
    - '@type'
    x-jsonld-id: http://schema.org/subjectOf
required:
- '@type'
- schema:name
$defs:
  Identifier:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
  Organization:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml
  Person:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/person/schema.yaml
  AgentInRole:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/schema.yaml
  AdditionalProperty:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/additionalProperty/schema.yaml
  AdditionalPropertySpecification:
    type: object
    title: additionalProperty PropertyValueSpecification
    description: 'A parameter specification (an overridable default) declared on a
      procedure / plan instrument, typed schema:PropertyValueSpecification; the default
      sits in schema:defaultValue. Contrast with AdditionalProperty (schema:PropertyValue),
      the concrete-value form carried by an analysis-event instrument.

      Until 2026-10-09 this declared only ''@type'' and schema:name, so the description
      named schema:defaultValue as the point of the shape while the schema did not
      declare it. The object is open, so nothing failed -- 203 entries in geochemBuildingBlocks
      carried a default that no schema described, and a placement path ending in schema:defaultValue
      could not be told from a misspelling.

      A domain profile adds its own keys here (geochemBuildingBlocks carries ada:dataType
      and ada:fieldScope on every one of these entries). Those stay out of this block:
      it is a generic schema.org shape with several consumers, and only the schema.org
      properties are its to declare.'
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:PropertyValueSpecification
        minItems: 1
      schema:name:
        description: Human-readable label for the parameter.
        type: string
        x-jsonld-id: http://schema.org/name
      schema:valueName:
        description: Machine-readable name for the parameter, for serialization and
          for binding a form control to it.
        type: string
        x-jsonld-id: http://schema.org/valueName
      schema:defaultValue:
        description: 'The overridable default this specification carries -- the value
          that applies unless the analysis overrides it. Left untyped: a default may
          be a string, a number or a boolean, and which one is a property of the parameter
          rather than of this shape.'
        x-jsonld-id: http://schema.org/defaultValue
      schema:value:
        description: 'A value fixed by the procedure, where the parameter is NOT overridable.
          Both keys are declared because both occur: measured across the geochemBuildingBlocks
          corpus on 2026-10-09, of 369 PropertyValueSpecification entries under schema:instrument,
          203 carry schema:defaultValue and 166 carry schema:value. A specification
          that pins a value rather than defaulting one is still a specification.'
        x-jsonld-id: http://schema.org/value
      schema:description:
        description: Guidance text for the parameter, e.g. shown beside a form control.
        type: string
        x-jsonld-id: http://schema.org/description
      '@id':
        description: Identifier for this specification, so a recorded value elsewhere
          can reference the parameter it instantiates.
        type: string
    required:
    - '@type'
    - schema:name
  Reference:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
  LinkRole:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/linkRole/schema.yaml
  InstrumentComponent:
    type: object
    description: A sub-component of an instrument system (for example a sensor, or
      a sensing element within a sensor). Uses the same structure as the parent instrument
      and may itself carry schema:hasPart, so component hierarchies nest to any depth
      (instrument > sensor > sensing element ...).
    properties:
      '@type':
        type: array
        items:
          type: string
        minItems: 1
        description: Must include schema:Product (as the parent instrument does) or
          schema:Thing (accepted for existing components).
        anyOf:
        - contains:
            const: schema:Product
        - contains:
            const: schema:Thing
      '@id':
        type: string
      schema:name:
        type: string
        minLength: 3
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        x-jsonld-id: http://schema.org/description
      schema:alternateName:
        type: array
        items:
          type: string
        x-jsonld-id: http://schema.org/alternateName
      schema:identifier:
        anyOf:
        - type: string
        - $ref: '#/$defs/Identifier'
        x-jsonld-id: http://schema.org/identifier
      schema:additionalType:
        description: Component type classification.
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
        x-jsonld-id: http://schema.org/additionalType
      schema:additionalProperty:
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/AdditionalProperty'
          - $ref: '#/$defs/AdditionalPropertySpecification'
        x-jsonld-id: http://schema.org/additionalProperty
      schema:manufacturer:
        $ref: '#/$defs/Organization'
        x-jsonld-id: http://schema.org/manufacturer
      schema:model:
        type: object
        properties:
          '@type':
            type: array
            items:
              anyOf:
              - type: string
              - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
            contains:
              const: schema:ProductModel
            minItems: 1
          schema:name:
            type: string
            x-jsonld-id: http://schema.org/name
          schema:identifier:
            anyOf:
            - type: string
            - $ref: '#/$defs/Identifier'
            x-jsonld-id: http://schema.org/identifier
        required:
        - '@type'
        x-jsonld-id: http://schema.org/model
      schema:hasPart:
        type: array
        description: Nested sub-components, for example the sensing elements within
          a sensor. Each item is an InstrumentComponent or an @id reference, so component
          hierarchies nest to any depth (instrument > sensor > sensing element ...).
        items:
          anyOf:
          - $ref: '#/$defs/InstrumentComponent'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/hasPart
    required:
    - '@type'
    - schema:name
x-jsonld-prefixes:
  schema: http://schema.org/
  wd: https://www.wikidata.org/entity/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.instrument
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-14'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "wd": "https://www.wikidata.org/entity/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/instrument/context.jsonld)

## Sources

* [schema.org Product](https://schema.org/Product)
* [schema.org instrument property](https://schema.org/instrument)
* [PIDINST - Persistent Identification of Instruments](https://doi.org/10.15497/RDA00070)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/instrument`

