## Optional XAS metadata fields

Genuinely-optional X-ray absorption spectroscopy (XAS) properties layered on `cdifCore`.
This module adds **no requirements** — it documents and permits optional XAS content that
appears only when the corresponding measurements exist. It is composed once by the `xasDocument`
profile alongside the required-constraints module `xasCore`.

### 1. Data-array variables (`schema:variableMeasured`)

Optional `cdi:InstanceVariable` / `schema:PropertyValue` items describing the columns of an
XDI data array. Enforced by this schema when present (as `schema:variableMeasured` items):

`energy`, `i0`, `itrans`, `ifluor`, `irefer`, `mutrans`, `mufluor`, `murefer`,
`normtrans`, `normfluor`, `normrefer`, `chi`, `chi_re`, `chi_im`, `chi_mag`, `chi_pha`,
`k`, `r`, `angle`.

### 2. Beamline-operational parameters (`schema:additionalProperty` on the beamline entity)

Optional `schema:PropertyValue` entries carried on the beamline entity nested inside
`prov:wasGeneratedBy → schema:instrument[… nxs:base_classes/NXinstrument.html]`
(the retired `xas:beamline` is still accepted). Permitted `schema:propertyID`
values (open-world — other propertyIDs are also allowed):

`xas:collimation`, `xas:detectortype`, `xas:energyrange`, `xas:energyresolution`, `xas:flux`,
`xas:focusing`, `xas:harmonicrejection`, `xas:scanmode`, `xas:spotsize`, `xas:website`.

### 3. Sample physico-chemical parameters (`schema:additionalProperty` on the `schema:object` sample)

Optional `schema:PropertyValue` entries carried on the material sample
(`prov:wasGeneratedBy → schema:object`, an `xasSample`). Permitted `schema:propertyID` values
(open-world):

`xas:concentration`, `xas:samplecrystalstructure`, `xas:density`, `xas:eh`, `xas:electricfield`,
`xas:electrochemicalpotential`, `xas:magneticfield`, `xas:magneticmoment`, `xas:opacity`,
`xas:parentsample`, `xas:ph`, `xas:porosity`, `xas:pressure`, `xas:resistivity`,
`xas:samplechemicalcomposition`, `xas:samplematerial`, `xas:samplepreparation`, the NeXus
`NXsample/temperature` field (the retired `xas:temperature` is still accepted), `xas:viscosity`,
`xas:volume`, and the NeXus `NXsample` fields `mass`, `point_group` and `unit_cell`.

### 4. Activity-level parameters (`schema:additionalProperty` on the analysis activity)

Optional `schema:PropertyValue` entries carried on the `prov:wasGeneratedBy` activity itself.
Permitted `schema:propertyID` values (open-world):

`xas:edgeenergy`, `xas:calibrationmethod`, `xas:experimentdocumentation`, `xas:installedoptions`.

> The schema lists the vocabularies of groups 2 to 4 beside the open `propertyID` shape, so they
> document and do not constrain: CDIF is open-world, and a hard constraint on `propertyID` would
> wrongly reject other valid additional properties. The vocabularies above are the recommended
> XAS `propertyID`s.
