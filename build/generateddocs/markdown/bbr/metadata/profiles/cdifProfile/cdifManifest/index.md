
# CDIF Manifest (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifManifest` *v0.1*

Profile module for packages: the resources that make up a dataset and where to retrieve each of them. Declares schema:hasPart in the two places a package needs it -- on the schema:Dataset, for parts that are independently accessible at their own addresses (resourcePartArray / resourcePartItem), and on a schema:distribution item, for component files inside a bundle that have no address of their own (archivePartArray / archivePartItem). Note that schema:hasPart carries a different meaning on schema:instrument (sub-components of an instrument system) and on a bioschemas ComputationalWorkflow; the object it sits on is what disambiguates them. Both part shapes here carry schema:about, so a part that describes another -- a codebook, a data dictionary, a metadata sidecar -- can say which one. Requires that the metadata record declare conformance to https://w3id.org/cdif/manifest/2.0, and requires schema:hasPart on any distribution positively typed with schema:Collection in @type (alongside schema:DataDownload). (Merged from the previous cdifArchive building block, which only published the archive $defs.)

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## CDIF Manifest

Profile module for **packages**: the resources that make up a dataset, and where to retrieve each
of them. Marks the catalog record as conformant to `https://w3id.org/cdif/manifest/2.0`.

It declares `schema:hasPart` in the two places a package needs it:

- **On the Dataset** — for parts that are independently accessible at their own addresses.
- **On a `schema:distribution` item** — for component files inside an archive (ZIP, etc.) that
  have no address of their own.

Both part shapes carry `schema:about`, so a part that describes another — a codebook, a data
dictionary, a metadata sidecar — can say which one it describes.

`schema:hasPart` belongs to this profile alone. CDIF Core does not declare or check it, on the
dataset or on a distribution, so a record that carries parts without using this profile is not
invalid under CDIF Core: Core does not read the parts.

Carrying `schema:hasPart` in either place is what marks a record as using this profile (the
presence rule in `conformance.json`). A conformance test is to test such a record against this
profile, and the record must declare `https://w3id.org/cdif/manifest/2.0`
(`CDIFManifestConformsToShape`).

### Dataset-level parts

A dataset with direct `schema:hasPart` is a collection: its `@type` includes `schema:Collection`
as well as `schema:Dataset`. A part with parts of its own is typed `schema:Collection` too.

Each part is either an `@id` reference or an inline description with an `@type` that is a
schema.org `CreativeWork` or one of its subclasses. Every inline part must be reachable:

| part | required |
|---|---|
| `schema:Dataset` | `@id`, `@type`, `schema:name`, `schema:identifier`, `schema:license` or `schema:conditionsOfAccess`, and `schema:distribution` or `schema:url` |
| anything else | `@type`, and `schema:url` or `schema:distribution`; `schema:contentUrl` serves on a part typed `schema:DataDownload` |

A `WebAPI` distribution needs `schema:serviceType`, `schema:termsOfService` and a
`schema:potentialAction` with a name and a target. A member dataset needs no catalog record and no
`schema:dateModified`; SHACL recommends a description, creator and keywords for it.

### What it does *not* add

This module **adds no new `schema:distribution` branch.** The base
`schema:distribution` `anyOf [DataDownload, WebAPI]` is contributed by
[cdifCore](../cdifCore/) and is preserved as-is; this module only adds property constraints on top
of it. The previous `cdifProfile/cdifArchive` building block, which held only the `$defs` for
`ArchivePart`, was **merged into this module** — everything now lives here, and there is no
separate archive BB to reference.

### Note on the two `hasPart` positions

The distinction above is load-bearing beyond documentation. `schema:hasPart` carries several
meanings across CDIF, and a SHACL shape selected by `schema:Dataset` will otherwise reach the
component files listed inside an archive distribution and demand an identifier, a licence and a
landing page of each — metadata that cannot exist for a file nobody can fetch separately. A member
dataset of a collection *is* an independently documented resource; a component inside a ZIP is not.

## Examples

### Minimal CDIF Manifest
Bare schema:Dataset with one archive distribution exercising
cdifArchive at the smallest valid shape.
#### json
```json
{
  "@context": {
    "dcat": "http://www.w3.org/ns/dcat#",
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "ex": "https://example.org/"
  },
  "@type": ["schema:Dataset"],
  "@id": "ex:dataset/minimal-archived",
  "schema:name": "Minimal archived dataset",
  "schema:subjectOf": {
    "@id": "ex:metadata/minimal-archived",
    "@type": ["schema:Dataset"],
    "schema:additionalType": [{"@id": "dcat:CatalogRecord"}],
    "schema:about": {"@id": "ex:dataset/minimal-archived"},
    "dcterms:conformsTo": [
      { "@id": "https://w3id.org/cdif/manifest/2.0" }
    ]
  },
  "schema:distribution": [
    {
      "@type": ["schema:DataDownload", "schema:Collection"],
      "schema:name": "Bundle",
      "schema:contentUrl": "https://example.org/data/bundle.zip",
      "schema:encodingFormat": ["application/zip"],
      "schema:hasPart": [
        {
          "@id": "#part-1",
          "@type": ["schema:MediaObject"],
          "schema:name": "data.csv",
          "schema:encodingFormat": ["text/csv"]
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
      "dcterms": "http://purl.org/dc/terms/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/context.jsonld",
    {
      "dcat": "http://www.w3.org/ns/dcat#",
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "schema:Dataset"
  ],
  "@id": "ex:dataset/minimal-archived",
  "schema:name": "Minimal archived dataset",
  "schema:subjectOf": {
    "@id": "ex:metadata/minimal-archived",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:dataset/minimal-archived"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/manifest/2.0"
      }
    ]
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "schema:Collection"
      ],
      "schema:name": "Bundle",
      "schema:contentUrl": "https://example.org/data/bundle.zip",
      "schema:encodingFormat": [
        "application/zip"
      ],
      "schema:hasPart": [
        {
          "@id": "#part-1",
          "@type": [
            "schema:MediaObject"
          ],
          "schema:name": "data.csv",
          "schema:encodingFormat": [
            "text/csv"
          ]
        }
      ]
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<file:///github/workspace/#part-1> a schema1:MediaObject ;
    schema1:encodingFormat "text/csv" ;
    schema1:name "data.csv" .

<https://example.org/dataset/minimal-archived> a schema1:Dataset ;
    schema1:distribution [ a schema1:Collection,
                schema1:DataDownload ;
            schema1:contentUrl "https://example.org/data/bundle.zip" ;
            schema1:encodingFormat "application/zip" ;
            schema1:hasPart <file:///github/workspace/#part-1> ;
            schema1:name "Bundle" ] ;
    schema1:name "Minimal archived dataset" ;
    schema1:subjectOf <https://example.org/metadata/minimal-archived> .

<https://example.org/metadata/minimal-archived> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/manifest/2.0> ;
    schema1:about <https://example.org/dataset/minimal-archived> ;
    schema1:additionalType dcat:CatalogRecord .


```


### Complete CDIF Manifest
Geochemistry-package Dataset with full schema:subjectOf CatalogRecord,
SPDX checksum on the archive distribution, and a full hasPart manifest.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "spdx": "http://spdx.org/rdf/terms#",
    "ex": "https://example.org/"
  },
  "@id": "ex:dataset_archive_001",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Geochemical Analysis Results Package",
  "schema:identifier": "https://doi.org/10.1234/geochem-archive-2025",
  "schema:url": "https://example.org/datasets/geochem-archive-2025",
  "schema:dateModified": "2025-08-01",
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
    "@id": "ex:metadata_archive_001",
    "schema:about": {
      "@id": "ex:dataset_archive_001"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/manifest/2.0"
      }
    ]
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "schema:Collection"
      ],
      "schema:name": "Geochemistry results archive",
      "schema:contentUrl": "https://example.org/downloads/geochem-results-2025.zip",
      "schema:encodingFormat": [
        "application/zip"
      ],
      "dcterms:conformsTo": [
        {
          "@id": "https://w3id.org/cdif/manifest/2.0"
        }
      ],
      "schema:hasPart": [
        {
          "@id": "#data-csv",
          "@type": [
            "schema:MediaObject"
          ],
          "schema:name": "results.csv",
          "schema:description": "Tabular geochemical analysis results",
          "schema:encodingFormat": [
            "text/csv"
          ],
          "schema:contentSize": "245000",
          "spdx:checksum": {
            "@type": [
              "spdx:Checksum"
            ],
            "spdx:algorithm": "sha256",
            "spdx:checksumValue": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2"
          }
        },
        {
          "@id": "#metadata-json",
          "@type": [
            "schema:MediaObject"
          ],
          "schema:name": "metadata.json",
          "schema:description": "Metadata sidecar for the results file",
          "schema:encodingFormat": [
            "application/json"
          ],
          "schema:about": [
            {
              "@id": "#data-csv"
            }
          ]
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
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "spdx": "http://spdx.org/rdf/terms#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "spdx": "http://spdx.org/rdf/terms#",
      "ex": "https://example.org/"
    }
  ],
  "@id": "ex:dataset_archive_001",
  "@type": [
    "schema:Dataset"
  ],
  "schema:name": "Geochemical Analysis Results Package",
  "schema:identifier": "https://doi.org/10.1234/geochem-archive-2025",
  "schema:url": "https://example.org/datasets/geochem-archive-2025",
  "schema:dateModified": "2025-08-01",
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
    "@id": "ex:metadata_archive_001",
    "schema:about": {
      "@id": "ex:dataset_archive_001"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/manifest/2.0"
      }
    ]
  },
  "schema:distribution": [
    {
      "@type": [
        "schema:DataDownload",
        "schema:Collection"
      ],
      "schema:name": "Geochemistry results archive",
      "schema:contentUrl": "https://example.org/downloads/geochem-results-2025.zip",
      "schema:encodingFormat": [
        "application/zip"
      ],
      "dcterms:conformsTo": [
        {
          "@id": "https://w3id.org/cdif/manifest/2.0"
        }
      ],
      "schema:hasPart": [
        {
          "@id": "#data-csv",
          "@type": [
            "schema:MediaObject"
          ],
          "schema:name": "results.csv",
          "schema:description": "Tabular geochemical analysis results",
          "schema:encodingFormat": [
            "text/csv"
          ],
          "schema:contentSize": "245000",
          "spdx:checksum": {
            "@type": [
              "spdx:Checksum"
            ],
            "spdx:algorithm": "sha256",
            "spdx:checksumValue": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2"
          }
        },
        {
          "@id": "#metadata-json",
          "@type": [
            "schema:MediaObject"
          ],
          "schema:name": "metadata.json",
          "schema:description": "Metadata sidecar for the results file",
          "schema:encodingFormat": [
            "application/json"
          ],
          "schema:about": [
            {
              "@id": "#data-csv"
            }
          ]
        }
      ]
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix spdx: <http://spdx.org/rdf/terms#> .

<file:///github/workspace/#metadata-json> a schema1:MediaObject ;
    schema1:about <file:///github/workspace/#data-csv> ;
    schema1:description "Metadata sidecar for the results file" ;
    schema1:encodingFormat "application/json" ;
    schema1:name "metadata.json" .

ex:dataset_archive_001 a schema1:Dataset ;
    schema1:dateModified "2025-08-01" ;
    schema1:distribution [ a schema1:Collection,
                schema1:DataDownload ;
            dcterms:conformsTo <https://w3id.org/cdif/manifest/2.0> ;
            schema1:contentUrl "https://example.org/downloads/geochem-results-2025.zip" ;
            schema1:encodingFormat "application/zip" ;
            schema1:hasPart <file:///github/workspace/#data-csv>,
                <file:///github/workspace/#metadata-json> ;
            schema1:name "Geochemistry results archive" ] ;
    schema1:identifier "https://doi.org/10.1234/geochem-archive-2025" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Geochemical Analysis Results Package" ;
    schema1:subjectOf ex:metadata_archive_001 ;
    schema1:url "https://example.org/datasets/geochem-archive-2025" .

ex:metadata_archive_001 a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/manifest/2.0> ;
    schema1:about ex:dataset_archive_001 ;
    schema1:additionalType dcat:CatalogRecord .

<file:///github/workspace/#data-csv> a schema1:MediaObject ;
    schema1:contentSize "245000" ;
    schema1:description "Tabular geochemical analysis results" ;
    schema1:encodingFormat "text/csv" ;
    schema1:name "results.csv" ;
    spdx:checksum [ a spdx:Checksum ;
            spdx:algorithm "sha256" ;
            spdx:checksumValue "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2" ] .


```


### Collection with independently accessible parts
A dataset typed schema:Collection with direct schema:hasPart members: Dataset
members (by URL and by web API), a codebook, a download, a nested collection
and an @id reference.
#### json
```json
{
  "@context": {
    "dcat": "http://www.w3.org/ns/dcat#",
    "schema": "http://schema.org/",
    "dcterms": "http://purl.org/dc/terms/",
    "ex": "https://example.org/"
  },
  "@type": ["schema:Dataset", "schema:Collection"],
  "@id": "ex:collection/river-survey",
  "schema:name": "River survey collection",
  "schema:subjectOf": {
    "@id": "ex:metadata/river-survey",
    "@type": ["schema:Dataset"],
    "schema:additionalType": [{"@id": "dcat:CatalogRecord"}],
    "schema:about": {"@id": "ex:collection/river-survey"},
    "dcterms:conformsTo": [
      { "@id": "https://w3id.org/cdif/manifest/2.0" }
    ]
  },
  "schema:hasPart": [
    {
      "@id": "ex:dataset/water-chemistry",
      "@type": ["schema:Dataset"],
      "schema:name": "Water chemistry measurements",
      "schema:identifier": "https://example.org/id/water-chemistry",
      "schema:license": ["https://creativecommons.org/licenses/by/4.0/"],
      "schema:url": "https://example.org/datasets/water-chemistry"
    },
    {
      "@id": "ex:dataset/discharge",
      "@type": ["schema:Dataset"],
      "schema:name": "River discharge time series",
      "schema:identifier": "https://example.org/id/discharge",
      "schema:conditionsOfAccess": ["Registration is required."],
      "schema:distribution": [
        {
          "@type": ["schema:WebAPI"],
          "schema:serviceType": ["OGC API - Features"],
          "schema:termsOfService": ["Registration is required."],
          "schema:potentialAction": [
            {
              "@type": ["schema:Action"],
              "schema:name": "Get discharge records",
              "schema:target": {
                "@type": ["schema:EntryPoint"],
                "schema:urlTemplate": "https://example.org/api/discharge/items"
              }
            }
          ]
        }
      ]
    },
    {
      "@id": "ex:doc/codebook",
      "@type": ["schema:CreativeWork"],
      "schema:name": "Codebook",
      "schema:url": "https://example.org/docs/codebook.pdf",
      "schema:about": [{ "@id": "ex:dataset/water-chemistry" }]
    },
    {
      "@id": "ex:file/site-map",
      "@type": ["schema:DataDownload"],
      "schema:name": "Site map",
      "schema:contentUrl": "https://example.org/files/site-map.png"
    },
    {
      "@id": "ex:collection/field-photos",
      "@type": ["schema:Collection"],
      "schema:name": "Field photographs",
      "schema:url": "https://example.org/photos",
      "schema:hasPart": [
        {
          "@id": "ex:image/station-1",
          "@type": ["schema:ImageObject"],
          "schema:name": "Station 1",
          "schema:url": "https://example.org/photos/station-1.jpg"
        }
      ]
    },
    { "@id": "https://example.org/datasets/rainfall" }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/context.jsonld",
    {
      "dcat": "http://www.w3.org/ns/dcat#",
      "schema": "http://schema.org/",
      "dcterms": "http://purl.org/dc/terms/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "schema:Dataset",
    "schema:Collection"
  ],
  "@id": "ex:collection/river-survey",
  "schema:name": "River survey collection",
  "schema:subjectOf": {
    "@id": "ex:metadata/river-survey",
    "@type": [
      "schema:Dataset"
    ],
    "schema:additionalType": [
      {
        "@id": "dcat:CatalogRecord"
      }
    ],
    "schema:about": {
      "@id": "ex:collection/river-survey"
    },
    "dcterms:conformsTo": [
      {
        "@id": "https://w3id.org/cdif/manifest/2.0"
      }
    ]
  },
  "schema:hasPart": [
    {
      "@id": "ex:dataset/water-chemistry",
      "@type": [
        "schema:Dataset"
      ],
      "schema:name": "Water chemistry measurements",
      "schema:identifier": "https://example.org/id/water-chemistry",
      "schema:license": [
        "https://creativecommons.org/licenses/by/4.0/"
      ],
      "schema:url": "https://example.org/datasets/water-chemistry"
    },
    {
      "@id": "ex:dataset/discharge",
      "@type": [
        "schema:Dataset"
      ],
      "schema:name": "River discharge time series",
      "schema:identifier": "https://example.org/id/discharge",
      "schema:conditionsOfAccess": [
        "Registration is required."
      ],
      "schema:distribution": [
        {
          "@type": [
            "schema:WebAPI"
          ],
          "schema:serviceType": [
            "OGC API - Features"
          ],
          "schema:termsOfService": [
            "Registration is required."
          ],
          "schema:potentialAction": [
            {
              "@type": [
                "schema:Action"
              ],
              "schema:name": "Get discharge records",
              "schema:target": {
                "@type": [
                  "schema:EntryPoint"
                ],
                "schema:urlTemplate": "https://example.org/api/discharge/items"
              }
            }
          ]
        }
      ]
    },
    {
      "@id": "ex:doc/codebook",
      "@type": [
        "schema:CreativeWork"
      ],
      "schema:name": "Codebook",
      "schema:url": "https://example.org/docs/codebook.pdf",
      "schema:about": [
        {
          "@id": "ex:dataset/water-chemistry"
        }
      ]
    },
    {
      "@id": "ex:file/site-map",
      "@type": [
        "schema:DataDownload"
      ],
      "schema:name": "Site map",
      "schema:contentUrl": "https://example.org/files/site-map.png"
    },
    {
      "@id": "ex:collection/field-photos",
      "@type": [
        "schema:Collection"
      ],
      "schema:name": "Field photographs",
      "schema:url": "https://example.org/photos",
      "schema:hasPart": [
        {
          "@id": "ex:image/station-1",
          "@type": [
            "schema:ImageObject"
          ],
          "schema:name": "Station 1",
          "schema:url": "https://example.org/photos/station-1.jpg"
        }
      ]
    },
    {
      "@id": "https://example.org/datasets/rainfall"
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/collection/field-photos> a schema1:Collection ;
    schema1:hasPart <https://example.org/image/station-1> ;
    schema1:name "Field photographs" ;
    schema1:url "https://example.org/photos" .

<https://example.org/collection/river-survey> a schema1:Collection,
        schema1:Dataset ;
    schema1:hasPart <https://example.org/collection/field-photos>,
        <https://example.org/dataset/discharge>,
        <https://example.org/dataset/water-chemistry>,
        <https://example.org/datasets/rainfall>,
        <https://example.org/doc/codebook>,
        <https://example.org/file/site-map> ;
    schema1:name "River survey collection" ;
    schema1:subjectOf <https://example.org/metadata/river-survey> .

<https://example.org/dataset/discharge> a schema1:Dataset ;
    schema1:conditionsOfAccess "Registration is required." ;
    schema1:distribution [ a schema1:WebAPI ;
            schema1:potentialAction [ a schema1:Action ;
                    schema1:name "Get discharge records" ;
                    schema1:target [ a schema1:EntryPoint ;
                            schema1:urlTemplate "https://example.org/api/discharge/items" ] ] ;
            schema1:serviceType "OGC API - Features" ;
            schema1:termsOfService "Registration is required." ] ;
    schema1:identifier "https://example.org/id/discharge" ;
    schema1:name "River discharge time series" .

<https://example.org/doc/codebook> a schema1:CreativeWork ;
    schema1:about <https://example.org/dataset/water-chemistry> ;
    schema1:name "Codebook" ;
    schema1:url "https://example.org/docs/codebook.pdf" .

<https://example.org/file/site-map> a schema1:DataDownload ;
    schema1:contentUrl "https://example.org/files/site-map.png" ;
    schema1:name "Site map" .

<https://example.org/image/station-1> a schema1:ImageObject ;
    schema1:name "Station 1" ;
    schema1:url "https://example.org/photos/station-1.jpg" .

<https://example.org/metadata/river-survey> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/manifest/2.0> ;
    schema1:about <https://example.org/collection/river-survey> ;
    schema1:additionalType dcat:CatalogRecord .

<https://example.org/dataset/water-chemistry> a schema1:Dataset ;
    schema1:identifier "https://example.org/id/water-chemistry" ;
    schema1:license "https://creativecommons.org/licenses/by/4.0/" ;
    schema1:name "Water chemistry measurements" ;
    schema1:url "https://example.org/datasets/water-chemistry" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Manifest
description: "Profile module for packages: the resources that make up a dataset and
  where to retrieve each of them. Marks the catalog record as conformant to the CDIF
  manifest spec (https://w3id.org/cdif/manifest/2.0) and declares schema:hasPart in
  the two places a package needs it \u2014 on the Dataset, for parts that are independently
  accessible at their own addresses, and on a schema:distribution item, for component
  files inside an archive (ZIP, etc.) that have no address of their own. Both part
  shapes carry schema:about, so a part that describes another \u2014 a codebook, a
  data dictionary, a metadata sidecar \u2014 can say which one. The base schema:distribution
  anyOf [DataDownload, WebAPI] contributed by cdifCore is preserved \u2014 this BB
  only adds property constraints, no new anyOf branch. (Merged from the previous cdifProfile/cdifArchive
  BB, which held only the $defs for ArchivePart; everything now lives here.)"
type: object
properties:
  '@context':
    description: JSON-LD context declaring the namespace prefixes used in the record.
      Where it is an object, each shared prefix it declares must be bound to the IRI
      in the normative CDIF context, context/cdif-context-2.0.jsonld. This module
      does not require the object form; cdifCore, which every dataset composite includes,
      does.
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
        const: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
      cdif:
        const: https://w3id.org/cdif/
      wd:
        const: https://www.wikidata.org/entity/
  schema:subjectOf:
    required:
    - dcterms:conformsTo
    properties:
      dcterms:conformsTo:
        type: array
        items:
          description: uri for specifications that this metadata record conforms to
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        minItems: 1
        contains:
          type: object
          required:
          - '@id'
          additionalProperties: false
          properties:
            '@id':
              const: https://w3id.org/cdif/manifest/2.0
  schema:hasPart:
    $ref: '#/$defs/resourcePartArray'
    description: Component resources of a package whose parts are independently accessible,
      each with its own distribution. Parts may differ in content type, format and
      data structure. For component files inside an archive, which have no address
      of their own, use schema:hasPart on the distribution instead.
  schema:distribution:
    type: array
    items:
      allOf:
      - properties:
          schema:hasPart:
            $ref: '#/$defs/archivePartArray'
            description: For bundle/archive distributions (positively typed with schema:Collection
              in @type), describes the component files. Each component is typed as
              schema:MediaObject and may include CDIF data description extensions
              (cdifTabularData, cdifDataCube) to describe its internal structure.
      - if:
          properties:
            '@type':
              type: array
              contains:
                const: schema:Collection
          required:
          - '@type'
        then:
          required:
          - schema:hasPart
required:
- schema:subjectOf
if:
  required:
  - schema:hasPart
then:
  required:
  - '@type'
  properties:
    '@type':
      type: array
      contains:
        const: schema:Collection
$defs:
  Person:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/person/schema.yaml
  Organization:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml
  Identifier:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
  Reference:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/labeledLink/schema.yaml
  DataDownload:
    allOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/dataDownload/schema.yaml
    - if:
        required:
        - '@type'
        properties:
          '@type':
            type: array
            contains:
              const: schema:Collection
      then:
        required:
        - schema:hasPart
  WebAPI:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/webAPI/schema.yaml
  resourcePartArray:
    type: array
    description: Array of the resources that make up a package. Each part is independently
      retrievable, so unlike an archive part it may carry its own schema:distribution
      and may be typed schema:DataDownload.
    items:
      anyOf:
      - description: a reference to a part described elsewhere
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      - $ref: '#/$defs/resourcePartItem'
  resourcePartItem:
    type: object
    description: 'One independently accessible member of a collection, described inline.
      Type it for what it is: schema:Dataset for data, schema:CreativeWork for a codebook,
      methods document or quality report, schema:MediaObject for a browse image. Every
      part must be reachable. A Dataset part also needs @id, schema:name, schema:identifier,
      schema:license or schema:conditionsOfAccess, and schema:distribution or schema:url;
      it needs no catalog record. Any other part needs schema:url or schema:distribution,
      or schema:contentUrl where it is itself a schema:DataDownload. A part with parts
      of its own is also typed schema:Collection. Parts under separate stewardship
      should carry their own schema:provider, schema:conditionsOfAccess and schema:dateModified,
      since those are what differ.'
    required:
    - '@type'
    properties:
      '@id':
        type: string
        description: Identifier for this part.
      '@type':
        type: array
        description: What kind of resource this part is. Must include schema:CreativeWork
          or one of its subclasses -- everything a package can contain is a creative
          work of some kind, and saying which one is what lets a consumer tell the
          data from the codebook from the browse image. Additional types beyond that
          are free, so domain vocabularies (ada:otherFileType and the like) sit alongside.
          Not constrained to schema:MediaObject as an archive part is, because a part
          with its own address may well be a Dataset or a DataDownload.
        items:
          type: string
        minItems: 1
        contains:
          type: string
          pattern: ^(schema:|http://schema\.org/)(CreativeWork|3DModel|APIReference|AboutPage|AdvertiserContentArticle|AmpStory|AnalysisNewsArticle|Answer|ArchiveComponent|Article|AskPublicNewsArticle|Atlas|AudioObject|AudioObjectSnapshot|Audiobook|BackgroundNewsArticle|Barcode|Blog|BlogPosting|Book|BookSeries|CategoryCodeSet|Certification|Chapter|CheckoutPage|Claim|ClaimReview|Clip|Code|Collection|CollectionPage|ComicCoverArt|ComicIssue|ComicSeries|ComicStory|Comment|CompleteDataFeed|ContactPage|Conversation|CorrectionComment|Course|CoverArt|CreativeWorkSeason|CreativeWorkSeries|Credential|CriticReview|DataCatalog|DataDownload|DataFeed|Dataset|DeclarationOfConformity|DefinedTermSet|Diet|DigitalDocument|DigitalProductPassport|DiscussionForumPosting|Drawing|EducationalOccupationalCredential|EmailMessage|EmployerReview|EnvironmentalProductDeclaration|Episode|ExercisePlan|FAQPage|Game|Guide|HealthTopicContent|HowTo|HowToDirection|HowToSection|HowToStep|HowToTip|HyperToc|HyperTocEntry|ImageGallery|ImageObject|ImageObjectSnapshot|ItemPage|LearningResource|Legislation|LegislationObject|LiveBlogPosting|Manuscript|Map|MathSolver|MediaGallery|MediaObject|MediaReview|MediaReviewItem|MedicalScholarlyArticle|MedicalWebPage|Menu|MenuSection|Message|MobileApplication|Movie|MovieClip|MovieSeries|MusicAlbum|MusicComposition|MusicPlaylist|MusicRecording|MusicRelease|MusicVideoObject|NewsArticle|Newspaper|NoteDigitalDocument|OperatingSystem|OpinionNewsArticle|Painting|Periodical|Photograph|Play|PodcastEpisode|PodcastSeason|PodcastSeries|Poster|PresentationDigitalDocument|ProductCollection|ProfilePage|PublicationIssue|PublicationVolume|QAPage|Question|Quiz|Quotation|RadioClip|RadioEpisode|RadioSeason|RadioSeries|RealEstateListing|Recipe|Recommendation|Report|ReportageNewsArticle|Review|ReviewNewsArticle|RuntimePlatform|SatiricalArticle|ScholarlyArticle|Sculpture|SearchResultsPage|Season|SequentialArt|SheetMusic|ShortStory|SiteNavigationElement|SocialMediaPosting|SoftwareApplication|SoftwareSourceCode|SpecialAnnouncement|SpreadsheetDigitalDocument|Statement|Syllabus|TVClip|TVEpisode|TVSeason|TVSeries|Table|TechArticle|TextDigitalDocument|TextObject|Thesis|UserReview|VideoGallery|VideoGame|VideoGameClip|VideoGameSeries|VideoObject|VideoObjectSnapshot|VisualArtwork|WPAdBlock|WPFooter|WPHeader|WPSideBar|WebApplication|WebContent|WebPage|WebPageElement|WebSite)$
      schema:name:
        type: string
      schema:description:
        type: string
      schema:encodingFormat:
        type: array
        items:
          type: string
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
      schema:contentUrl:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        description: Download address, on a part that is itself a schema:DataDownload.
      schema:identifier:
        description: The identifier for this part, as for the dataset.
        anyOf:
        - $ref: '#/$defs/Identifier'
        - type: string
      schema:license:
        type: array
        description: Licence for this part, as for the dataset.
        items:
          anyOf:
          - type: string
          - description: a reference to a license definition
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - $ref: '#/$defs/Reference'
      schema:about:
        type: array
        description: The part this one is about. Use it on a part that describes another
          -- a codebook, a data dictionary, a quality report, a metadata sidecar --
          so that a consumer can tell WHICH part it documents rather than only that
          both are in the package. Equivalent in this use to cito:documents, which
          is how OAI-ORE packages express the same relationship; schema:subjectOf
          is the declared inverse.
        items:
          description: Reference to the @id of the part being described.
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      schema:provider:
        type: array
        description: Party who provides this part, where it differs from the package's.
        items:
          anyOf:
          - description: a identifier for an agent defined in this metadata, or externally;
              must be dereferenceable
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - $ref: '#/$defs/Person'
          - $ref: '#/$defs/Organization'
      schema:conditionsOfAccess:
        type: array
        description: Conditions for use and access of this part, where they differ
          from the package's.
        items:
          anyOf:
          - type: string
          - description: a reference to a resource defining conditions of Access
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - $ref: '#/$defs/Reference'
      schema:dateModified:
        type: string
        description: ISO 8601 date (and optional time) when this part was last updated;
          YYYY, YYYY-MM, YYYY-MM-DD, or a date-time such as 2024-05-17T13:45:00Z.
        pattern: ^[0-9]{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12][0-9]|3[01])(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9](\.[0-9]+)?)?(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])?)?)?)?$
      schema:distribution:
        type: array
        description: How to retrieve this part -- a download or a web API, as on the
          Dataset.
        items:
          anyOf:
          - $ref: '#/$defs/DataDownload'
          - $ref: '#/$defs/WebAPI'
    allOf:
    - if:
        required:
        - '@type'
        properties:
          '@type':
            type: array
            contains:
              const: schema:Dataset
      then:
        required:
        - '@id'
        - schema:name
        - schema:identifier
        allOf:
        - anyOf:
          - required:
            - schema:license
          - required:
            - schema:conditionsOfAccess
        - anyOf:
          - required:
            - schema:distribution
          - required:
            - schema:url
        - if:
            required:
            - schema:distribution
            properties:
              schema:distribution:
                type: array
                contains:
                  type: object
                  required:
                  - '@type'
                  properties:
                    '@type':
                      type: array
                      contains:
                        const: schema:Collection
                  not:
                    required:
                    - schema:contentUrl
          then:
            required:
            - schema:url
      else:
        anyOf:
        - required:
          - schema:url
        - required:
          - schema:distribution
        - required:
          - schema:contentUrl
          properties:
            '@type':
              type: array
              contains:
                enum:
                - schema:DataDownload
                - http://schema.org/DataDownload
    - if:
        required:
        - schema:hasPart
      then:
        properties:
          '@type':
            type: array
            contains:
              const: schema:Collection
    - if:
        required:
        - '@type'
        properties:
          '@type':
            type: array
            not:
              contains:
                enum:
                - schema:DataDownload
                - http://schema.org/DataDownload
      then:
        properties:
          schema:hasPart:
            $ref: '#/$defs/resourcePartArray'
  archivePartArray:
    type: array
    description: Array describing the files contained in the archive. Each item represents
      a component file that is part of the archive and is not independently accessible.
    items:
      $ref: '#/$defs/archivePartItem'
  archivePartItem:
    allOf:
    - type: object
      properties:
        '@id':
          type: string
          description: Identifier for this file, typically a hash-based anchor (e.g.
            '#abc123'). Used for cross-references from schema:about in metadata sidecar
            files.
        '@type':
          type: array
          description: Must include schema:MediaObject. Must NOT include schema:DataDownload
            since this file is not independently accessible. May include additional
            types for categorization.
          items:
            type: string
          contains:
            const: schema:MediaObject
          not:
            contains:
              const: schema:DataDownload
          minItems: 1
        schema:name:
          type: string
          description: Filename of the component file within the archive.
        schema:description:
          type: string
          description: Description of the file content. May include checksum information.
        schema:encodingFormat:
          type: array
          description: MIME type(s) for this file.
          items:
            type: string
        schema:additionalType:
          type: array
          description: 'Domain-specific type classification for this member file:
            what KIND of thing it is, beyond its MIME type. The @type above says only
            that it is a schema:MediaObject, and using @type to carry a domain classification
            conflates "what this node is" with "what it is about". A plain string
            is accepted; a schema:DefinedTerm carrying schema:inDefinedTermSet is
            preferred where the value comes from a controlled vocabulary.'
          items:
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
        schema:contentSize:
          type: string
          description: File size of this component, preferably a byte count (e.g.
            '245000'); a size with a unit such as '2.5 MB' is accepted. Per schema.org/contentSize,
            whose domain is schema:MediaObject, which a part here is required to be.
            The same property as a distribution's file size (dataDownload); schema:size,
            which this slot used until 2026-11-30, is schema.org's property for product
            sizes.
        schema:width:
          type: object
          description: Pixel width of a raster file, as a QuantitativeValue. schema:width
            has schema:MediaObject in its domain, which a part here is required to
            be, so no more specific type such as schema:ImageObject is needed. A QuantitativeValue
            rather than a bare number because the same property carries physical dimensions
            elsewhere, so the unit has to be stated.
          properties:
            '@type':
              type: array
              items:
                type: string
              contains:
                const: schema:QuantitativeValue
              minItems: 1
            schema:value:
              type: number
              description: Width in pixels.
            schema:unitText:
              type: string
              description: Unit of measure (e.g. 'pixel').
          required:
          - schema:value
        schema:height:
          type: object
          description: Pixel height of a raster file, as a QuantitativeValue. schema:height
            has schema:MediaObject in its domain, which a part here is required to
            be, so no more specific type such as schema:ImageObject is needed. A QuantitativeValue
            rather than a bare number because the same property carries physical dimensions
            elsewhere, so the unit has to be stated.
          properties:
            '@type':
              type: array
              items:
                type: string
              contains:
                const: schema:QuantitativeValue
              minItems: 1
            schema:value:
              type: number
              description: Height in pixels.
            schema:unitText:
              type: string
              description: Unit of measure (e.g. 'pixel').
          required:
          - schema:value
        schema:about:
          type: array
          description: For metadata sidecar files, references the data file this metadata
            describes.
          items:
            description: Reference to the @id of the data file described by this sidecar.
            $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        spdx:checksum:
          type: object
          description: Checksum for integrity verification of this component file.
          properties:
            '@type':
              type: array
              items:
                type: string
              contains:
                const: spdx:Checksum
              minItems: 1
            spdx:algorithm:
              description: 'The algorithm that produced the checksum, e.g. SHA256.
                One value: a string, an @id reference, a schema:DefinedTerm or an
                inline skos:Concept.'
              $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
            spdx:checksumValue:
              type: string
              pattern: ^[0-9a-fA-F]+$
              description: The checksum as hexadecimal digits.
          required:
          - '@type'
          - spdx:algorithm
          - spdx:checksumValue
      required:
      - '@type'
      - schema:name
    - if:
        required:
        - '@type'
        properties:
          '@type':
            type: array
            contains:
              const: cdi:StructuredDataSet
      then:
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifDataCube/schema.yaml
    - if:
        required:
        - '@type'
        properties:
          '@type':
            type: array
            contains:
              const: cdi:TabularTextDataSet
      then:
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifTabularData/schema.yaml
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifManifest
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "cdif": "https://w3id.org/cdif/",
    "ada": "https://ada.astromat.org/metadata/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "nxs": "https://manual.nexusformat.org/classes/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifManifest/context.jsonld)

## Sources

* [schema.org DataDownload](https://schema.org/DataDownload)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifManifest`

