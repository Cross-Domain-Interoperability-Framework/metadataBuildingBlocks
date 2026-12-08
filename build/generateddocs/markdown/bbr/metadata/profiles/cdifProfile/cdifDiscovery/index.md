
# CDIF Discovery (Schema)

`cdif.bbr.metadata.profiles.cdifProfile.cdifDiscovery` *v0.1*

Profile module that adds discovery properties to a CDIF record: measurement technique, variables measured, spatial and temporal coverage, quality measurements, and the catalog record's discovery conformance. It does not include cdifCore, so on its own it requires nothing; a complete discovery record is validated against the CoreDiscovery composite (cdifCore + cdifDiscovery), published as doc-corediscovery. INTERPROFILE DEPENDENCY: used with cdifCore (cdifProfile), which the composite supplies.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# CDIF Discovery

Profile module for discovery metadata.

## Scope

Adds the discovery properties to a CDIF record: `schema:measurementTechnique`,
`schema:variableMeasured`, `schema:spatialCoverage`, `schema:temporalCoverage`,
`dqv:hasQualityMeasurement`, and the catalog record's discovery conformance on
`schema:subjectOf`. All are optional.

This module does **not** include cdifCore, so its schema on its own requires nothing:
an empty object validates. A complete discovery record is validated against the
`CoreDiscovery` composite (`allOf` of cdifCore and cdifDiscovery), published as
[doc-corediscovery](https://github.com/Cross-Domain-Interoperability-Framework/doc-corediscovery).

## Interprofile dependencies

- `cdifCore` (cdifProfile) — used with it; the `CoreDiscovery` composite supplies it

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Discovery
description: 'Profile module that adds discovery properties to a CDIF record: measurement
  technique, variables measured, spatial and temporal coverage, quality measurements,
  and the catalog record''s discovery conformance. It does not include cdifCore, so
  on its own it requires only schema:subjectOf declaring the discovery/2.0 conformance
  URI (review K5); the other mandatory properties come from cdifCore. A complete discovery
  record is validated against the CoreDiscovery composite (cdifCore + cdifDiscovery),
  published as doc-corediscovery.'
type: object
properties:
  '@context':
    type: object
    description: Additional JSON-LD namespace prefixes for discovery properties.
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
        const: http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/
      cdif:
        const: https://w3id.org/cdif/
      wd:
        const: https://www.wikidata.org/entity/
  schema:measurementTechnique:
    description: The technique, technology, or methodology used for measurement or
      determination of the dataset values.
    type: array
    items:
      $ref: '#/$defs/cdifConceptOrTermOrString'
  schema:variableMeasured:
    description: What does the dataset measure? (e.g., temperature, pressure)
    type: array
    items:
      $ref: '#/$defs/VariableMeasured'
  schema:spatialCoverage:
    description: Geographic extent of resource content.
    type: array
    items:
      $ref: '#/$defs/SpatialExtent'
  schema:temporalCoverage:
    description: Temporal extent of resource content.
    type: array
    items:
      $ref: '#/$defs/TemporalExtent'
  dqv:hasQualityMeasurement:
    description: Quality measurements reported to assess the resource.
    type: array
    items:
      $ref: '#/$defs/QualityMeasure'
  schema:subjectOf:
    required:
    - dcterms:conformsTo
    properties:
      dcterms:conformsTo:
        contains:
          type: object
          required:
          - '@id'
          additionalProperties: false
          properties:
            '@id':
              const: https://w3id.org/cdif/discovery/2.0
required:
- schema:subjectOf
$defs:
  cdifConceptOrTermOrString:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
  cdifConceptOrTerm:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTerm/schema.yaml
  VariableMeasured:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/variableMeasured/schema.yaml
  SpatialExtent:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/spatialExtent/schema.yaml
  TemporalExtent:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/schema.yaml
  QualityMeasure:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/qualityProperties/qualityMeasure/schema.yaml
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.profiles.cdifProfile.cdifDiscovery
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-08'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDiscovery/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDiscovery/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dcterms": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "time": "http://www.w3.org/2006/time#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/profiles/cdifProfile/cdifDiscovery/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/profiles/cdifProfile/cdifDiscovery`

