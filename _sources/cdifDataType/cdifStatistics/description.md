# CDIF Statistics

CDIF profile of the DDI-CDI **Statistics**, **CategoryStatistics**, and **StatisticsCollection** classes (2026-03 model). Used to attach computed summary values (counts, means, quantiles, etc.) to a dataset, a variable, or a category of values within a variable.

## CDIF divergences from canonical DDI-CDI

- Properties valued by `InternationalString` / `LabelForDisplay` / `ObjectName` in DDI-CDI are simplified to plain strings and carried under the `cdif:` namespace — here, on `cdi:Category`: `cdif:descriptiveText`, `cdif:definition`, `cdif:displayLabel`.
- The polymorphic `cdi:has` association from a `StatisticsCollection` is carried as `cdif:hasStatistics`; its members are `Statistics` and `CategoryStatistics` nodes. A `Statistics` has no link to its per-category results: they are its siblings in the collection. `cdif:hasCategoryStatistics` is not a property of a `Statistics`; the schema and SHACL reject it.
- `cdif:appliesTo` and `cdif:indexedBy` are CDIF additions — they link statistics to the `InstanceVariable`(s) they describe and are **not** present in the canonical DDI-CDI model.

## Classes

### `cdi:Statistic`

A single computed value: a node typed `cdi:Statistic` that appears inline inside a `cdif:statistic` array. Properties:

- `@type` — must include `cdi:Statistic` (required).
- `@id` — identifier for the node (optional).
- `cdif:computationBase` — the cases included in the computation: `Total` (all cases), `ValidOnly` (valid values only), `MissingOnly` (invalid cases only).
- `cdif:content` — the numeric value of the statistic.
- `cdif:isWeighted` — `true` when the value was computed using a weighting variable; default `false`.
- `cdif:typeOfNumericValue` — the numeric type of `cdif:content` — `decimal`, `float`, or `double`.

### `cdi:Statistics`

A named bundle of one or more `cdi:Statistic` nodes for an instance variable. Properties:

- `@id` — optional identifier.
- `@type` — must contain `cdi:Statistics`.
- `cdif:typeOfStatistic` — the kind of statistic (mean, median, count, …) for the whole bundle.
- `cdif:statistic` — ordered array of one or more inline `Statistic` objects (required).
- `cdif:hasWeight` — `cdi:InstanceVariable` whose values were used as weights (inline or `@id`-ref).
- `cdif:appliesTo` — CDIF addition: the `InstanceVariable`(s) this bundle summarizes.

### `cdi:CategoryStatistics`

Statistics for a specific category of an instance variable. A specialization of `cdi:Statistics`: it carries every `Statistics` property and adds `cdif:for`.

- `@id` — optional identifier.
- `@type` — must contain `cdi:CategoryStatistics`.
- `cdif:for` — the category the values are for: a string, a `schema:DefinedTerm`, a `skos:Concept`, or an `@id` reference to one (required).
- `cdif:typeOfStatistic` — the kind of statistic.
- `cdif:statistic` — per-category `cdi:Statistic` nodes (required).
- `cdif:hasWeight` — the weighting `InstanceVariable` (`@id`-ref).
- `cdif:appliesTo` — CDIF addition: the `InstanceVariable`(s) these values summarize.

### `cdi:StatisticsCollection`

Groups `Statistics` and `CategoryStatistics` nodes for an instance variable. An `InstanceVariable` points at its collection with `cdif:isDescribedByStatisticsCollection` (0..1). Properties:

- `@id` — optional identifier.
- `@type` — must contain `cdi:StatisticsCollection`.
- `cdif:hasStatistics` — array of one or more `Statistics` or `CategoryStatistics` nodes (inline or `@id`-ref) (required).
- `cdif:indexedBy` — CDIF addition: the `InstanceVariable`(s) the contained statistics index — the collection-level coordinate space.
- `cdif:hasWeight` — the weighting `InstanceVariable`.

### The category (`cdif:for`)

This block defines no `cdi:Category` class. The value of `cdif:for` is the shared `cdifConceptOrTermOrString` union, so a category is a plain string, a `schema:DefinedTerm`, a `skos:Concept`, or an `@id` reference, typically to a concept of the variable's code list. Full category modelling lives in `cdifEnumerationDomain` / SKOS Concept.

## Usage

The root of this building block validates **any of** a `Statistics`, `CategoryStatistics`, or `StatisticsCollection` node (via `anyOf`). External building blocks compose individual `$defs` (e.g. `cdifStatistics/schema.yaml#/$defs/Statistics`) when only one shape is needed.
