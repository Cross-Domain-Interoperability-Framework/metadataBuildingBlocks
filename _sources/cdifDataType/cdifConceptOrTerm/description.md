## CDIF Concept or Term

A shared union shape used wherever a CDIF property accepts a controlled-vocabulary value. The property's value can be:

1. **A SKOS concept referenced by URI** — an object carrying just an `@id` pointing at a `skos:Concept` in some published vocabulary.
2. **A `schema:DefinedTerm`** — the schema.org DefinedTerm shape inherited from the `schemaorgProperties/definedTerm` building block, used to inline name/identifier/termCode alongside a `inDefinedTermSet` pointer.
3. **An inline `skos:Concept`** — the `Concept` shape from [skosProperties/skosConcept](../../skosProperties/skosConcept/), used to inline a complete concept definition (preferred label, definition, broader/narrower, etc.) directly in the metadata record. The shape requires `skos:definition` and `skos:inScheme`.

### When to use

`$ref` this building block from any property that accepts a concept-or-term value. Every CDIF building block that needs one should reference this single definition rather than redefining it locally.
