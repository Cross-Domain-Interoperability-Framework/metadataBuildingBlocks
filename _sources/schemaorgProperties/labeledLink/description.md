## Labeled Link properties

Defines a set of properties for use describing a web link (url) with a label to indicate the target, like an html:anchor. For the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile.

A labeled link is a `schema:CreativeWork`: `@type` must contain `schema:CreativeWork`, which is the only type required, and `schema:url` is required. Other types may be listed beside it. A link that also expresses a DCAT relation may add `dcat:Relationship` and carry `dcat:hadRole` and `dcterms:relation`; a node typed `dcat:Relationship` alone is not a labeled link and does not validate against this block.
