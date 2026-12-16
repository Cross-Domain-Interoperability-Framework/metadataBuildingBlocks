## CDIF Concept or Term or String

A shared union shape used wherever a CDIF property accepts **either a controlled-vocabulary value or a plain string label**. The value can be any of:

1. **A plain string** — a legacy or single-word label not (yet) bound to a controlled vocabulary. Consumers should treat it as an opaque label, not a URI or notation.
2. **A SKOS concept referenced by URI** — an object carrying just an `@id` pointing at a `skos:Concept` in some published vocabulary.
3. **A `schema:DefinedTerm`** — the schema.org DefinedTerm shape (`schemaorgProperties/definedTerm`), used to inline `name` / `identifier` / `termCode` alongside an `inDefinedTermSet` pointer.
4. **An inline `skos:Concept`** — the `Concept` shape from [skosProperties/skosConcept](../../skosProperties/skosConcept/), used to inline a complete concept definition (preferred label, alternate labels, definition, broader/narrower, etc.).

The last three branches are inherited from [`cdifConceptOrTerm`](../cdifConceptOrTerm/) — this building block wraps that union with the plain-string alternative.

### When to use

`$ref` this building block from any property that accepts either a plain string or a concept-or-term value.

A single shared shape keeps the JSON Schema surface simple, standardizes the accepted value set, and gives an XMI→JSON generator a single named union type to recognize.
