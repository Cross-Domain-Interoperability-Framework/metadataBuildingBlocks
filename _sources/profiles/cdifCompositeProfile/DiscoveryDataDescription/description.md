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
