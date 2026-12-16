
# CDIF Bioschemas Properties (Schema)

`cdif.bbr.metadata.bioschemasProperties.cdifBioschemasProperties` *v0.1*

Bioschemas classes and properties for describing laboratory workflow provenance in CDIF metadata. Defines types from the Bioschemas and ARC Workflow Run RO-Crate profiles: bios:LabProcess (lab process execution), bios:LabProtocol (lab methodology), bios:Sample (physical sample), bios:FormalParameter (workflow parameter definition), bios:ComputationalWorkflow (computational workflow definition). Properties: bios:executesLabProtocol (link process to protocol), bios:parameterValue (actual parameter settings), bios:labEquipment (lab instruments on protocol), bios:computationalTool (software tools on protocol), bios:reagent (materials used). Based on the ARC Workflow Run RO-Crate profile (https://github.com/nfdi4plants/arc-wr-ro-crate-profile).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## CDIF Bioschemas Properties

This building block defines Bioschemas classes and properties for describing laboratory workflow provenance within the CDIF metadata framework. It draws from the [Bioschemas](https://bioschemas.org/) vocabulary and the [ARC Workflow Run RO-Crate profile](https://github.com/nfdi4plants/arc-wr-ro-crate-profile).

### Namespace

All Bioschemas types and properties use the `bios:` prefix:

```
bios: https://bioschemas.org/
```

### Classes

| Class | Description | cdifProvActivity Mapping |
|---|---|---|
| `bios:LabProcess` | A laboratory process execution | `schema:additionalType` on `["schema:Action", "prov:Activity"]` |
| `bios:LabProtocol` | Methodology describing how a lab process should be carried out | `schema:HowTo` via `schema:actionProcess` |
| `bios:Sample` | A physical or material sample | `schema:Thing` with `schema:additionalType: ["bios:Sample"]` |
| `bios:FormalParameter` | Expected input/output definition for a workflow | `schema:MediaObject` with `schema:additionalType: ["bios:FormalParameter"]` |
| `bios:ComputationalWorkflow` | A computational workflow definition | `schema:SoftwareApplication` with `schema:additionalType: ["bios:ComputationalWorkflow"]` |

### Properties

| Property | Domain | Range | Description |
|---|---|---|---|
| `bios:executesLabProtocol` | `bios:LabProcess` | `bios:LabProtocol` | Links a process execution to the protocol it follows |
| `bios:parameterValue` | `bios:LabProcess` | `schema:PropertyValue` | Actual parameter settings used during execution |
| `bios:labEquipment` | `bios:LabProtocol` | `schema:DefinedTerm` | Laboratory instruments and equipment |
| `bios:computationalTool` | `bios:LabProtocol` | `schema:SoftwareApplication` | Software tools used in the protocol |
| `bios:reagent` | `bios:LabProtocol` | `schema:Thing` | Materials or chemical substances used |

### Relationship to cdifProvActivity

This building block extends cdifProvActivity for laboratory analytical workflows. A cdifProvActivity activity node with Bioschemas extensions looks like:

```json
{
  "@type": ["schema:Action", "prov:Activity"],
  "schema:additionalType": ["schema:CreateAction", "bios:LabProcess"],
  "schema:name": "Flash pyrolysis at 600°C",
  "bios:executesLabProtocol": {
    "@type": ["schema:HowTo"],
    "schema:additionalType": ["bios:LabProtocol"],
    "schema:name": "Flash pyrolysis protocol",
    "bios:labEquipment": [...]
  },
  "schema:actionProcess": {"@id": "#protocol-ref"},
  "bios:parameterValue": [
    {
      "@type": "schema:PropertyValue",
      "schema:name": "Target temperature",
      "schema:value": 600,
      "schema:unitText": "°C"
    }
  ],
  "schema:additionalProperty": [...]
}
```

The `bios:executesLabProtocol` property parallels `schema:actionProcess` — both point to the methodology, but the Bioschemas property preserves the specific lab protocol semantics from the ARC profile.

### Sources

- [ARC Workflow Run RO-Crate Profile](https://github.com/nfdi4plants/arc-wr-ro-crate-profile)
- [Bioschemas LabProcess Profile](https://bioschemas.org/profiles/LabProcess)
- [Bioschemas LabProtocol Profile](https://bioschemas.org/profiles/LabProtocol)
- [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/)

## Examples

### Example Bioschemas Properties
Example showing Bioschemas lab protocol, equipment, tools, and parameter values.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "bios": "https://bioschemas.org/",
    "ex": "https://example.org/"
  },
  "bios:executesLabProtocol": {
    "@type": [
      "bios:LabProtocol"
    ],
    "@id": "ex:protocol-xrf-soil",
    "schema:name": "XRF Soil Analysis Protocol",
    "schema:description": "Standard protocol for X-ray fluorescence analysis of soil samples.",
    "schema:url": "https://example.org/protocols/xrf-soil-v2",
    "bios:labEquipment": [
      {
        "@type": [
          "schema:Thing",
          "schema:DefinedTerm"
        ],
        "@id": "ex:instrument-xrf-001",
        "schema:name": "Bruker S8 Tiger WDXRF Spectrometer",
        "schema:description": "Wavelength-dispersive X-ray fluorescence spectrometer"
      }
    ],
    "bios:computationalTool": [
      {
        "@type": [
          "schema:SoftwareApplication"
        ],
        "@id": "ex:software-spectra-eval",
        "schema:name": "SPECTRA.ELEMENTS",
        "schema:version": "3.1.2",
        "schema:url": "https://example.org/software/spectra-elements"
      }
    ],
    "bios:reagent": [
      "Lithium tetraborate flux (Li2B4O7)"
    ]
  },
  "bios:parameterValue": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:name": "X-ray tube voltage",
      "schema:value": 50,
      "schema:unitText": "kV"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:name": "X-ray tube current",
      "schema:value": 40,
      "schema:unitText": "mA"
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "bios": "https://bioschemas.org/",
      "schema": "http://schema.org/"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/bioschemasProperties/cdifBioschemasProperties/context.jsonld",
    {
      "schema": "http://schema.org/",
      "bios": "https://bioschemas.org/",
      "ex": "https://example.org/"
    }
  ],
  "bios:executesLabProtocol": {
    "@type": [
      "bios:LabProtocol"
    ],
    "@id": "ex:protocol-xrf-soil",
    "schema:name": "XRF Soil Analysis Protocol",
    "schema:description": "Standard protocol for X-ray fluorescence analysis of soil samples.",
    "schema:url": "https://example.org/protocols/xrf-soil-v2",
    "bios:labEquipment": [
      {
        "@type": [
          "schema:Thing",
          "schema:DefinedTerm"
        ],
        "@id": "ex:instrument-xrf-001",
        "schema:name": "Bruker S8 Tiger WDXRF Spectrometer",
        "schema:description": "Wavelength-dispersive X-ray fluorescence spectrometer"
      }
    ],
    "bios:computationalTool": [
      {
        "@type": [
          "schema:SoftwareApplication"
        ],
        "@id": "ex:software-spectra-eval",
        "schema:name": "SPECTRA.ELEMENTS",
        "schema:version": "3.1.2",
        "schema:url": "https://example.org/software/spectra-elements"
      }
    ],
    "bios:reagent": [
      "Lithium tetraborate flux (Li2B4O7)"
    ]
  },
  "bios:parameterValue": [
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:name": "X-ray tube voltage",
      "schema:value": 50,
      "schema:unitText": "kV"
    },
    {
      "@type": [
        "schema:PropertyValue"
      ],
      "schema:name": "X-ray tube current",
      "schema:value": 40,
      "schema:unitText": "mA"
    }
  ]
}
```

#### ttl
```ttl
@prefix bios: <https://bioschemas.org/> .
@prefix ex: <https://example.org/> .
@prefix schema1: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:instrument-xrf-001 a schema1:DefinedTerm,
        schema1:Thing ;
    schema1:description "Wavelength-dispersive X-ray fluorescence spectrometer" ;
    schema1:name "Bruker S8 Tiger WDXRF Spectrometer" .

ex:protocol-xrf-soil a bios:LabProtocol ;
    schema1:description "Standard protocol for X-ray fluorescence analysis of soil samples." ;
    schema1:name "XRF Soil Analysis Protocol" ;
    schema1:url "https://example.org/protocols/xrf-soil-v2" ;
    bios:computationalTool ex:software-spectra-eval ;
    bios:labEquipment ex:instrument-xrf-001 ;
    bios:reagent "Lithium tetraborate flux (Li2B4O7)" .

ex:software-spectra-eval a schema1:SoftwareApplication ;
    schema1:name "SPECTRA.ELEMENTS" ;
    schema1:url "https://example.org/software/spectra-elements" ;
    schema1:version "3.1.2" .

[] bios:executesLabProtocol ex:protocol-xrf-soil ;
    bios:parameterValue [ a schema1:PropertyValue ;
            schema1:name "X-ray tube current" ;
            schema1:unitText "mA" ;
            schema1:value 40 ],
        [ a schema1:PropertyValue ;
            schema1:name "X-ray tube voltage" ;
            schema1:unitText "kV" ;
            schema1:value 50 ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: CDIF Bioschemas Properties
description: Bioschemas classes and properties for laboratory workflow provenance
  in CDIF. Defines types and properties from the Bioschemas vocabulary and the ARC
  Workflow Run RO-Crate profile for describing lab processes, protocols, samples,
  parameters, equipment, and computational tools.
type: object
properties:
  bios:executesLabProtocol:
    description: The laboratory protocol executed by this process. Links a LabProcess
      activity to the LabProtocol it follows. In cdifProvActivity, also mapped to
      schema:actionProcess for compatibility.
    anyOf:
    - $ref: '#/$defs/LabProtocol'
    - description: reference to a LabProtocol defined elsewhere
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://bioschemas.org/executesLabProtocol
  bios:parameterValue:
    description: Actual parameter values used during a lab process execution. Each
      entry is a schema:PropertyValue recording a specific instrument setting or measurement
      condition (temperature, flow rate, scan range, etc.).
    type: array
    items:
      $ref: '#/$defs/ParameterValue'
    x-jsonld-id: https://bioschemas.org/parameterValue
  bios:labEquipment:
    description: Laboratory equipment used in a protocol. Instruments, devices, and
      apparatus employed during the process.
    type: array
    items:
      anyOf:
      - $ref: '#/$defs/LabEquipment'
      - description: reference to equipment defined elsewhere
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://bioschemas.org/labEquipment
  bios:computationalTool:
    description: Software or computational tool used as part of a lab protocol to
      complete a part of it.
    type: array
    items:
      anyOf:
      - $ref: '#/$defs/ComputationalTool'
      - description: reference to a software tool defined elsewhere
        $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: https://bioschemas.org/computationalTool
  bios:reagent:
    description: Materials or chemical substances used in protocol execution.
    type: array
    items:
      anyOf:
      - type: string
        description: name or URI of the reagent
      - type: object
        properties:
          '@id':
            type: string
          schema:name:
            type: string
            x-jsonld-id: http://schema.org/name
          schema:description:
            type: string
            x-jsonld-id: http://schema.org/description
    x-jsonld-id: https://bioschemas.org/reagent
$defs:
  LabProcess:
    type: object
    description: "A Bioschemas LabProcess \u2014 a laboratory process execution. Used
      as an additionalType on a cdifProvActivity activity ([\"schema:Action\", \"prov:Activity\"])
      to indicate that the activity represents a lab process. Carries bios:executesLabProtocol
      to link to the protocol followed and bios:parameterValue for actual instrument
      settings."
    properties:
      '@type':
        type: array
        items:
          type: string
        description: Must include bios:LabProcess as additionalType on the activity
      '@id':
        type: string
      schema:name:
        type: string
        description: Short human-readable description of the execution
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Details of the execution, e.g. command line arguments or notes
        x-jsonld-id: http://schema.org/description
      bios:executesLabProtocol:
        description: The executed protocol
        anyOf:
        - $ref: '#/$defs/LabProtocol'
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://bioschemas.org/executesLabProtocol
      bios:parameterValue:
        type: array
        items:
          $ref: '#/$defs/ParameterValue'
        x-jsonld-id: https://bioschemas.org/parameterValue
    required:
    - '@type'
    - schema:name
  LabProtocol:
    type: object
    description: A Bioschemas LabProtocol describing how a lab process should be carried
      out. Includes equipment, reagents, computational tools, and expected parameters.
      Maps to schema:HowTo in the cdifProvActivity context.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: bios:LabProtocol
        minItems: 1
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of the protocol
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Description of the protocol
        x-jsonld-id: http://schema.org/description
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        description: URL to a published protocol document
        x-jsonld-id: http://schema.org/url
      bios:labEquipment:
        description: Equipment used in this protocol
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/LabEquipment'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://bioschemas.org/labEquipment
      bios:computationalTool:
        description: Software tools used in this protocol
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/ComputationalTool'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: https://bioschemas.org/computationalTool
      bios:reagent:
        description: Reagents or materials used
        type: array
        items:
          anyOf:
          - type: string
          - type: object
            properties:
              '@id':
                type: string
              schema:name:
                type: string
                x-jsonld-id: http://schema.org/name
        x-jsonld-id: https://bioschemas.org/reagent
      schema:intendedUse:
        type: string
        description: The protocol type or intended use as an ontology term or text
        x-jsonld-id: http://schema.org/intendedUse
      schema:measurementMethod:
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        description: The analytical method(s) implemented by this protocol; each a
          string, an @id reference, a schema:DefinedTerm or an inline skos:Concept
        x-jsonld-id: http://schema.org/measurementMethod
      schema:object:
        description: Expected input parameters (FormalParameter references)
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/FormalParameter'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/object
      schema:result:
        description: Expected output parameters (FormalParameter references)
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/FormalParameter'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/result
    required:
    - '@type'
    - schema:name
  Sample:
    type: object
    description: A Bioschemas Sample representing a physical or material entity used
      or produced by lab processes. In cdifProvActivity output, typed as schema:Thing
      with schema:additionalType bios:Sample.
    properties:
      '@type':
        type: array
        items:
          type: string
        minItems: 1
        description: Should include schema:Thing with additionalType bios:Sample
      '@id':
        type: string
      schema:name:
        type: string
        description: Name or label of the sample
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Description of the sample
        x-jsonld-id: http://schema.org/description
      schema:identifier:
        description: Formal sample identifier
        anyOf:
        - type: string
        - type: object
          properties:
            '@type':
              type: array
              items:
                type: string
              minItems: 1
            schema:propertyID:
              anyOf:
              - type: string
              - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
              x-jsonld-id: http://schema.org/propertyID
            schema:value:
              type: string
              x-jsonld-id: http://schema.org/value
          required:
          - '@type'
        x-jsonld-id: http://schema.org/identifier
      schema:additionalProperty:
        type: array
        description: Sample-specific metadata (mass, preparation method, container,
          etc.)
        items:
          $ref: '#/$defs/ParameterValue'
        x-jsonld-id: http://schema.org/additionalProperty
    required:
    - '@type'
    - schema:name
  FormalParameter:
    type: object
    description: A Bioschemas FormalParameter describing the shape and type of inputs
      and outputs of a workflow protocol. Values are realized in process executions
      through bios:parameterValue PropertyValue objects. In cdifProvActivity output,
      mapped to schema:MediaObject with additionalType bios:FormalParameter.
    properties:
      '@type':
        type: array
        items:
          type: string
        minItems: 1
        description: Should include schema:MediaObject with additionalType bios:FormalParameter
      '@id':
        type: string
      schema:name:
        type: string
        description: Name matching the corresponding workflow parameter slot
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Description of what this parameter represents
        x-jsonld-id: http://schema.org/description
      schema:additionalType:
        description: Further type classification (e.g. File, Dataset, PropertyValue,
          DataType)
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml#/$defs/additionalTypeValue
        x-jsonld-id: http://schema.org/additionalType
      schema:encodingFormat:
        description: MIME type or URL for expected data format
        type: array
        items:
          type: string
        x-jsonld-id: http://schema.org/encodingFormat
      schema:defaultValue:
        description: Default value for this parameter
        x-jsonld-id: http://schema.org/defaultValue
    required:
    - '@type'
    - schema:name
  ComputationalWorkflow:
    type: object
    description: A Bioschemas ComputationalWorkflow representing the prospective provenance
      of a computational or hybrid lab-computational workflow. Combined with LabProtocol
      in ARC profiles to bridge computational and laboratory domains. In cdifProvActivity
      output, mapped to schema:SoftwareApplication with additionalType bios:ComputationalWorkflow.
    properties:
      '@type':
        type: array
        items:
          type: string
        description: Should include schema:SoftwareApplication with additionalType
          bios:ComputationalWorkflow
      '@id':
        type: string
      schema:name:
        type: string
        description: Descriptive title of the workflow
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Textual explanation of the workflow
        x-jsonld-id: http://schema.org/description
      schema:version:
        type: string
        description: Version identifier
        x-jsonld-id: http://schema.org/version
      schema:programmingLanguage:
        description: Language(s) or engine(s) for the workflow; each a string, an
          @id reference, a schema:DefinedTerm or an inline skos:Concept
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        x-jsonld-id: http://schema.org/programmingLanguage
      schema:object:
        description: Input FormalParameters
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/FormalParameter'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/object
      schema:result:
        description: Output FormalParameters
        type: array
        items:
          anyOf:
          - $ref: '#/$defs/FormalParameter'
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        x-jsonld-id: http://schema.org/result
      schema:hasPart:
        description: Sub-workflows, sub-protocols, or component tools
        type: array
        items:
          anyOf:
          - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
          - type: object
        x-jsonld-id: http://schema.org/hasPart
    required:
    - '@type'
    - schema:name
  LabEquipment:
    type: object
    description: "Laboratory equipment or instrument described as a schema:DefinedTerm.
      Physical instruments that don't have software versions \u2014 pyrolysis ovens,
      chromatographs, mass spectrometers, etc."
    properties:
      '@type':
        type: array
        items:
          type: string
        minItems: 1
        contains:
          const: schema:Thing
        description: Must include schema:Thing. Typically also includes schema:DefinedTerm.
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of the equipment
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        description: Description including capabilities and specifications
        x-jsonld-id: http://schema.org/description
      schema:identifier:
        description: Serial number or other formal identifier
        anyOf:
        - type: string
        - type: object
        x-jsonld-id: http://schema.org/identifier
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        description: URL to manufacturer or equipment documentation
        x-jsonld-id: http://schema.org/url
    required:
    - '@type'
    - schema:name
  ComputationalTool:
    type: object
    description: A software application used as part of a lab protocol.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:SoftwareApplication
        minItems: 1
      '@id':
        type: string
      schema:name:
        type: string
        x-jsonld-id: http://schema.org/name
      schema:description:
        type: string
        x-jsonld-id: http://schema.org/description
      schema:url:
        type: string
        format: uri
        pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        x-jsonld-id: http://schema.org/url
      schema:version:
        type: string
        x-jsonld-id: http://schema.org/version
    required:
    - '@type'
    - schema:name
  ParameterValue:
    type: object
    description: A schema:PropertyValue recording an actual parameter setting used
      during a lab process execution. Contains the measured or configured value, units,
      and optionally a link back to the FormalParameter definition via schema:propertyID.
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: schema:PropertyValue
        minItems: 1
      '@id':
        type: string
      schema:name:
        type: string
        description: Name of the parameter
        x-jsonld-id: http://schema.org/name
      schema:value:
        description: The actual value (string, number, or boolean)
        anyOf:
        - type: string
        - type: number
        - type: boolean
        x-jsonld-id: http://schema.org/value
      schema:unitText:
        type: string
        description: Unit of measurement (e.g. degrees C, mL/min, mg)
        x-jsonld-id: http://schema.org/unitText
      schema:propertyID:
        description: Link to the FormalParameter definition this value realizes; each
          item a string, an @id reference, a schema:DefinedTerm or an inline skos:Concept
        type: array
        items:
          $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/cdifConceptOrTermOrString/schema.yaml
        x-jsonld-id: http://schema.org/propertyID
    required:
    - '@type'
    - schema:name
x-jsonld-prefixes:
  schema: http://schema.org/
  prov: http://www.w3.org/ns/prov#
  bios: https://bioschemas.org/
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.bioschemasProperties.cdifBioschemasProperties
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/bioschemasProperties/cdifBioschemasProperties/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/bioschemasProperties/cdifBioschemasProperties/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "prov": "http://www.w3.org/ns/prov#",
    "bios": "https://bioschemas.org/",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/bioschemasProperties/cdifBioschemasProperties/context.jsonld)

## Sources

* [ARC Workflow Run RO-Crate Profile](https://github.com/nfdi4plants/arc-wr-ro-crate-profile)
* [Bioschemas LabProcess](https://bioschemas.org/profiles/LabProcess)
* [Bioschemas LabProtocol](https://bioschemas.org/profiles/LabProtocol)
* [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/bioschemasProperties/cdifBioschemasProperties`

