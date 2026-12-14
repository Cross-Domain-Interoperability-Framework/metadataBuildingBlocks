## Quality measure properties

Defines a set of properties for use describing a data quality measurement for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.

A quality measurement pairs the measure that was applied (`dqv:isMeasurementOf`) with the result it produced (`dqv:value`). The measure is an array; each item may be a name string, an IRI reference, a `schema:DefinedTerm` or a `skos:Concept` from a quality-measure vocabulary such as ISO 19157. The result (`dqv:value`) is one value: a string, or an IRI reference, a `schema:DefinedTerm` or a `skos:Concept` for a result taken from a vocabulary. It is not a number.
