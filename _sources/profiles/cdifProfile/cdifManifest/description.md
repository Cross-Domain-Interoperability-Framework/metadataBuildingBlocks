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

### hasPart and schema:Collection are equivalent, at every node

A distribution (or a part's own download) that carries `schema:hasPart` **must** be typed
`schema:Collection`, and one typed `schema:Collection` **must** carry `schema:hasPart`. Both
halves, at both nodes.

Only one half was stated at each node before, and they were **opposite halves of the same
biconditional**: the dataset root said `hasPart` implies `schema:Collection`, while a
distribution said `schema:Collection` implies `hasPart`. So a distribution could list member
files and omit the marker — and that gap had a measured cost, because this profile is applied
through `if a distribution is typed schema:Collection`. The ASK in `conformance.json` fires on
`schema:hasPart`, so records in that shape *declared* conformance to a profile the gate never
applied. All 7,888 records of the ADA archive sat there, and so did this repo's own
`exampleCDIFcomplete` — a zip package with five member files and no marker. `tests/type-fail.json`
pins the `@type` requirement; the marker requirement is exercised by the examples, since the
negative-case harness rightly refuses an `@type`-path error as evidence of anything.

### An empty parts list is not a parts list

`schema:hasPart` must hold at least one part, in both positions. That is a
**reconciliation, not a new rule**: SHACL's `CDIFCollectionDownloadHasPartShape` already put
`sh:minCount 1` on a bundle's parts, and an empty JSON array yields no triples, so SHACL
rejected `"schema:hasPart": []` while JSON Schema's `then: required: [schema:hasPart]`
accepted it — the key was present. Which answer a record got depended on which validator
ran.

The dataset root had the mirror of the same disagreement, with the conditional running the
other way: an empty array fired `if required hasPart then @type contains schema:Collection`,
demanding a Collection type of a collection with no members, while `CDIFCollectionTypeShape`
— selected by `?this schema:hasPart ?child` — was never targeted, for want of a child. Both
close the same way, because an empty parts list asserts nothing. `tests/non-empty-fail.json`
pins it.

### Nested containers and file sets

An archive member may itself be a container, and `schema:hasPart` recurses to say so: a
bundle holding a zip that holds the data files describes all three levels in one
structure. Before this a nested container could only be listed as one opaque file, which
is why a downstream profile grew a parallel list of member names and patterns beside it.

A member may also stand for a **set** of files rather than one named file, selected by
glob with `cr:includes` and narrowed by `cr:excludes`. These are Croissant's `cr:FileSet`
properties, borrowed rather than re-minted (`cr:` -> `http://mlcommons.org/croissant/`),
so a Croissant reader can follow a CDIF manifest. Patterns are evaluated from the root of
the container the part sits in; several are unioned, then the excludes are subtracted.
`cr:excludes` without `cr:includes` is rejected -- it would subtract from an empty set.
Croissant's `containedIn` is deliberately not restated: in a manifest the container is the
node the part sits under.

**Write patterns against the names the archive carries.** Measured over 60 packages of one
archive, every record rewrote both `,` and ` ` in a member name to `_`, so a record naming
`16-bit_TIFF.zip` stood for an entry really called `16-bit TIFF.zip`. A glob built from
the rewritten spelling matches nothing, and nothing reports that it matched nothing.

`schema:numberOfItems` carries the member count, and is declared on each node this module
types `schema:Collection`: the dataset, a bundle distribution, a collection part, and an
archive member that is a container or a set. schema.org puts it on an `ItemList`; the
looser domain is accepted deliberately, since no narrower schema.org property carries the
count and a minted `cdif:` synonym would be worse. It is distinct from
`schema:contentSize`, the size in bytes -- for a nested archive the two answer different
questions.

A member count and a glob are both claims about an archive this schema cannot open, so
neither can be checked here. The one glob error JSON Schema *can* see is `cr:excludes`
with no `cr:includes`; whether a pattern matches anything is a fact about the bytes.

### What it does *not* add

This module **adds no new `schema:distribution` branch.** The base
`schema:distribution` `anyOf [DataDownload, WebAPI]` is contributed by
[cdifCore](../cdifCore/) and is preserved as-is; this module only adds property constraints on top
of it.

### Note on the two `hasPart` positions

The distinction above is load-bearing beyond documentation. `schema:hasPart` carries several
meanings across CDIF, and a SHACL shape selected by `schema:Dataset` will otherwise reach the
component files listed inside an archive distribution and demand an identifier, a licence and a
landing page of each — metadata that cannot exist for a file nobody can fetch separately. A member
dataset of a collection *is* an independently documented resource; a component inside a ZIP is not.
