
# Identifier (Schema)

`cdif.bbr.metadata.schemaorgProperties.identifier` *v0.1*

schema.org properties for an identifier implemented as schema.org/PropertyValue. Defines properties: @type, schema:propertyID, schema:value, schema:url.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Identifier Properties

Defines a set of properties to document an identifier, based on schema.org model, for use with schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.
## Examples

### Example identifier .
Example identifier instance.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/",
    "xsd": "http://www.w3.org/2001/XMLSchema#"
  },
  "@type": [
    "schema:PropertyValue"
  ],
  "schema:propertyID": "example identifier",
  "schema:value": "10.5281/zenodo.1234567",
  "schema:url": "https://doi.org/10.5281/zenodo.1234567"
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/",
      "xsd": "http://www.w3.org/2001/XMLSchema#"
    }
  ],
  "@type": [
    "schema:PropertyValue"
  ],
  "schema:propertyID": "example identifier",
  "schema:value": "10.5281/zenodo.1234567",
  "schema:url": "https://doi.org/10.5281/zenodo.1234567"
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .

[] a schema1:PropertyValue ;
    schema1:propertyID "example identifier" ;
    schema1:url "https://doi.org/10.5281/zenodo.1234567" ;
    schema1:value "10.5281/zenodo.1234567" .


```


### Complete identifier example.
Identifier instance exercising all properties: propertyID, value, and url.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "ex": "https://example.org/"
  },
  "@type": [
    "schema:PropertyValue"
  ],
  "schema:propertyID": {
    "@id": "https://registry.identifiers.org/registry/doi"
  },
  "schema:value": "10.5281/zenodo.1234567",
  "schema:url": "https://doi.org/10.5281/zenodo.1234567"
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/context.jsonld",
    {
      "schema": "http://schema.org/",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "schema:PropertyValue"
  ],
  "schema:propertyID": {
    "@id": "https://registry.identifiers.org/registry/doi"
  },
  "schema:value": "10.5281/zenodo.1234567",
  "schema:url": "https://doi.org/10.5281/zenodo.1234567"
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .

[] a schema1:PropertyValue ;
    schema1:propertyID <https://registry.identifiers.org/registry/doi> ;
    schema1:url "https://doi.org/10.5281/zenodo.1234567" ;
    schema1:value "10.5281/zenodo.1234567" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
description: 'Properties for a schema.org identifier (schema:PropertyValue pattern).

  **Union-type policy:** In CDIF profile UML models an attribute typed as

  schema:Identifier / schema:PropertyValue is represented by a single attribute

  of that class type. This block is the schema:PropertyValue object: @type and

  schema:value or schema:url are required. A plain string is accepted only where

  the using schema adds its own string branch, as cdifCore does for the

  Dataset''s schema:identifier (review IG-1.5-schemaIdentifier).

  '
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: schema:PropertyValue
    minItems: 1
  schema:propertyID:
    anyOf:
    - type: string
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    description: In this context for the schema:PropertyValue, this field is an identifier
      for the identifier schema, e.g. DOI, ARK.  Get values from https://registry.identifiers.org/registry/
      for interoperability. URI-shape values MUST be serialized as JSON-LD IRI references
      ({"@id":"..."}) so they participate in RDF entailment; free-label strings remain
      valid as strings.
    x-jsonld-id: http://schema.org/propertyID
  schema:value:
    type: string
    description: the identifier string. E.g. 10.5066/F7VX0DMQ
    x-jsonld-id: http://schema.org/value
  schema:url:
    type: string
    format: uri
    pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
    description: 'web-resolveable string for the identifier; host name part is location
      of a resolver that will return some representation for the given identifier
      value. E.g. https://doi.org/10.5066/F7VX0DMQ '
    x-jsonld-id: http://schema.org/url
allOf:
- required:
  - '@type'
- anyOf:
  - required:
    - schema:value
  - required:
    - schema:url
x-jsonld-prefixes:
  schema: http://schema.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.identifier
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/context.jsonld)

## Sources

* [schema.org](https://schema.org/PropertyValue)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/identifier`

