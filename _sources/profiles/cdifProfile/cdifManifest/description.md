## CDIF Manifest

Profile module for **packages**: the resources that make up a dataset, and where to retrieve each
of them. Marks the catalog record as conformant to `https://w3id.org/cdif/manifest/2.0`.

It declares `schema:hasPart` in the two places a package needs it:

- **On the Dataset** — for parts that are independently accessible at their own addresses.
- **On a `schema:distribution` item** — for component files inside an archive (ZIP, etc.) that
  have no address of their own.

Both part shapes carry `schema:about`, so a part that describes another — a codebook, a data
dictionary, a metadata sidecar — can say which one it describes.

`schema:hasPart` belongs to this profile alone. CDIF Core does not declare or check it, on the
dataset or on a distribution, so a record that carries parts without using this profile is not
invalid under CDIF Core: Core does not read the parts.

Carrying `schema:hasPart` in either place is what marks a record as using this profile (the
presence rule in `conformance.json`). A conformance test is to test such a record against this
profile, and the record must declare `https://w3id.org/cdif/manifest/2.0`
(`CDIFManifestConformsToShape`).

### Dataset-level parts

A dataset with direct `schema:hasPart` is a collection: its `@type` includes `schema:Collection`
as well as `schema:Dataset`. A part with parts of its own is typed `schema:Collection` too.

Each part is either an `@id` reference or an inline description with an `@type` that is a
schema.org `CreativeWork` or one of its subclasses. Every inline part must be reachable:

| part | required |
|---|---|
| `schema:Dataset` | `@id`, `@type`, `schema:name`, `schema:identifier`, `schema:license` or `schema:conditionsOfAccess`, and `schema:distribution` or `schema:url` |
| anything else | `@type`, and `schema:url` or `schema:distribution`; `schema:contentUrl` serves on a part typed `schema:DataDownload` |

A `WebAPI` distribution needs `schema:serviceType`, `schema:termsOfService` and a
`schema:potentialAction` with a name and a target. A member dataset needs no catalog record and no
`schema:dateModified`; SHACL recommends a description, creator and keywords for it.

### What it does *not* add

This module **adds no new `schema:distribution` branch.** The base
`schema:distribution` `anyOf [DataDownload, WebAPI]` is contributed by
[cdifCore](../cdifCore/) and is preserved as-is; this module only adds property constraints on top
of it. The previous `cdifProfile/cdifArchive` building block, which held only the `$defs` for
`ArchivePart`, was **merged into this module** — everything now lives here, and there is no
separate archive BB to reference.

### Note on the two `hasPart` positions

The distinction above is load-bearing beyond documentation. `schema:hasPart` carries several
meanings across CDIF, and a SHACL shape selected by `schema:Dataset` will otherwise reach the
component files listed inside an archive distribution and demand an identifier, a licence and a
landing page of each — metadata that cannot exist for a file nobody can fetch separately. A member
dataset of a collection *is* an independently documented resource; a component inside a ZIP is not.
