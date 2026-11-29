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
