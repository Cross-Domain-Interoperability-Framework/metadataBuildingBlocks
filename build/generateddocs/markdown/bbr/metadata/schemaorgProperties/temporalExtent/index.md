
# Temporal Extent properites (Schema)

`cdif.bbr.metadata.schemaorgProperties.temporalExtent` *v0.1*

Schema defining metadata elements to document the temporal extent applicable to the described resource. Defines properties: @type, schema:description, time:intervalStartedBy, time:intervalFinishedBy, @context, time:hasBeginning, time:hasEnd.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

## Temporal extent properties

Defines a set of properties for use describing a the temporal extent related to a resource, for the schema.org implementation of the [Cross Domain Interoperability Framework](https://cross-domain-interoperability-framework.github.io/cdifbook/metadata/schemaorgimplementation.html#implementation-of-metadata-content-items) (CDIF) discovery profile. The schema allows a string value (consistent with expected type for schema.org temporalCoverage), or use of w3c time temporalInterval. The temporalInterval implemenation adds a schema:description property to allow text description of the interval, including information about determination method and uncertainty. 

If a document declares conformance with a profile that includes a schema:temporalCoverage property, and a schema:temporalCoverage property is present in the document, the processor should look for an ISO8601 string value, or a  time:ProperInterval object, and if that's present, then look for a description (string), or either time:intervalStartedBy/intervalEndedBy (with URIs that mean something) or time:hasBeginning/hasEnd, with numeric values and a reference system so they know how to interpret the values.  Lots of other owl time elements might be floating around, and if the processor is inclined, they might try and do something with those, but by default they just ignore them. If a temporalCoverage value object is not rdf:typed time:ProperInterval, the json validator will throw an error. Currently there isn't a regex in the schema to test ISO8601 conformance for the string, so any string will validate.

The interval forms: bounds that are named eras (`time:intervalStartedBy` / `time:intervalFinishedBy`), bounds that are numeric ages (`time:hasBeginning` / `time:hasEnd` with a `time:TimePosition`), and bounds that are calendar dates (`time:hasBeginning` / `time:hasEnd` as a `time:Instant` with `time:inXSDDate`). `schema:description` may be given with any of the three. The calendar form is the object version of an ISO 8601 interval such as `2008-07-15/2011-07-15`, for an interval that needs a description; the string form cannot carry one.

## Examples

### Example Temporal extent.
Example temporal extent instance, interval defined by time positions in m.y.b.p.
#### json
```json
{
  "@context": {
    "time": "http://www.w3.org/2006/time#",
    "schema": "http://schema.org/"
  },
  "@type": [
    "time:ProperInterval"
  ],
  "schema:description": "Description of the time interval",
  "time:hasBeginning": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 52
    }
  },
  "time:hasEnd": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 29
    }
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org",
      "time": "http://www.w3.org/2006/time#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/context.jsonld",
    {
      "time": "http://www.w3.org/2006/time#",
      "schema": "http://schema.org/"
    }
  ],
  "@type": [
    "time:ProperInterval"
  ],
  "schema:description": "Description of the time interval",
  "time:hasBeginning": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 52
    }
  },
  "time:hasEnd": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 29
    }
  }
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a time:ProperInterval ;
    schema1:description "Description of the time interval" ;
    time:hasBeginning [ a time:Instant ;
            time:inTimePosition [ a time:TimePosition ;
                    time:hasTRS "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime" ;
                    time:numericPosition 52 ] ] ;
    time:hasEnd [ a time:Instant ;
            time:inTimePosition [ a time:TimePosition ;
                    time:hasTRS "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime" ;
                    time:numericPosition 29 ] ] .


```


### Complete temporal extent example.
Temporal extent instance exercising all properties across the ordinal era
and numeric age options: description, intervalStartedBy, intervalFinishedBy,
hasBeginning/hasEnd with TimePosition (hasTRS, numericPosition).
#### json
```json
{
  "@context": {
    "time": "http://www.w3.org/2006/time#",
    "schema": "http://schema.org/"
  },
  "@type": ["time:ProperInterval"],
  "schema:description": "Late Cretaceous to early Paleogene interval, approximately 72 to 56 million years before present",
  "time:intervalStartedBy": {"@id": "http://resource.geosciml.org/classifier/ics/ischart/Maastrichtian"},
  "time:intervalFinishedBy": {"@id": "http://resource.geosciml.org/classifier/ics/ischart/Thanetian"},
  "time:hasBeginning": {
    "@type": ["time:Instant"],
    "time:inTimePosition": {
      "@type": ["time:TimePosition"],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 72.1
    }
  },
  "time:hasEnd": {
    "@type": ["time:Instant"],
    "time:inTimePosition": {
      "@type": ["time:TimePosition"],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 56.0
    }
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "time": "http://www.w3.org/2006/time#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/context.jsonld",
    {
      "time": "http://www.w3.org/2006/time#",
      "schema": "http://schema.org/"
    }
  ],
  "@type": [
    "time:ProperInterval"
  ],
  "schema:description": "Late Cretaceous to early Paleogene interval, approximately 72 to 56 million years before present",
  "time:intervalStartedBy": {
    "@id": "http://resource.geosciml.org/classifier/ics/ischart/Maastrichtian"
  },
  "time:intervalFinishedBy": {
    "@id": "http://resource.geosciml.org/classifier/ics/ischart/Thanetian"
  },
  "time:hasBeginning": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 72.1
    }
  },
  "time:hasEnd": {
    "@type": [
      "time:Instant"
    ],
    "time:inTimePosition": {
      "@type": [
        "time:TimePosition"
      ],
      "time:hasTRS": "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime",
      "time:numericPosition": 56.0
    }
  }
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .
@prefix time: <http://www.w3.org/2006/time#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

[] a time:ProperInterval ;
    schema1:description "Late Cretaceous to early Paleogene interval, approximately 72 to 56 million years before present" ;
    time:hasBeginning [ a time:Instant ;
            time:inTimePosition [ a time:TimePosition ;
                    time:hasTRS "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime" ;
                    time:numericPosition 7.21e+01 ] ] ;
    time:hasEnd [ a time:Instant ;
            time:inTimePosition [ a time:TimePosition ;
                    time:hasTRS "http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime" ;
                    time:numericPosition 5.6e+01 ] ] ;
    time:intervalFinishedBy <http://resource.geosciml.org/classifier/ics/ischart/Thanetian> ;
    time:intervalStartedBy <http://resource.geosciml.org/classifier/ics/ischart/Maastrichtian> .


```


### Calendar-date temporal extent with a description.
A proper interval with calendar date bounds (time:inXSDDate), the object form
of an ISO 8601 interval such as 2008-07-15/2011-07-15, carrying a description.
From NICHD DASH record nichd_dash_dataset_1132, as the NIAID Data Discovery
Portal gives it: a collection period, described by its nde:temporalType.
#### json
```json
{
  "@context": {
    "schema": "http://schema.org/",
    "time": "http://www.w3.org/2006/time#"
  },
  "@type": [
    "time:ProperInterval"
  ],
  "schema:description": "nde:temporalType: collection",
  "time:hasBeginning": {
    "@type": [
      "time:Instant"
    ],
    "time:inXSDDate": "2008-07-15"
  },
  "time:hasEnd": {
    "@type": [
      "time:Instant"
    ],
    "time:inXSDDate": "2011-07-15"
  }
}

```

#### jsonld
```jsonld
{
  "@context": [
    {
      "schema": "http://schema.org/",
      "time": "http://www.w3.org/2006/time#"
    },
    "https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/context.jsonld",
    {
      "schema": "http://schema.org/",
      "time": "http://www.w3.org/2006/time#"
    }
  ],
  "@type": [
    "time:ProperInterval"
  ],
  "schema:description": "nde:temporalType: collection",
  "time:hasBeginning": {
    "@type": [
      "time:Instant"
    ],
    "time:inXSDDate": "2008-07-15"
  },
  "time:hasEnd": {
    "@type": [
      "time:Instant"
    ],
    "time:inXSDDate": "2011-07-15"
  }
}
```

#### ttl
```ttl
@prefix schema1: <http://schema.org/> .
@prefix time: <http://www.w3.org/2006/time#> .

[] a time:ProperInterval ;
    schema1:description "nde:temporalType: collection" ;
    time:hasBeginning [ a time:Instant ;
            time:inXSDDate "2008-07-15" ] ;
    time:hasEnd [ a time:Instant ;
            time:inXSDDate "2011-07-15" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
description: 'The time interval during which data was collected or observations were
  made; or a time period that an activity or collection is linked to intellectually
  or thematically (for example, 1997 to 1998; the 18th century) (see https://documentation.ardc.edu.au/display/DOC/Temporal+coverage).
  For documentation of Earth Science, Paleobiology or Paleontology datasets, we are
  interested in the second case-- the time period that data are linked to thematically.
  NOTE-- context must include "time": "http://www.w3.org/2006/time#"}'
properties:
  schema:description:
    type: string
    description: free text description of the temporal extent. Declared here rather
      than in one interval form so that any object form below may carry it; the plain
      ISO 8601 string form cannot.
    x-jsonld-id: http://schema.org/description
  time:intervalStartedBy:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://www.w3.org/2006/time#intervalStartedBy
  time:intervalFinishedBy:
    $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
    x-jsonld-id: http://www.w3.org/2006/time#intervalFinishedBy
anyOf:
- type: object
  description: a w3c time proper interval with bounds that are named time ordinal
    eras with identifier, e.g. geologic age. This is a SOSO schema.org extension
  properties:
    '@type':
      default:
      - time:ProperInterval
      type: array
      items:
        type: string
      contains:
        const: time:ProperInterval
      minItems: 1
    time:intervalStartedBy:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      description: 'reference to the named time ordinal era that is the older bound
        of the interval, e.g. {''@id'': ''isc:LowerDevonian''}'
      x-jsonld-id: http://www.w3.org/2006/time#intervalStartedBy
    time:intervalFinishedBy:
      $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
      description: 'reference to the named time ordinal era that is the younger bound
        of the interval, e.g. {''@id'': ''isc:LowerDevonian''}'
      x-jsonld-id: http://www.w3.org/2006/time#intervalFinishedBy
    time:hasBeginning:
      $ref: '#/$defs/instant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasBeginning
    time:hasEnd:
      $ref: '#/$defs/instant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasEnd
  required:
  - '@type'
  anyOf:
  - required:
    - time:intervalStartedBy
  - required:
    - time:intervalFinishedBy
- type: object
  description: a w3c time proper interval with bounds that numeric ages.
  properties:
    '@context':
      type: object
      properties:
        time:
          type: string
          const: http://www.w3.org/2006/time#
        schema:
          type: string
          const: http://schema.org/
      required:
      - time
      - schema
      additionalProperties: true
      description: Optional. If given, must bind time to http://www.w3.org/2006/time#
        and schema to http://schema.org/; other prefixes may also be declared.
    '@type':
      default:
      - time:ProperInterval
      type: array
      items:
        type: string
      contains:
        const: time:ProperInterval
      minItems: 1
    time:hasBeginning:
      $ref: '#/$defs/numericInstant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasBeginning
    time:hasEnd:
      $ref: '#/$defs/numericInstant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasEnd
  required:
  - '@type'
  anyOf:
  - required:
    - time:hasBeginning
  - required:
    - time:hasEnd
- type: object
  description: a w3c time proper interval with calendar date bounds, each a time:Instant
    giving its date as time:inXSDDate (an xsd:date, YYYY-MM-DD). The object form of
    a calendar interval, for when the interval needs a description, which the ISO
    8601 string form below cannot carry.
  properties:
    '@type':
      default:
      - time:ProperInterval
      type: array
      items:
        type: string
      contains:
        const: time:ProperInterval
      minItems: 1
    time:hasBeginning:
      $ref: '#/$defs/calendarInstant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasBeginning
    time:hasEnd:
      $ref: '#/$defs/calendarInstant_type'
      x-jsonld-id: http://www.w3.org/2006/time#hasEnd
  required:
  - '@type'
  anyOf:
  - required:
    - time:hasBeginning
  - required:
    - time:hasEnd
- type: string
  description: Simple ISO8601 encoding of calendar date, dateTime, or time interval
    with calendar date bounds
$defs:
  instant_type:
    anyOf:
    - $ref: '#/$defs/numericInstant_type'
    - $ref: '#/$defs/calendarInstant_type'
  numericInstant_type:
    type: object
    properties:
      '@type':
        type: array
        items:
          type: string
        contains:
          const: time:Instant
        minItems: 1
      time:inTimePosition:
        $ref: '#/$defs/timePosition_type'
        x-jsonld-id: http://www.w3.org/2006/time#inTimePosition
    required:
    - '@type'
    - time:inTimePosition
  calendarInstant_type:
    type: object
    properties:
      '@type':
        default:
        - time:Instant
        type: array
        items:
          type: string
        contains:
          const: time:Instant
        minItems: 1
      time:inXSDDate:
        type: string
        description: the date of the instant, as an xsd:date
        pattern: ^-?\d{4,}-\d{2}-\d{2}(Z|[+-]\d{2}:\d{2})?$
        x-jsonld-id: http://www.w3.org/2006/time#inXSDDate
    required:
    - '@type'
    - time:inXSDDate
  timePosition_type:
    type: object
    properties:
      '@type':
        default:
        - time:TimePosition
        type: array
        items:
          type: string
        contains:
          const: time:TimePosition
        minItems: 1
      time:hasTRS:
        description: 'identifier for a temporal reference system, as a URI string
          or an object reference ({"@id": ...}), matching the SHACL rule and the guide
          (review IG-1.2-hasTRS); default is million years before present as a decimal
          number'
        anyOf:
        - type: string
          format: uri
          pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$
        - $ref: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/cdifDataType/objectReference/schema.yaml
        default: http://www.opengis.net/def/crs/OGC/0/ChronometricGeologicTime
        x-jsonld-id: http://www.w3.org/2006/time#hasTRS
      time:numericPosition:
        type: number
        x-jsonld-id: http://www.w3.org/2006/time#numericPosition
    required:
    - '@type'
    - time:hasTRS
    - time:numericPosition
x-jsonld-prefixes:
  schema: http://schema.org/
  time: http://www.w3.org/2006/time#
x-bblocks-metadata:
  itemIdentifier: cdif.bbr.metadata.schemaorgProperties.temporalExtent
  register: https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-16'

```

Links to the schema:

* YAML version: [schema.yaml](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/schema.json)
* JSON version: [schema.json](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "schema": "http://schema.org/",
    "time": "http://www.w3.org/2006/time#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/annotated/bbr/metadata/schemaorgProperties/temporalExtent/context.jsonld)

## Sources

* [schema.org](https://schema.org/Person)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks)
* Path: `_sources/schemaorgProperties/temporalExtent`

