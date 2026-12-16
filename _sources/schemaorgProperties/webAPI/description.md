## WebAPI properties

Documents a web service API endpoint using the schema.org WebAPI pattern. Specifies service type, terms of service, machine-readable documentation, and potential actions.

### Defined properties

- **@type** — must include schema:WebAPI
- **schema:serviceType** — kind(s) of service: an array, each item a string, a DefinedTerm, a `skos:Concept` or a resolvable identifier
- **schema:termsOfService** — description of access privileges required (an array; each item a string, an `@id` reference or a labeled link)
- **schema:documentation** — machine-actionable description of the service (e.g. OpenAPI, OGC Capabilities documents)
- **schema:potentialAction** — actions that can be invoked via the API

### Dependencies

- [labeledLink](../labeledLink/) — a resolvable URL with an optional name and
  description, plus the optional DCAT relation surface (`dcat:hadRole`,
  `dcterms:relation`).
- [definedTerm](../definedTerm/) — controlled vocabulary term for service type
- [action](../action/) — action definitions for potentialAction
