
# Person or Organization in Role (Schema)

`cdif.bbr.metadata.schemaorgProperties.agentInRole` *v0.1*

Schema to document a person or organization in a role relative to some resource, uses schema.org/Role construct. Defines properties: @type, schema:roleName, schema:contributor. Uses building blocks: definedTerm (schemaorgProperties), person (schemaorgProperties), organization (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Person or Organization in Role properties

Defines a set of properties for use describing a role filled by a person or an organization (an 'agent') for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.  Use to relate people or organizations to resources in particular roles.  

TBD-- extension for machine agents.
## Examples

### Example organization in role.
Example role instance, organization.

In **Markdown** format.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@type": [
    "schema:Role"
  ],
  "schema:roleName": "owner",
  "schema:contributor": {
    "@id": "ex:exampleOrg_fW",
    "@type": [
      "schema:Organization"
    ],
    "schema:name": "University of Arizona",
    "schema:alternateName": ["UAz"],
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
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    }
  ],
  "@type": [
    "schema:Role"
  ],
  "schema:roleName": "owner",
  "schema:contributor": {
    "@id": "ex:exampleOrg_fW",
    "@type": [
      "schema:Organization"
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
  }
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

ex:exampleOrg_fW a schema1:Organization ;
    schema1:alternateName "UAz" ;
    schema1:description "University in Tucson, Arizona" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/ror> ;
            schema1:url "https://ror.org/03m2x1q45" ;
            schema1:value "03m2x1q45" ] ;
    schema1:name "University of Arizona" ;
    schema1:sameAs "Wildcats" .

[] a schema1:Role ;
    schema1:contributor ex:exampleOrg_fW ;
    schema1:roleName "owner" .


```


### Example person in role
Example person in role instance.   
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/"
  },
  "@type": [
    "schema:Role"
  ],
  "schema:roleName": "editor",
  "schema:contributor": {
    "@id": "ex:PersonExample_zZc",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "Joe B. Test",
    "schema:alternateName": ["Test, J. B."],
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
      "schema:value": "0000-0001-2345-6789",
      "schema:url": "https://orcid.org/0000-0001-2345-6789"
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
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "schema:Role"
  ],
  "schema:roleName": "editor",
  "schema:contributor": {
    "@id": "ex:PersonExample_zZc",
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
      "schema:value": "0000-0001-2345-6789",
      "schema:url": "https://orcid.org/0000-0001-2345-6789"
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
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

ex:PersonExample_zZc a schema1:Person ;
    schema1:affiliation [ a schema1:Organization ;
            schema1:name "The Big Manufacturing Co." ] ;
    schema1:alternateName "Test, J. B." ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "joe@bmanuco.org" ] ;
    schema1:description "Metadata specialist, based in Portland, Maine" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0001-2345-6789" ;
            schema1:value "0000-0001-2345-6789" ] ;
    schema1:name "Joe B. Test" ;
    schema1:sameAs "https://ark.org/46737",
        "uri:test:43737" .

[] a schema1:Role ;
    schema1:contributor ex:PersonExample_zZc ;
    schema1:roleName "editor" .


```


### Complete agent in role example.
AgentInRole instance exercising all properties: roleName (DefinedTerm with
inDefinedTermSet and termCode), and contributor (inline Person with all
Person properties including affiliation, contactPoint, sameAs).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/"
  },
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
    "@id": "ex:PersonComplete_PI",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "Elena Volcanova",
    "schema:description": "Volcanologist and principal investigator for the Cascades Monitoring Network",
    "schema:alternateName": ["Volcanova, E."],
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://orcid.org"
      },
      "schema:value": "0000-0003-4567-8901",
      "schema:url": "https://orcid.org/0000-0003-4567-8901"
    },
    "schema:affiliation": {
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "USGS Cascades Volcano Observatory",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://ror.org"
        },
        "schema:value": "035a68863",
        "schema:url": "https://ror.org/035a68863"
      }
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "evolcanova@usgs.gov"
    },
    "schema:sameAs": [
      "https://www.usgs.gov/staff-profiles/elena-volcanova"
    ]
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
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/"
    }
  ],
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
    "@id": "ex:PersonComplete_PI",
    "@type": [
      "schema:Person"
    ],
    "schema:name": "Elena Volcanova",
    "schema:description": "Volcanologist and principal investigator for the Cascades Monitoring Network",
    "schema:alternateName": [
      "Volcanova, E."
    ],
    "schema:identifier": {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:propertyID": {
        "@id": "https://orcid.org"
      },
      "schema:value": "0000-0003-4567-8901",
      "schema:url": "https://orcid.org/0000-0003-4567-8901"
    },
    "schema:affiliation": {
      "@type": [
        "schema:Organization"
      ],
      "schema:name": "USGS Cascades Volcano Observatory",
      "schema:identifier": {
        "@type": [
          "schema:PropertyValue"
        ],
        "schema:propertyID": {
          "@id": "https://ror.org"
        },
        "schema:value": "035a68863",
        "schema:url": "https://ror.org/035a68863"
      }
    },
    "schema:contactPoint": {
      "@type": [
        "schema:ContactPoint"
      ],
      "schema:email": "evolcanova@usgs.gov"
    },
    "schema:sameAs": [
      "https://www.usgs.gov/staff-profiles/elena-volcanova"
    ]
  }
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

ex:PersonComplete_PI a schema1:Person ;
    schema1:affiliation [ a schema1:Organization ;
            schema1:identifier [ a schema1:PropertyValue ;
                    schema1:propertyID <https://ror.org> ;
                    schema1:url "https://ror.org/035a68863" ;
                    schema1:value "035a68863" ] ;
            schema1:name "USGS Cascades Volcano Observatory" ] ;
    schema1:alternateName "Volcanova, E." ;
    schema1:contactPoint [ a schema1:ContactPoint ;
            schema1:email "evolcanova@usgs.gov" ] ;
    schema1:description "Volcanologist and principal investigator for the Cascades Monitoring Network" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://orcid.org> ;
            schema1:url "https://orcid.org/0000-0003-4567-8901" ;
            schema1:value "0000-0003-4567-8901" ] ;
    schema1:name "Elena Volcanova" ;
    schema1:sameAs "https://www.usgs.gov/staff-profiles/elena-volcanova" .

[] a schema1:Role ;
    schema1:contributor ex:PersonComplete_PI ;
    schema1:roleName [ a schema1:DefinedTerm ;
            schema1:inDefinedTermSet "https://credit.niso.org/" ;
            schema1:name "Principal Investigator" ;
            schema1:termCode "investigation" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
description: For more granularity on how a person contributed to a Dataset, use schema:Role.
  The schema.org documentation does not state that the Role type is an expected data
  type of author, creator and contributor, but that is addressed in this blog post
  (http://blog.schema.org/2014/06/introducing-role.html). see https://github.com/ESIPFed/science-on-schema.org/blob/develop/guides/Dataset.md#roles-of-people.
  The Role holds the agent under the property it sits under, as schema.org's Role
  pattern and validator.schema.org require -- schema:contributor inside a contributor
  Role, schema:agent inside an activity's agent Role, schema:participant inside a
  participant Role. At least one is required.
type: object
properties:
  '@type':
    default:
    - schema:Role
    type: array
    items:
      type: string
    contains:
      const: schema:Role
    minItems: 1
  schema:roleName:
    $ref: '#/$defs/cdifConceptOrTermOrString'
    x-jsonld-id: http://schema.org/roleName
  schema:contributor:
    $ref: '#/$defs/RoleFiller'
    x-jsonld-id: http://schema.org/contributor
  schema:agent:
    $ref: '#/$defs/RoleFiller'
    x-jsonld-id: http://schema.org/agent
  schema:participant:
    $ref: '#/$defs/RoleFiller'
    x-jsonld-id: http://schema.org/participant
required:
- '@type'
- schema:roleName
anyOf:
- required:
  - schema:contributor
- required:
  - schema:agent
- required:
  - schema:participant
$defs:
  RoleFiller:
    description: The Person or Organization in this role.
    anyOf:
    - description: IRI reference to a Person or Organization defined elsewhere
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/person/schema.yaml
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml
  cdifConceptOrTermOrString:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
x-jsonld-prefixes:
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.agentInRole
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/agentInRole/context.jsonld)

## Sources

* [schema.org](https://schema.org/Role)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/agentInRole`

