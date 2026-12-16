
# Organization (Schema)

`cdif.bbr.metadata.schemaorgProperties.organization` *v0.1*

Schema defining propertis of an organization in CDIF context. Implementation is a profile of schema.org/Organization. Defines properties: @id, @type, schema:additionalType, schema:name, schema:alternateName, schema:description, schema:identifier, schema:sameAs. Uses building blocks: definedTerm (schemaorgProperties), identifier (schemaorgProperties).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Organization properties

Defines a set of properties for use describing a organization for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.
## Examples

### Example organization.
Example organization instance.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@id": "ex:exampleOrg_fW",
  "@type": [
    "schema:Organization"
  ],
  "schema:additionalType": [
    {"@id": "schema:ResearchOrganization"},
    "university"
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
    "https://en.wikipedia.org/wiki/University_of_Arizona"
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    }
  ],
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
    "https://en.wikipedia.org/wiki/University_of_Arizona"
  ]
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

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
    schema1:sameAs "https://en.wikipedia.org/wiki/University_of_Arizona" .


```


### Complete organization example.
Organization instance exercising all properties: additionalType (multiple),
name, alternateName, description, identifier (ROR), and sameAs (string and object).
Its @type carries a second token (schema:CollegeOrUniversity) beside the required
schema:Organization; any other type may be listed there.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/"
  },
  "@id": "ex:OrgComplete_001",
  "@type": [
    "schema:Organization",
    "schema:CollegeOrUniversity"
  ],
  "schema:additionalType": [
    {"@id": "schema:ResearchOrganization"},
    {"@id": "schema:EducationalOrganization"}
  ],
  "schema:name": "Massachusetts Institute of Technology",
  "schema:alternateName": ["MIT", "Massachusetts Inst. of Technology"],
  "schema:description": "Private research university in Cambridge, Massachusetts, founded in 1861",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://registry.identifiers.org/registry/ror"
    },
    "schema:value": "042nb2s44",
    "schema:url": "https://ror.org/042nb2s44"
  },
  "schema:sameAs": [
    "https://en.wikipedia.org/wiki/Massachusetts_Institute_of_Technology",
    {
      "@id": "https://www.wikidata.org/entity/Q49108"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/"
    }
  ],
  "@id": "ex:OrgComplete_001",
  "@type": [
    "schema:Organization",
    "schema:CollegeOrUniversity"
  ],
  "schema:additionalType": [
    {
      "@id": "schema:ResearchOrganization"
    },
    {
      "@id": "schema:EducationalOrganization"
    }
  ],
  "schema:name": "Massachusetts Institute of Technology",
  "schema:alternateName": [
    "MIT",
    "Massachusetts Inst. of Technology"
  ],
  "schema:description": "Private research university in Cambridge, Massachusetts, founded in 1861",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://registry.identifiers.org/registry/ror"
    },
    "schema:value": "042nb2s44",
    "schema:url": "https://ror.org/042nb2s44"
  },
  "schema:sameAs": [
    "https://en.wikipedia.org/wiki/Massachusetts_Institute_of_Technology",
    {
      "@id": "https://www.wikidata.org/entity/Q49108"
    }
  ]
}
```

#### ttl
```ttl
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .

ex:OrgComplete_001 a schema1:CollegeOrUniversity,
        schema1:Organization ;
    schema1:additionalType schema1:EducationalOrganization,
        schema1:ResearchOrganization ;
    schema1:alternateName "MIT",
        "Massachusetts Inst. of Technology" ;
    schema1:description "Private research university in Cambridge, Massachusetts, founded in 1861" ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/ror> ;
            schema1:url "https://ror.org/042nb2s44" ;
            schema1:value "042nb2s44" ] ;
    schema1:name "Massachusetts Institute of Technology" ;
    schema1:sameAs <https://www.wikidata.org/entity/Q49108>,
        "https://en.wikipedia.org/wiki/Massachusetts_Institute_of_Technology" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
type: object
properties:
  '@id':
    type: string
  '@type':
    description: Must include schema:Organization. Other type tokens may sit beside
      it, for example a more specific kind of organization such as schema:FundingAgency,
      schema:Consortium or schema:ResearchOrganization; that kind may be given in
      schema:additionalType instead.
    default:
    - schema:Organization
    type: array
    items:
      type: string
    contains:
      const: schema:Organization
    minItems: 1
  schema:additionalType:
    type: array
    items:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
    x-jsonld-id: http://schema.org/additionalType
  schema:name:
    type: string
    description: string label for organization that is meaningful for human users
    x-jsonld-id: http://schema.org/name
  schema:alternateName:
    description: other labels by which the organization might be known, as an array
      of strings. A single plain string was also accepted until 2026-12-14.
    type: array
    items:
      type: string
    x-jsonld-id: http://schema.org/alternateName
  schema:description:
    type: string
    description: additional information about the agent or their relation to the described
      resource
    x-jsonld-id: http://schema.org/description
  schema:identifier:
    description: identifier for organization
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
    - type: string
    x-jsonld-id: http://schema.org/identifier
  schema:sameAs:
    type: array
    description: other identifiers for the organization
    items:
      anyOf:
      - type: string
      - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://schema.org/sameAs
allOf:
- required:
  - '@type'
- anyOf:
  - required:
    - schema:name
  - required:
    - schema:identifier
x-jsonld-prefixes:
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.organization
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/schema.yaml)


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
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/organization/context.jsonld)

## Sources

* [schema.org](https://schema.org/Organization)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/organization`

