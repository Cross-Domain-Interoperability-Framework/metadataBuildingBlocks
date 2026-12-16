
# CDIF Catalog Record (Schema)

`cdif.bbr.metadata.cdifDataType.cdifCatalogRecord` *v0.2*

properties for a CDIF metadata-about-metadata catalog record node, typed as dcat:CatalogRecord. Defines properties: @type, schema:additionalType, @id, schema:about, dcterms:conformsTo, schema:maintainer, schema:sdDatePublished, schema:includedInDataCatalog. Uses building blocks: identifier (schemaorgProperties), person (schemaorgProperties), organization (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## CDIF Catalog Record properties

Defines properties for a metadata-about-metadata catalog record node in the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile. The record is typed as both `schema:Dataset` and `dcat:CatalogRecord` (via `schema:additionalType`).

## Examples

### Minimal CDIF CatalogRecord
Bare metadata-about-metadata record with the required @type,
schema:additionalType (dcat:CatalogRecord), schema:about, and
dcterms:conformsTo (pointing at the CDIF core specification).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "dcterms": "http://purl.org/dc/terms/",
    "ex": "https://example.org/"
  },
  "@type": [
    "schema:Dataset"
  ],
  "@id": "ex:metadata-record/0001",
  "schema:additionalType": [
    {
      "@id": "dcat:CatalogRecord"
    }
  ],
  "schema:about": {
    "@id": "ex:dataset/0001"
  },
  "dcterms:conformsTo": [
    {
      "@id": "https://w3id.org/cdif/core/2.0"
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
      "dcat": "http://www.w3.org/ns/dcat#",
      "dcterms": "http://purl.org/dc/terms/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifCatalogRecord/context.jsonld",
    {
      "schema": "http://schema.org/",
      "dcat": "http://www.w3.org/ns/dcat#",
      "dcterms": "http://purl.org/dc/terms/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "schema:Dataset"
  ],
  "@id": "ex:metadata-record/0001",
  "schema:additionalType": [
    {
      "@id": "dcat:CatalogRecord"
    }
  ],
  "schema:about": {
    "@id": "ex:dataset/0001"
  },
  "dcterms:conformsTo": [
    {
      "@id": "https://w3id.org/cdif/core/2.0"
    }
  ]
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/metadata-record/0001> a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0> ;
    schema1:about <https://example.org/dataset/0001> ;
    schema1:additionalType dcat:CatalogRecord .


```


### Complete CDIF CatalogRecord
Catalog record with schema:maintainer (ORCID), dateModified, alternateName,
and full metadata-about-metadata structure.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#"
  },
  "@type": [
    "schema:Dataset"
  ],
  "schema:additionalType": [
    {
      "@id": "dcat:CatalogRecord"
    }
  ],
  "@id": "ex:URIforMetadata3575",
  "schema:about": {
    "@id": "ex:URIforNode2246"
  },
  "dcterms:conformsTo": [
    {
      "@id": "https://w3id.org/cdif/core/2.0"
    }
  ],
  "schema:maintainer": {
    "@id": "https://orcid.org/3333-4442-9456-9347",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "Goodge, Alice",
    "schema:alternateName": ["Metadata curator"],
    "schema:affiliation": {
      "@id": "https://ror.org/04jpmwt24",
      "@type": [
        "schema:Organization"
      ],
      "schema:additionalType": [
        {"@id": "schema:Consortium"}
      ],
      "schema:name": "Big Wildlife Consortium",
      "schema:alternateName": ["BWC"],
      "schema:description": "Description of organizatioan BWC",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://registry.identifiers.org/registry/ror"
        },
        "schema:url": "https://ror.org/04jpmwt24"
      },
      "schema:sameAs": [
        "ISNI 0000 0000 9427 2533",
        "Wikidata Q4904147"
      ]
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "goodgea@bwc.org"
    },
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/orcid"
      },
      "schema:url": "https://orcid.org/3333-4442-9456-9347"
    }
  },
  "schema:sdDatePublished": "2025-10-24",
  "schema:includedInDataCatalog": {
    "@id": "https://ror.org/04sfkyrt24",
    "@type": [
      "schema:DataCatalog"
    ],
    "schema:name": "Global Wildlife Aggregator",
    "schema:url": "http://example.com/wildlifecatalog",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/ror"
      },
      "schema:value": "04sfkyrt24",
      "schema:url": "https://ror.org/04sfkyrt24"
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
      "dcat": "http://www.w3.org/ns/dcat#",
      "dcterms": "http://purl.org/dc/terms/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifCatalogRecord/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#",
      "dcterms": "http://purl.org/dc/terms/",
      "dcat": "http://www.w3.org/ns/dcat#"
    }
  ],
  "@type": [
    "schema:Dataset"
  ],
  "schema:additionalType": [
    {
      "@id": "dcat:CatalogRecord"
    }
  ],
  "@id": "ex:URIforMetadata3575",
  "schema:about": {
    "@id": "ex:URIforNode2246"
  },
  "dcterms:conformsTo": [
    {
      "@id": "https://w3id.org/cdif/core/2.0"
    }
  ],
  "schema:maintainer": {
    "@id": "https://orcid.org/3333-4442-9456-9347",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "Goodge, Alice",
    "schema:alternateName": [
      "Metadata curator"
    ],
    "schema:affiliation": {
      "@id": "https://ror.org/04jpmwt24",
      "@type": [
        "schema:Organization"
      ],
      "schema:additionalType": [
        {
          "@id": "schema:Consortium"
        }
      ],
      "schema:name": "Big Wildlife Consortium",
      "schema:alternateName": [
        "BWC"
      ],
      "schema:description": "Description of organizatioan BWC",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://registry.identifiers.org/registry/ror"
        },
        "schema:url": "https://ror.org/04jpmwt24"
      },
      "schema:sameAs": [
        "ISNI 0000 0000 9427 2533",
        "Wikidata Q4904147"
      ]
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "goodgea@bwc.org"
    },
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/orcid"
      },
      "schema:url": "https://orcid.org/3333-4442-9456-9347"
    }
  },
  "schema:sdDatePublished": "2025-10-24",
  "schema:includedInDataCatalog": {
    "@id": "https://ror.org/04sfkyrt24",
    "@type": [
      "schema:DataCatalog"
    ],
    "schema:name": "Global Wildlife Aggregator",
    "schema:url": "http://example.com/wildlifecatalog",
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://registry.identifiers.org/registry/ror"
      },
      "schema:value": "04sfkyrt24",
      "schema:url": "https://ror.org/04sfkyrt24"
    }
  }
}
```

#### ttl
```ttl
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

ex:URIforMetadata3575 a schema1:Dataset ;
    dcterms:conformsTo <https://w3id.org/cdif/core/2.0> ;
    schema1:about ex:URIforNode2246 ;
    schema1:additionalType dcat:CatalogRecord ;
    schema1:includedInDataCatalog <https://ror.org/04sfkyrt24> ;
    schema1:maintainer <https://orcid.org/3333-4442-9456-9347> ;
    schema1:sdDatePublished "2025-10-24" .

<https://orcid.org/3333-4442-9456-9347> a schema1:Person ;
    schema1:affiliation <https://ror.org/04jpmwt24> ;
    schema1:alternateName "Metadata curator" ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "goodgea@bwc.org" ] ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/orcid> ;
            schema1:url "https://orcid.org/3333-4442-9456-9347" ] ;
    schema1:name "Goodge, Alice" .

<https://ror.org/04jpmwt24> a schema1:Organization ;
    schema1:additionalType schema1:Consortium ;
    schema1:alternateName "BWC" ;
    schema1:description "Description of organizatioan BWC" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/ror> ;
            schema1:url "https://ror.org/04jpmwt24" ] ;
    schema1:name "Big Wildlife Consortium" ;
    schema1:sameAs "ISNI 0000 0000 9427 2533",
        "Wikidata Q4904147" .

<https://ror.org/04sfkyrt24> a schema1:DataCatalog ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/ror> ;
            schema1:url "https://ror.org/04sfkyrt24" ;
            schema1:value "04sfkyrt24" ] ;
    schema1:name "Global Wildlife Aggregator" ;
    schema1:url "http://example.com/wildlifecatalog" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
description: 'A catalog record, the metadata about a CDIF description. It is typed
  schema:Dataset and marked as a catalog record by the IRI reference {"@id": "dcat:CatalogRecord"}
  in schema:additionalType. dcat:CatalogRecord is never an @type, on this node or
  any other (review G1). See https://github.com/Cross-Domain-Interoperability-Framework/Discovery/issues/13
  for discussion on how to make assertion about the sample registration and metadata
  distinct from statements about the physical object'
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: schema:Dataset
    not:
      contains:
        enum:
        - dcat:CatalogRecord
        - http://www.w3.org/ns/dcat#CatalogRecord
    minItems: 1
  schema:additionalType:
    type: array
    description: 'Additional type assertions for the catalog record node. Must include
      the IRI reference {"@id": "dcat:CatalogRecord"}. The string "dcat:CatalogRecord"
      does not count: in JSON-LD a string is a literal, not the dcat:CatalogRecord
      class, so it would not mark the node as a catalog record. Other types may be
      added, also as IRI references.'
    items:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    contains:
      type: object
      additionalProperties: false
      required:
      - '@id'
      properties:
        '@id':
          const: dcat:CatalogRecord
    minItems: 1
    x-jsonld-id: http://schema.org/additionalType
  '@id':
    type: string
    description: identifier for the metadata record
  schema:description:
    type: string
    description: Free-text description of the metadata record -- what it is and where
      it came from, not the resource it describes. Declared so the property the implementation
      guide documents is type-checked (review IG-1.1-crDescription).
    x-jsonld-id: http://schema.org/description
  schema:about:
    description: this must be the @id value of the node containing the resource description
      metadata
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://schema.org/about
  dcterms:conformsTo:
    type: array
    items:
      description: uri for specifications that this metadata record conforms to
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    minItems: 1
    description: uri for specifications that this metadata record conforms to. Minimally
      should specify uri for CDIF discovery profile.
    x-jsonld-id: http://purl.org/dc/terms/conformsTo
  schema:maintainer:
    description: Identification of the agent that maintains the metadata, with contact
      information. Should include person name and affiliation, or position name and
      affiliation, or just organization name. e-mail address is preferred contact
      information.
    anyOf:
    - $ref: '#/$defs/Person'
    - $ref: '#/$defs/Organization'
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      description: An object reference (an @id only) to a Person or Organization described
        elsewhere in the document.
    x-jsonld-id: http://schema.org/maintainer
  schema:sdDatePublished:
    description: ISO 8601 date of the most recent update to the metadata content;
      YYYY, YYYY-MM, YYYY-MM-DD, or a date-time such as 2024-05-17T13:45:00Z.
    type: string
    pattern: ^[0-9]{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12][0-9]|3[01])(T([01][0-9]|2[0-3]):[0-5][0-9](:[0-5][0-9](\.[0-9]+)?)?(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])?)?)?)?$
    x-jsonld-id: http://schema.org/sdDatePublished
  schema:includedInDataCatalog:
    type: object
    description: identify the source for the origin the metadata record.
    properties:
      '@id':
        type: string
        description: identifier for the graph node.
      '@type':
        default:
        - schema:DataCatalog
        type: array
        items:
          type: string
        contains:
          const: schema:DataCatalog
        minItems: 1
      schema:name:
        type: string
        x-jsonld-id: http://schema.org/name
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        description: locator to access a landing page for the collection or catalog
        x-jsonld-id: http://schema.org/url
      schema:identifier:
        anyOf:
        - type: string
        - $ref: '#/$defs/Identifier'
        description: identifier for the collection or catalog; use identifier_type
          to provide information on identifier scheme and context for identifier
        x-jsonld-id: http://schema.org/identifier
    x-jsonld-id: http://schema.org/includedInDataCatalog
required:
- schema:about
- dcterms:conformsTo
- schema:additionalType
- '@type'
- '@id'
$defs:
  Identifier:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
  Person:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/person/schema.yaml
  Organization:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml
x-jsonld-prefixes:
  schema: http://schema.org/
  ex: https://example.org/
  xsd: http://www.w3.org/2001/XMLSchema#
  dcterms: http://purl.org/dc/terms/
  dcat: http://www.w3.org/ns/dcat#
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifCatalogRecord
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.2'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifCatalogRecord/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifCatalogRecord/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifCatalogRecord/context.jsonld)

## Sources

* [CDIF book](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#schema-org-implementation-of-cdif-metadata)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifCatalogRecord`

