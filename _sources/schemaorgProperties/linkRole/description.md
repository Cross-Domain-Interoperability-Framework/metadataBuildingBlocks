# Link Role

A typed link. `schema:linkRelationship` names how the target relates to the
subject; `schema:target` carries the `schema:EntryPoint` being linked to.

## When to use this, and when not to

Use `linkRole` where the **relationship is the point** -- "the canonical version
of this", "the download endpoint for this". Use
[`labeledLink`](../labeledLink/) where the value is simply **a work at a URL**:
a license, a terms-of-service document, a manual. A license is a work, not a
role, and wrapping one in a Role forces every consumer through an indirection to
reach the document itself.

That division is why this block does not replace `labeledLink`. In the corpus,
`schema:license` and `schema:conditionsOfAccess` appear 36 times as plain strings
or `CreativeWork`s and never as a `LinkRole`.

## A target without a web address

`schema:target` gives a `schema:url`, a `schema:name`, or both. A name alone is
for a target that has no address to give, such as a cited work known only by its
bibliographic description. A target with neither says nothing and is rejected.

## Consumers

`cdifCore` and `schemaorgProperties/instrument` both reference this block for
`schema:relatedLink`, so the property has one shape whichever node holds it.
