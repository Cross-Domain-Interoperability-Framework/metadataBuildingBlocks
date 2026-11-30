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
