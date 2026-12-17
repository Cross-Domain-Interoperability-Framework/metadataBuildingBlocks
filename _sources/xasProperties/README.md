# xasProperties

Building blocks for describing **X-ray Absorption Spectroscopy (XAS)** datasets in the CDIF
schema.org / JSON-LD implementation. These compose into the
[`xasDocument`](../profiles/cdifCompositeProfile/xasDocument/) composite profile.

## Building blocks

| Block | Role |
|-------|------|
| [`xasCore`](xasCore/) | **XAS mandatory tier.** Required XAS constraints layered on `cdifCore`: `@type` requires `Dataset` (`Product` optional), a required `prov:wasGeneratedBy` with at least one analysis activity whose `schema:instrument` carries an `xas:source` and an `xas:xraymonochromator`, XDI- or NeXus-conformant distribution, required measurementTechnique DefinedTerms, and the `schema:object` sample. |
| [`xasOptional`](xasOptional/) | **XAS optional tier.** Genuinely-optional XAS fields — data-array `schema:variableMeasured` InstanceVariables plus documented beamline-operational and sample physico-chemical `additionalProperty` vocabularies. No requirements. |
| [`xasSample`](xasSample/) | Material sample that is the `schema:object` (target) of an XAS analysis; `schema:Thing`+`schema:Product` typed with `MaterialSample` + iSample `additionalType`. |
| [`xasInstrument`](xasInstrument/) | XAS instrument / instrument system (extends the generic `instrument` block; requires `wd:Q3099911` scientific-instrument `additionalType`). |
| [`xasFacility`](xasFacility/) | The facility (a `schema:Place` whose `schema:additionalType` includes `xas:facility`, e.g. a synchrotron) where data is acquired; carried as `schema:location` on the analysis event. |
| [`xasGeneratedBy`](xasGeneratedBy/) | XAS analysis activity — classified `xas:analysisevent` in `schema:additionalType`, extends `cdifProvActivity` with the facility, sample object, and instrument wrappers. |

> `xasXdiTabularTextDataset` was retired to [`../../archive/`](../../archive/) — it was unwired
> from any profile and modeled data structure with the DDI-CDI `cdi:` vocabulary rather than the
> CDIF `cdif:hasPhysicalMapping` convention.

## Conformance tiers

XAS defines one conformance tier (there is no "discovery" tier):

| Tier | Block | URI |
|------|-------|-----|
| Mandatory | `xasCore` | `https://w3id.org/cdif/xasCore/1.2` |

`xasOptional` is a module, not a conformance tier. Its URI
`https://w3id.org/cdif/xasOptional/1.2` is no longer claimed by anything: the
module declares no required content, so conformance to it is vacuous and
undetectable (2026-09-08).

Both resolve through w3id (see the [CDIF w3id redirects](https://github.com/perma-id/w3id.org/tree/master/cdif))
to these live `_sources` files.

## Namespaces

| Prefix | IRI |
|--------|-----|
| `xas` | `https://w3id.org/cdif/xas/` |
| `nxs` | `https://manual.nexusformat.org/classes/` |
| `wd` | `https://www.wikidata.org/entity/` |

**Version:** 1.0 · **Maturity:** stable
