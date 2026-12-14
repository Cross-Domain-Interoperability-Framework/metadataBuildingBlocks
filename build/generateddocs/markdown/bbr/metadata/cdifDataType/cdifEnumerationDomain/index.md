
# CDIF Enumeration Domain (Schema)

`cdif.bbr.metadata.cdifDataType.cdifEnumerationDomain` *v0.1*

Extension point that documents a codification vocabulary as an enumerated value domain. Composes schemaorgProperties/identifier for schema:identifier; cdif:references accepts a cdifProfile/cdifCodelist, a schemaorgProperties/definedTermSet, or an @id-only id-reference; cdif:purpose uses a plain string.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# CDIF Enumeration Domain

A **CDIF Enumeration Domain** documents a codification vocabulary as an enumerated value domain — the set of permissible values a variable may take when those values are drawn from a controlled vocabulary, codelist, statistical classification, or SKOS concept scheme.

This is a CDIF profile of the DDI-CDI `EnumerationDomain` extension point. It is intentionally light at the root level (only `@type` is required) so that any codification — whether expressed as a SKOS `ConceptScheme`, a schema.org `DefinedTermSet`, or an `@id`-only reference to a domain defined elsewhere — can be advertised as a domain with the same shape. The detailed structure of the codification itself lives in the referenced BB (or external resource); this BB only carries the umbrella identity, naming, and intent properties.

## Structure

- `@type` must contain `"cdif:EnumerationDomain"`.
- `@id` — recommended URI for the domain itself.
- `schema:identifier` — formal identifier for the domain (a PropertyValue).
- `schema:name` — short human label.
- `cdif:references` *(required unless `schema:description` is present)* — anyOf an inline `skos:ConceptScheme` or an `@id`-only id-reference to a domain defined elsewhere. Points at the SKOS concept scheme whose concepts define the permitted values.
- `schema:description` *(required unless `cdif:references` is present)* — prose statement of the values this domain admits, for a domain that names no codelist.
- `cdif:purpose` — short string describing intent/use.

A domain must say what its values are one way or the other. It was `cdif:references` unconditionally until 2026-09-25 and plain optional after, which left the SHACL asserting a Violation the schema permitted; the rule is now conditional on both sides.

## Relationship to other BBs

CDIF Enumeration Domain is the **abstract umbrella**; concrete codification BBs (e.g. the DDI-CDIF `CodeList` or `StatisticalClassification`) provide the actual content. Use this BB at points in the data-description graph where any codification will do; pin the specific codification BB when the value domain must be of a particular kind.

## Examples

### Minimal CDIF Enumeration Domain
Bare cdif:EnumerationDomain pointing at an external SKOS ConceptScheme
by @id reference. Schema only requires @type; the schema:name and
schema:inDefinedTermSet here meet the SHACL Warning-level recommendations.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "ex": "https://example.org/"
  },
  "@type": ["cdif:EnumerationDomain"],
  "@id": "ex:enum-domain/iso3166",
  "schema:name": "ISO 3166-1 alpha-2 country codes",
  "cdif:references": {
    "@id": "https://www.iso.org/obp/ui/#iso:pub:PUB500001"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifEnumerationDomain/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdif:EnumerationDomain"
  ],
  "@id": "ex:enum-domain/iso3166",
  "schema:name": "ISO 3166-1 alpha-2 country codes",
  "cdif:references": {
    "@id": "https://www.iso.org/obp/ui/#iso:pub:PUB500001"
  }
}
```

#### ttl
```ttl
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/enum-domain/iso3166> a cdif:EnumerationDomain ;
    schema1:name "ISO 3166-1 alpha-2 country codes" ;
    cdif:references <https://www.iso.org/obp/ui/#iso:pub:PUB500001> .


```


### Complete CDIF Enumeration Domain
EU-country EnumerationDomain exercising every schema property at the
root: schema:identifier (schema:PropertyValue with propertyID/value/url),
schema:name, schema:inDefinedTermSet (inline skos:ConceptScheme), and
cdif:purpose (multilingual InternationalString).
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "ex": "https://example.org/"
  },
  "@type": [
    "cdif:EnumerationDomain"
  ],
  "@id": "ex:enum-domain/iso3166-eu",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://registry.identifiers.org/registry/cdif"
    },
    "schema:value": "iso3166-eu",
    "schema:url": "https://example.org/enum-domain/iso3166-eu"
  },
  "schema:name": "ISO 3166-1 alpha-2 — EU subset",
  "cdif:references": {
    "@id": "https://example.org/concept-scheme/iso3166-eu"
  },
  "cdif:purpose": "Subset of ISO 3166-1 alpha-2 country codes covering EU member states."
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
      "skos": "http://www.w3.org/2004/02/skos/core#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifEnumerationDomain/context.jsonld",
    {
      "schema": "http://schema.org/",
      "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
      "cdif": "https://w3id.org/cdif/",
      "skos": "http://www.w3.org/2004/02/skos/core#",
      "ex": "https://example.org/"
    }
  ],
  "@type": [
    "cdif:EnumerationDomain"
  ],
  "@id": "ex:enum-domain/iso3166-eu",
  "schema:identifier": {
    "@type": [
      "schema:PropertyValue"
    ],
    "schema:propertyID": {
      "@id": "https://registry.identifiers.org/registry/cdif"
    },
    "schema:value": "iso3166-eu",
    "schema:url": "https://example.org/enum-domain/iso3166-eu"
  },
  "schema:name": "ISO 3166-1 alpha-2 \u2014 EU subset",
  "cdif:references": {
    "@id": "https://example.org/concept-scheme/iso3166-eu"
  },
  "cdif:purpose": "Subset of ISO 3166-1 alpha-2 country codes covering EU member states."
}
```

#### ttl
```ttl
@prefix cdif: <https://w3id.org/cdif/> .
@prefix schema1: <http://schema.org/> .

<https://example.org/enum-domain/iso3166-eu> a cdif:EnumerationDomain ;
    schema1:identifier [ a schema1:PropertyValue ;
            schema1:propertyID <https://registry.identifiers.org/registry/cdif> ;
            schema1:url "https://example.org/enum-domain/iso3166-eu" ;
            schema1:value "iso3166-eu" ] ;
    schema1:name "ISO 3166-1 alpha-2 — EU subset" ;
    cdif:purpose "Subset of ISO 3166-1 alpha-2 country codes covering EU member states." ;
    cdif:references <https://example.org/concept-scheme/iso3166-eu> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Enumeration Domain
description: A base class acting as an extension point to allow a codification vocabulary
  to be documented as enumerated value domain.
type: object
properties:
  '@type':
    type: array
    items:
      type: string
    contains:
      const: cdif:EnumerationDomain
    minItems: 1
  '@id':
    type: string
    description: Identifier for this EnumerationDomain node
  schema:identifier:
    anyOf:
    - type: string
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/identifier/schema.yaml
    description: Identifier for this enumerated (categorical) domain.
    x-jsonld-id: http://schema.org/identifier
  schema:name:
    type: string
    description: Human understandable name (linguistic signifier, word, phrase, or
      mnemonic).
    x-jsonld-id: http://schema.org/name
  cdif:references:
    description: CDIF codelist (skos:ConceptScheme) whose concepts define the allowed
      values of this enumeration domain.
    anyOf:
    - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifCodelist/schema.yaml#/$defs/Codelist
    - description: object reference via URI or URI fragment referencing an @id in
        the same document
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://w3id.org/cdif/references
  cdif:purpose:
    type: string
    description: Intent or reason for the object/the description of the object.
    x-jsonld-id: https://w3id.org/cdif/purpose
  schema:description:
    type: string
    description: Prose statement of the values this domain admits. Required when cdif:references
      is absent, so that a domain naming no codelist still says what it enumerates.
    x-jsonld-id: http://schema.org/description
required:
- '@type'
if:
  not:
    required:
    - cdif:references
then:
  required:
  - schema:description
x-jsonld-prefixes:
  schema: http://schema.org/
  cdi: http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/
  cdif: https://w3id.org/cdif/
  skos: http://www.w3.org/2004/02/skos/core#
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.cdifDataType.cdifEnumerationDomain
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-14'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifEnumerationDomain/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifEnumerationDomain/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/",
    "cdif": "https://w3id.org/cdif/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifEnumerationDomain/context.jsonld)

## Sources

* [DDI-CDI 1.0 Specification](https://ddialliance.org/Specification/DDI-CDI/1.0/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/cdifDataType/cdifEnumerationDomain`

