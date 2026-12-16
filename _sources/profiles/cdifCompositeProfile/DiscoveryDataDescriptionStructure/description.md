# CDIF Data Structure profile

The **CDIF Data Structure profile** extends the [Data Description profile](../DiscoveryDataDescription/) with full DDI-CDI structural complexity. Use this profile when the catalog record must commit to *how* the data is organized — which variables play which role, what the keys are, what value domains constrain measurements — not just *which* variables are measured.

## What it adds beyond Data Description

- **Component subclasses.** [cdifDataStructureComponent](../../../cdifDataType/cdifDataStructureComponent/) defines `cdi:IdentifierComponent`, `cdi:MeasureComponent`, `cdi:AttributeComponent`, `cdi:DimensionComponent`, `cdi:VariableValueComponent`, and `cdi:VariableDescriptorComponent` as Node classes — the structural counterparts to the role values carried directly on InstanceVariables in the Data Description profile.
- **Polymorphic DataStructure root.** [cdifDataStructure](../../cdifProfile/cdifDataStructure/) carries the three layouts `cdi:DimensionalDataStructure`, `cdi:LongDataStructure`, and `cdi:WideDataStructure` (`cdi:DataStructure` is abstract and never types a structure in a record), plus shared structural types (`cdif:ForeignKey`, `cdif:PrimaryKey`, and the `cdi:ComponentPosition` wrappers both are composed of). A primary key is a `cdif:PrimaryKey` node referenced from `cdif:hasPrimaryKey`.
- **Represented variables and value domains.** [cdifRepresentedVariable](../../../cdifDataType/cdifRepresentedVariable/) and [cdifValueDomain](../../../cdifDataType/cdifValueDomain/) provide the conceptual variable definitions and substantive/sentinel value domains referenced from components.
- **Descriptor variable.** [cdifDescriptorVariable](../../../cdifDataType/cdifDescriptorVariable/) defines the `cdi:DescriptorVariable` + `cdi:DescriptorValueDomain` pattern that maps descriptor-column codes to the RepresentedVariables they name (long-format datasets).
- **Distribution is structured.** At least one `schema:distribution` item must carry `cdif:isStructuredBy` pointing at a Data Structure node — on a `schema:DataDownload`, on a part of a bundle (`schema:hasPart`), or on the download a `schema:WebAPI` action returns (Data Description allows it but does not require it). A dataset may also distribute documentation or a landing page, which have no structure to declare.
- **The component governs InstanceVariable role / qualifies.** `cdif:role` and `cdif:qualifies` may still be stated on items in `schema:variableMeasured`, but within a structure the component class type on `cdif:isStructuredBy` encodes the role, and `AttributeComponent.cdif:qualifies` encodes the qualifies relation. The variable's own values should agree with them; SHACL reports a role that disagrees with its component as a Warning.
- **Summary statistics.** `cdif:statistics` (inherited from Data Description via [cdifStatistics](../../../cdifDataType/cdifStatistics/)) carries one or more `cdi:Statistics` bundles or a `cdi:StatisticsCollection` describing computed summary values for the dataset's variables.

## Distribution typing rules

How a `schema:distribution` item is typed determines what else it must carry. The rules below come from the Data Description module (`schema:distribution.items.allOf` with `if/then`):

| `@type` includes... | `cdif:hasPhysicalMapping` | `cdif:isStructuredBy` |
|---|---|---|
| `cdi:TabularTextDataSet` | **required** | one of the three layouts (Long / Dimensional / Wide), inline or as an `@id`-only reference |
| `cdi:StructuredDataSet` | not required; where given, SHACL requires each entry to be a locator mapping (`cdif:locator`) | one of the three layouts, inline or as an `@id`-only reference |
| `cdi:PhysicalDataSet` only (no subclass) | not required | one of the three layouts, inline or as an `@id`-only reference |

The bare-`cdi:PhysicalDataSet` case is the "structure reuse" pattern: a dataset that points at a Data Structure node (defining RepresentedVariables + components) without committing to a specific physical file layout. Use this when the same conceptual structure is shared by multiple physical realizations, or when the physical layout is documented externally.

## Conformance

This profile composes [cdifCore](../../cdifProfile/cdifCore/), [cdifDiscovery](../../cdifProfile/cdifDiscovery/), [cdifDataDescription](../../cdifProfile/cdifDataDescription/) and [cdifDataStructure](../../cdifProfile/cdifDataStructure/), so a conforming record must carry `dcterms:conformsTo` URIs for all four:

- `https://w3id.org/cdif/core/2.0`
- `https://w3id.org/cdif/discovery/2.0`
- `https://w3id.org/cdif/data_description/2.0`
- `https://w3id.org/cdif/data_structure/2.0`

## When to use which profile

| Want to publish... | Use profile |
|---|---|
| Catalog record with `schema:variableMeasured` and roles, no structure commitment | [Data Description](../DiscoveryDataDescription/) |
| Wide table with simple measures | [Data Description](../DiscoveryDataDescription/) |
| Long-format data (descriptor + reference columns) | **CDIF Data Structure** |
| Dimensional / cube data | **CDIF Data Structure** |
| Anything where consumers need keys + components + value domains | **CDIF Data Structure** |
