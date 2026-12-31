# CDIF Variable Relationship

A **DDI-CDI Variable Relationship** states that one variable stands in a named relation to another: it corrects it, qualifies it, is its uncertainty, or is derived from it. DDI-CDI defines it as a "Relationship between any variables in the variable cascade (conceptual, represented, instance), based on an ordered relation."

The relationship is directed. Read it as **source — semantics → target**:

| source | `cdif:semantics` | target |
|---|---|---|
| absorption correction factor for carbon | corrects | carbon k-ratio |
| 1-sigma error of the 87Sr/86Sr ratio | is the uncertainty of | 87Sr/86Sr ratio |
| detection limit for Fe | is the detection limit of | Fe mass fraction |

Use it where the relation is a fact about the VARIABLES and holds wherever they are used, for example in a variable registry. Where the relation is a fact about one dataset's columns, an attribute variable's `cdif:qualifies` (on `cdi:InstanceVariable` and on `cdi:AttributeComponent`) already says it; the two do not conflict.

## Structure

A `cdi:VariableRelationship` carries:

| Property | Required | Notes |
|---|---|---|
| `@type` | required | Must include `cdi:VariableRelationship`. |
| `@id` | recommended | Identifier for the relationship node. |
| `schema:identifier` | optional | DDI-CDI `identifier`. |
| `cdif:semantics` | **required** | The type of the relation, read from source to target: a string, an `@id` reference, a `schema:DefinedTerm` or an inline `skos:Concept` (`cdifConceptOrTermOrString`). One value. |
| `cdif:hasSourceVariable` | **required** | One variable, as a single object: inline `cdifRepresentedVariable` or `cdifInstanceVariable`, or an `@id` reference. |
| `cdif:hasTargetVariable` | **required** | One variable, same forms. |

A relationship has exactly one source and one target. A relation among several variables is stated as several relationships: three correction factors that all apply to one measured ratio are three relationships, each with that ratio as its target.

## Differences from DDI-CDI

- DDI-CDI leaves `semantics`, the source and the target all optional (0..1, 0..\*, 0..\*). CDIF requires all three: a relationship with no type or with one end missing says nothing a consumer can use.
- DDI-CDI allows several sources and several targets on one relationship, noting that the target "can be realized as a collection to support tuples". CDIF allows one of each, so what a relationship asserts does not depend on how a set of ends is read.
- DDI-CDI names both ends `hasSource` and `hasTarget` on several relationship classes. CDIF names the target class, as it does for `isDefinedBy` and `has`: `cdif:hasSourceVariable`, `cdif:hasTargetVariable`.
- DDI-CDI attaches a relationship to a `VariableCollectionStructure`. CDIF has no such block, so the relationship is a node of its own.
