# CDIF normative JSON-LD context

`cdif-context-2.0.jsonld` is the normative table of namespace prefixes for CDIF 2.0
metadata records: the IRI each shared prefix MUST be bound to wherever a record declares it.

**Records do not reference this file.** A CDIF record spells its `@context` out inline, as a
JSON object, so it is self-contained and needs no network fetch to be read. The schemas enforce
that form. This file states which IRI each shared prefix stands for. The JSON Schema `const`
pins on `@context` in `_sources/**/schema.yaml` must agree with it, and
`tools/check_context_pins.py` checks that they do.

What the pins mean for a record:

- A record that declares one of these prefixes must bind it to the IRI given here. A record
  that binds `cdif` to `https://cdif.org/0.1/` fails, because its `cdif:` terms would expand
  to IRIs no CDIF shape targets, and SHACL would report nothing.
- Which prefixes a record must declare is set per profile: `cdifCore` requires `schema`,
  `dcterms`, `dcat` and `prov`, and the codelist and concept-scheme profiles require `skos`.
  Declare every other prefix the record uses.
- `schema` is `http://schema.org/`, not `https://schema.org/`. The two are different IRIs,
  and many generators emit the https form; a record binding it fails the `cdifCore` pin, and
  under it `schema:Dataset` would expand to a term no CDIF shape targets.
- Prefixes not in this table (`ex:`, `ada:`, a project's own vocabulary) are allowed and
  unconstrained here. Domain profiles pin their own: `xasDocument` pins `xas` and `nxs`,
  `cdifNIAID` pins `bios`, `nde` and `cdifniaid`, `cdifAccess` pins `cdifa1`.

Changing a binding here is a breaking change for every record that uses the prefix. Add a
prefix when a schema starts using it; `check_context_pins.py` reports any prefix a profile
uses that neither this table nor that profile pins.
