## XAS Analysis Event Activity

Extends the [cdifProvActivity](../../cdifDataType/cdifProvActivity/) building block with X-ray Absorption Spectroscopy (XAS)-specific provenance activity typing and properties.

### Key features

- **Activity typing** — requires `schema:additionalType` to include `{"@id": "xas:analysisevent"}`, which distinguishes an XAS analysis activity from generic provenance.
- **XAS facility location** — `schema:location` references an [xasFacility](../xasFacility/) describing the synchrotron or laboratory where the analysis was performed.
- **Sample object** — `schema:object` references an [xasSample](../xasSample/) describing the sample being analyzed (following the Ocean Info Hub recommendation).
- **XAS-specific instruments** — `schema:instrument` items are [xasInstrument](../xasInstrument/) descriptions (or `{@id}` references), each its own item told apart by `schema:additionalType`. Two are required: one classified as an NXinstrument (the beamline, with a `schema:name`) and one classified `xas:xraymonochromator` carrying the `xas:dspacing` property with a value.
- **XAS additional properties** — `schema:additionalProperty` takes the base additionalProperty shape; the XAS property IDs for the activity (`xas:edgeenergy`, `xas:calibrationmethod`, `xas:experimentdocumentation`, `xas:installedoptions`) are listed in [xasOptional](../xasOptional/).
