#!/usr/bin/env python3
"""
Generate propertyTree_2 worksheets from resolved JSON Schemas.

Walks a resolved schema and produces a spreadsheet tree following the CDIF
property-tree convention:

    col 0: root object type
    col 1: property (depth 0)
    col 2: options  (depth 0)
    col 3: property (depth 1)
    col 4: options  (depth 1)
    ...

Suffix conventions:
    -- string               literal string
    -- string(uri)          string with URI format
    -- string(date)         string with date format
    -- boolean              boolean
    -- number               number
    -- object reference     JSON-LD {@id: ...} reference
    -- object               nested object
    -- CHOICE               anyOf with mixed types
    [...]                   square brackets = array (0..* or 1..*)
"""

import argparse
import datetime
import hashlib
import io
import json
import os
import subprocess
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill

MAX_DEPTH = 6
MAX_COLS = 2 + 2 * MAX_DEPTH  # object col + depth levels * 2

# Bounds the structural recursion over if / then / else and branch unions when
# collecting what a root allOf contributes. Separate from MAX_DEPTH, which bounds
# the rendered tree: cdifDataStructure buries its dataset-level properties five
# applicators down (allOf -> member -> then -> allOf -> anyOf), so a budget of 6
# ran out one level short of them and collected nothing.
APPLICATOR_DEPTH = 12


# ── helpers ──────────────────────────────────────────────────────────────

def get_type_contains(schema):
    """Return the @type contains value, if any."""
    tp = schema.get("properties", {}).get("@type", {})
    return contains_pin(tp)


def contains_pin(schema):
    """The token a `contains` pins on this property, or None.

    Two shapes carry one. A type token pins the value directly
    (`contains: {const: "schema:Organization"}`). A sealed reference pins it through
    the object's @id (`contains: {required: [@id], properties: {@id: {const: ...}}}`),
    which is how the catalog record's `schema:additionalType` requires
    dcat:CatalogRecord -- a load-bearing constraint, since
    ConformanceValidate.extract_conforms_to skips a node that lacks it. Only the
    first shape was read, so the second rendered as a bare [CHOICE] with the pin
    nowhere in the sheet.
    """
    if not isinstance(schema, dict):
        return None
    c = schema.get("contains")
    if not isinstance(c, dict):
        return None
    if "const" in c:
        return c["const"]
    inner = c.get("properties", {})
    if isinstance(inner, dict):
        at_id = inner.get("@id")
        if isinstance(at_id, dict) and "const" in at_id:
            return at_id["const"]
    return None


def type_option_label(schema, tc):
    """The options-column label for a typed object's @type.

    A typed object's @type is not emitted as a property row at all: the pin is
    written into the parent row's options column and @type is then excluded from the
    children, so anything else the @type schema says had nowhere to appear. Where it
    also carries an enum, the other permitted tokens are named here -- Organization
    pins schema:Organization and permits nine subtypes besides.
    """
    label = f"@type -- [string](contains {tc})"
    vals = enum_values(schema.get("properties", {}).get("@type", {})) or []
    others = [v for v in vals if v != tc]
    if others:
        label += " -- permitted also: " + ", ".join(f'"{v}"' for v in others)
    return label


def enum_values(schema):
    """The permitted value list for an array property, looking through items/anyOf.

    A `contains` pin says one token must be present; an enum on the items says which
    tokens are permitted at all. Organization's @type carried both until
    2026-12-16 -- it pinned schema:Organization and permitted nine subtypes
    besides (schema:FundingAgency, schema:Consortium, ...) -- and xasCore's root
    @type still does. Printing the pin alone dropped that list.
    """
    if not isinstance(schema, dict):
        return None
    if isinstance(schema.get("enum"), list):
        return schema["enum"]
    items = schema.get("items")
    if not isinstance(items, dict):
        return None
    if isinstance(items.get("enum"), list):
        return items["enum"]
    for key in ("anyOf", "oneOf"):
        for arm in items.get(key, []) or []:
            if isinstance(arm, dict) and isinstance(arm.get("enum"), list):
                return arm["enum"]
    return None


def is_id_only_object(schema):
    """True if this object schema is just {@id: string}."""
    if schema.get("type") != "object":
        return False
    props = set(schema.get("properties", {}).keys())
    return props <= {"@id"}


def is_lang_tagged_pattern(any_of):
    """Detect the string-or-language-tagged-value pattern."""
    has_string = False
    has_lang = False
    for item in any_of:
        if item.get("type") == "string":
            has_string = True
        elif item.get("type") == "object":
            pkeys = set(item.get("properties", {}).keys())
            if "@value" in pkeys and "@language" in pkeys:
                has_lang = True
        elif item.get("type") == "array":
            sub = item.get("items", {})
            if sub.get("type") == "object":
                pkeys = set(sub.get("properties", {}).keys())
                if "@value" in pkeys and "@language" in pkeys:
                    has_lang = True
            for s in sub.get("anyOf", []):
                if s.get("type") == "object":
                    pkeys = set(s.get("properties", {}).keys())
                    if "@value" in pkeys and "@language" in pkeys:
                        has_lang = True
    return has_string and has_lang


# Internal $defs of the schema currently being walked, for deref().
_DEFS = {}


def deref(schema, _seen=None):
    """Resolve an internal #/$defs/<name> $ref, preserving sibling keywords.

    resolve_schema.py resolves EXTERNAL refs into $defs but leaves the internal ones
    in place -- recursive types are left as cycles by design -- so a composite's
    resolvedSchema.json is full of {"$ref": "#/$defs/Identifier"}. Every function here
    keys on "type", which such a node does not carry, so before this existed they all
    classified as "unknown" (inside an anyOf) or fell through to the bare-name fallback.
    Measured 2026-11-12: 50 unknown cells in CoreDiscovery alone, and schema:identifier
    printing as an unexpanded CHOICE of unknown/string.

    A $ref chain is followed to its end. A cycle, or a name not in $defs, yields the
    sibling keywords alone: a cyclic type cannot be expanded into a finite tree, and
    the caller's own visited_types guard is what stops the recursive ones.
    """
    if not isinstance(schema, dict):
        return schema
    seen = set() if _seen is None else _seen
    while True:
        ref = schema.get("$ref")
        if not isinstance(ref, str) or not ref.startswith("#/$defs/"):
            return schema
        name = ref[len("#/$defs/"):]
        target = _DEFS.get(name)
        if name in seen or not isinstance(target, dict):
            return {k: v for k, v in schema.items() if k != "$ref"}
        seen.add(name)
        # Siblings win: a $ref's own description is more specific than the target's.
        schema = {**target, **{k: v for k, v in schema.items() if k != "$ref"}}


def merge_allof(schema, _depth=0):
    """Shallow-merge an allOf into one schema for display.

    allOf means every member applies, so the useful rendering for a property tree is
    the union of what the members contribute. The members here are a mix: object
    schemas carrying properties, pure constraint refinements carrying none
    (required / contains / if-then), and sometimes one member carrying the union that
    actually defines the value -- cdifComplete's schema:distribution is
    allOf[anyOf[...], required, required]. Measured 2026-11-12: 18 such properties
    across the six composites, schema:distribution, schema:variableMeasured,
    prov:wasGeneratedBy, dcterms:conformsTo and schema:measurementTechnique among
    them, every one printing as a bare name with no type and no children because
    emit_property had no allOf case and fell through to its fallback.

    A conditional member's then / else also contributes its properties, as a union:
    cdifManifest holds an archived file to the tabular or data cube rules through
    if / then, and those rules are the only place the properties are declared.

    This is a DISPLAY merge, not validation semantics: the first member to supply a
    keyword wins, and no attempt is made to intersect two unions. resolve_schema.py
    owns real allOf composition.
    """
    members = schema.get("allOf")
    if not members or _depth >= MAX_DEPTH:
        return schema

    merged = {k: v for k, v in schema.items() if k != "allOf"}
    props = dict(merged.get("properties", {}))
    required = list(merged.get("required", []))
    conditional = []

    for member in members:
        member = deref(member)
        if "allOf" in member:
            member = merge_allof(member, _depth + 1)
        conditional.extend(member[k] for k in ("then", "else") if k in member)
        props.update(member.get("properties", {}))
        required.extend(r for r in member.get("required", [])
                        if r not in required)
        for key in ("type", "contains", "anyOf", "oneOf", "enum", "const",
                    "format", "items"):
            if key not in merged and key in member:
                merged[key] = member[key]

    # After the unconditional members, so a branch refines them and never replaces
    # them. What a branch requires is conditional, so `required` is left alone.
    for branch in conditional:
        branch = merge_allof(deref(branch), _depth + 1)
        for name, sub in branch.get("properties", {}).items():
            if isinstance(sub, dict):  # `false` forbids a property, it adds none
                props[name] = (merge_refinement(props[name], sub)
                               if name in props else sub)

    if props:
        merged["properties"] = props
        merged.setdefault("type", "object")
        for key in ("anyOf", "oneOf"):
            if key in merged:
                merged[key] = place_in_arms(merged[key], props)
    if required:
        merged["required"] = required
    return merged


def place_in_arms(arms, props):
    """Copy properties that sit beside a union into the arm that will show them.

    emit_property reads anyOf / oneOf in preference to properties, so a property left
    beside the union renders nowhere. In a composite, schema:distribution is
    allOf[{anyOf: [download, WebAPI]}, {allOf: [if / then, ...]}], and every tabular
    property was lost this way. A property goes to the object arms that already declare
    it, otherwise to the first object arm, which in those unions is the data download.
    A union with no object arm is returned unchanged.
    """
    resolved = [resolve_node(arm) for arm in arms]
    objects = [i for i, arm in enumerate(resolved)
               if arm.get("properties") and not is_id_only_object(arm)]
    if not objects:
        return arms
    arms = list(arms)
    for name, sub in props.items():
        declaring = [i for i in objects if name in resolved[i]["properties"]]
        for i in declaring or objects[:1]:
            arms[i] = merge_refinement(arms[i], {"properties": {name: sub}})
    return arms


def resolve_node(schema):
    """deref an internal $ref, then flatten an allOf -- the two shapes the walker
    cannot read directly. Applied wherever a schema node is about to be classified.

    A node carrying `properties` and no `type` is an object. merge_allof and
    merge_refinement already setdefault it for the nodes they build; a node that
    reaches here through neither keeps no type at all, and emit_property dispatches
    on `type == "object"`, so it fell through to the bare-name fallback with its
    children unexpanded. cdifAccess is the measured case: it is a refinement module,
    so schema:subjectOf is {properties: {...}} and schema:distribution's items
    likewise, with no type on either -- 6 rows and 8 labels for the whole module
    before this. Not a new classification, just the same default applied one level
    out.
    """
    node = deref(schema)
    if isinstance(node, dict) and ("then" in node or "else" in node):
        # a node's own conditional, as on a union arm that is {type, if, then}:
        # the same thing as an allOf member holding it
        conditional = {k: node[k] for k in ("if", "then", "else") if k in node}
        node = {k: v for k, v in node.items() if k not in conditional}
        node["allOf"] = list(node.get("allOf", [])) + [conditional]
    node = merge_allof(node)
    if isinstance(node, dict) and node.get("type") is None:
        # likewise a node carrying only `items` is an array: a conditional's
        # refinement of schema:potentialAction states nothing else
        for keyword, kind in (("properties", "object"), ("items", "array")):
            if isinstance(node.get(keyword), dict):
                node = dict(node)
                node["type"] = kind
                break
    return node


def merge_refinement(base, extra, _depth=0):
    """Union a conditional's refinement of a property into the property, for display.

    A root allOf member may refine a property that already exists at the root rather
    than introduce a new one, and then the refinement is the only place the inner
    properties appear. cdifDataStructure's else-branch is exactly that: root
    schema:distribution is {type, items:{allOf}} from cdifCore, while the branch adds
    {items:{properties:{cdi:isStructuredBy, schema:hasPart, schema:potentialAction}}}.
    Taking either side alone loses those three.

    Recurses through `properties` and `items`, which are the shapes measured here, and
    takes a keyword from the refinement only where the base does not state it. Like
    merge_allof this is a DISPLAY union, not validation semantics -- it does not
    intersect two unions, and an if/then/else's branches are mutually exclusive in the
    schema while the tree shows what the profile can constrain, so both contribute.
    """
    if not isinstance(base, dict):
        return extra if isinstance(extra, dict) else base
    if not isinstance(extra, dict) or _depth >= APPLICATOR_DEPTH:
        return base

    # The base may hide its shape behind a $ref or an allOf -- root
    # schema:distribution's items is {allOf: [...]}, and the union that defines a
    # distribution only surfaces once that is flattened.
    base = resolve_node(base)
    merged = dict(base)
    if isinstance(extra.get("properties"), dict):
        props = dict(merged.get("properties", {}))
        for name, sub in extra["properties"].items():
            props[name] = (merge_refinement(props[name], sub, _depth + 1)
                           if name in props else sub)
        merged["properties"] = props
        merged.setdefault("type", "object")
    if "items" in extra:
        merged["items"] = merge_refinement(merged.get("items", {}), extra["items"],
                                           _depth + 1)
    # emit_property reads anyOf/oneOf in preference to properties, so a refinement
    # merged only into `properties` renders nowhere. In schema terms the refinement
    # applies whichever arm matches, so it goes into every arm.
    sub = extra.get("properties")
    if isinstance(sub, dict):
        for key in ("anyOf", "oneOf"):
            if isinstance(merged.get(key), list):
                merged[key] = [merge_refinement(arm, {"properties": sub}, _depth + 1)
                               for arm in merged[key]]
    for key in ("type", "contains", "anyOf", "oneOf", "allOf", "enum", "const",
                "format"):
        if key not in merged and key in extra:
            merged[key] = extra[key]
    return merged


def branch_properties(node, _depth=0):
    """Yield every `properties` dict inside a root allOf member.

    A member reached through if / then / else or a branch union carries its properties
    a level or more down, so a walk of the members' own top-level `properties` finds
    nothing in them. That is why the whole data-structure slice was invisible: 8 of
    DiscoveryDataDescriptionStructure's properties and 9 of its $defs
    (DimensionComponent, MeasureComponent, ForeignKey, ...) are reachable only this
    way, and the same 9 in cdifComplete and xasDocument. Measured 2026-11-13.

    `if` is included: it constrains the record as much as its branches do, and in
    practice it names properties the root already has (@type), so it adds nothing
    where the selector is a type token.
    """
    if _depth >= APPLICATOR_DEPTH:
        return
    if isinstance(node, list):
        for item in node:
            for found in branch_properties(item, _depth + 1):
                yield found
        return
    if not isinstance(node, dict):
        return
    node = deref(node)
    if isinstance(node.get("properties"), dict):
        yield node["properties"]
    for key in ("allOf", "anyOf", "oneOf", "if", "then", "else"):
        if key in node:
            for found in branch_properties(node[key], _depth + 1):
                yield found


ROOT_APPLICATORS = ("allOf", "anyOf", "oneOf", "if", "then", "else")


def collect_root_properties(schema):
    """The root properties a schema actually constrains: `properties` plus what its
    root applicators contribute.

    resolve_schema.py's deep_merge hoists each module's root `properties` into the
    composite's root `properties` and appends the module's own if/then/else as a member
    of the composite's root allOf. cdifDataStructure declares `properties: [@context]`
    and nothing else -- every structure term it defines lives under if/then/else or in
    $defs -- so a walk of `properties` alone sees none of it.

    Every root applicator is walked, not `allOf` alone. `allOf` is where deep_merge
    always lands a module's slice, so it is sufficient for a COMPOSITE and was all
    this looked at. A standalone module carries its own applicators at the root
    instead: cdifDataStructure has root if/then/else and no allOf at all, which gave
    3 rows and 5 labels for the whole module, and cdifAccess has a root anyOf. Both
    are release-repo sources (profile-datastructure, profile-access), so the thin
    output would have shipped as a spreadsheet describing nothing. Measured
    2026-11-25: cdifDataStructure 3 -> 2034 rows and 5 -> 188 labels, the other eight
    modules and all six composites unchanged in the properties they collect.
    """
    props = dict(schema.get("properties", {}))
    for key in ROOT_APPLICATORS:
        if key not in schema:
            continue
        for found in branch_properties(schema[key]):
            for name, sub in found.items():
                props[name] = (merge_refinement(props[name], sub)
                               if name in props else sub)
    return props


def adds_properties(outer, arms):
    """True if some arm declares a property the outer object does not.

    Arms that only choose among @type tokens, restate the outer properties, or only
    list `required` are constraints on one object and not alternative shapes, and
    splitting on them would print the same object once per arm.
    """
    known = set(outer.get("properties", {}))
    return any(not name.startswith("@") and name not in known
               for arm in arms for name in resolve_node(arm).get("properties", {}))


def expand_union(any_of, _depth=0):
    """Deref each member and splice nested anyOf/oneOf unions into one flat list.

    anyOf[anyOf[A, B], C] is the same set of permitted values as anyOf[A, B, C], and
    the shared $defs here nest exactly that way: cdifConceptOrTermOrString wraps
    cdifConceptOrTerm's own union, so once deref() resolved it the member arrived as
    {anyOf, title, description} with no "type" -- which classify_anyof had no case for,
    leaving 31 of the original 50 unknown cells in CoreDiscovery after derefing alone.

    Members are deduplicated: flattening can surface the same branch twice (a string
    arm present in both the inner and outer union), which would otherwise print as two
    identical option rows. Depth is bounded in case a union ever nests cyclically.
    """
    out = []
    for item in any_of:
        item = resolve_node(item)
        nested = item.get("anyOf", item.get("oneOf"))
        if (nested and item.get("type") is None and "enum" not in item
                and _depth < MAX_DEPTH):
            out.extend(expand_union(nested, _depth + 1))
        elif nested and _depth < MAX_DEPTH and adds_properties(item, nested):
            # {type: object, properties, anyOf: [...]}: the inner arms declare the
            # properties, as in the ODRL target and party unions. Showing the outer
            # object alone listed only @context.
            own = {k: v for k, v in item.items() if k not in ("anyOf", "oneOf")}
            for arm in expand_union(nested, _depth + 1):
                props = {**own.get("properties", {}), **arm.get("properties", {})}
                out.append({**own, **arm, "properties": props})
        else:
            out.append(item)

    seen, unique = set(), []
    for item in out:
        key = json.dumps(item, sort_keys=True, default=str)
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique


def classify_anyof(any_of):
    """Return a list of (kind, schema[, type_contains]) tuples."""
    options = []
    for item in any_of:
        t = item.get("type")
        if t == "string":
            if "enum" in item:
                options.append(("enum", item))
            else:
                fmt = item.get("format", "")
                options.append(("string", item))
        elif t in ("number", "integer"):
            options.append(("number", item))
        elif t == "boolean":
            options.append(("boolean", item))
        elif t == "array":
            options.append(("array", item))
        elif t == "object":
            if is_id_only_object(item):
                options.append(("object_reference", item))
            else:
                tc = get_type_contains(item)
                if tc:
                    options.append(("typed_object", item, tc))
                else:
                    options.append(("object", item))
        elif "enum" in item:
            options.append(("enum", item))
        else:
            options.append(("unknown", item))
    return options


def make_row():
    return [None] * MAX_COLS


def string_suffix(schema):
    fmt = schema.get("format", "")
    if fmt in ("uri", "iri", "uri-reference", "iri-reference"):
        return "string(uri)"
    if fmt == "date":
        return "string(date)"
    if fmt == "date-time":
        return "string(date-time)"
    return "string"


# ── main tree walker ─────────────────────────────────────────────────────

class ExpandedShapes(object):
    """The object shapes already expanded in the current root property's block.

    Accumulates instead of branching. The old guard was a frozen set of @type tokens
    threaded down (`visited_types | {tc}`), so it was path-local: it stopped a cycle but
    let every shared shape be re-expanded at every sibling position. Measured 2026-11-14
    on DiscoveryDataDescriptionStructure: 50223 rows of which 793 distinct, 76% of them
    in the three deepest columns, `object reference` 3392 times and the skos:Concept type
    row 1304 times.

    **The key is the shape, not the type token, and that distinction is load-bearing.**
    A union may have several arms pinning ONE @type and carrying DIFFERENT properties --
    `schema:temporalCoverage` has three arms, all `time:ProperInterval`, one with
    `time:intervalStartedBy`/`intervalFinishedBy` and another with `time:hasBeginning`
    and its whole `time:inTimePosition` subtree. Keyed on the token, arms 2 and 3 were
    elided and pointed at arm 1, which does not contain their content: the pointer was
    false and 7 labels per composite (the entire `time:` family, `schema:line`) vanished
    from the sheet. Keyed on the properties, each distinct shape expands once.

    Sharing is per root property, not per sheet: across the whole sheet the first
    property walked would absorb every shared shape and the rest would be stubs, which
    makes the output depend on property order for no gain (measured: 1170 rows but only
    396 distinct, against 652).
    """

    def __init__(self):
        self._seen = set()

    @staticmethod
    def key(type_token, schema):
        """(type token, digest of the properties that would be emitted below it)."""
        props = schema.get("properties", {})
        blob = json.dumps(props, sort_keys=True, default=str)
        return (type_token, hashlib.sha1(blob.encode("utf-8")).hexdigest())

    def __contains__(self, key):
        return key in self._seen

    def add(self, key):
        self._seen.add(key)


def elision_row(type_name, col):
    """A row saying a subtree is expanded elsewhere rather than here.

    Without it an elision is indistinguishable from an absence -- which is the defect
    this whole register entry is about, one layer down: sharing the guard drops 141 of
    the 793 distinct rows, and they are mostly the data-structure detail at its second
    site (reached through schema:distribution -> cdi:isStructuredBy), 18 of them paths
    that appear exactly once. The pointer names the type, and because sharing is per
    root property the expansion it points at is always in the same block.

    Returns None when the tree has no room for a child column, where the tree is
    truncated by depth anyway.
    """
    if col >= MAX_COLS:
        return None
    row = make_row()
    row[col] = f"(see {type_name} above)"
    return row


def emit_property(prop_name, prop_schema, depth, rows, visited_types):
    """Emit row(s) for one property, annotating any `contains` pin it carries.

    The pin is appended to the property's own row rather than handled inside each
    type branch: emit_property_rows returns from a dozen places, and a `contains`
    applies whatever the value's type turns out to be. The @type branch writes its
    own pin, hence the guard against stating one twice.
    """
    start = len(rows)
    emit_property_rows(prop_name, prop_schema, depth, rows, visited_types)
    if prop_name in ("@type", "@id", "@context") or len(rows) <= start:
        return
    pin = contains_pin(resolve_node(prop_schema))
    if not pin:
        return
    prop_col = 1 + 2 * depth
    if prop_col >= MAX_COLS:
        return
    cell = rows[start][prop_col]
    if cell and "(contains" not in str(cell):
        rows[start][prop_col] = f"{cell} (contains {pin})"


def emit_property_rows(prop_name, prop_schema, depth, rows, visited_types):
    """Emit row(s) for one property."""
    if depth > MAX_DEPTH:
        return
    prop_col = 1 + 2 * depth
    opts_col = 2 + 2 * depth
    if prop_col >= MAX_COLS:
        return

    # Resolve before anything reads "type": a property may itself be a bare $ref
    # or an allOf composition.
    prop_schema = resolve_node(prop_schema)

    is_array = prop_schema.get("type") == "array"

    # ── @context ──
    if prop_name == "@context":
        row = make_row()
        row[prop_col] = "@context -- standard context"
        rows.append(row)
        return

    # ── @id ──
    if prop_name == "@id":
        row = make_row()
        row[prop_col] = "@id -- string(uri)"
        rows.append(row)
        return

    # ── @type ──
    if prop_name == "@type":
        contains = contains_pin(prop_schema)
        row = make_row()
        if contains:
            row[prop_col] = f"@type -- [string](contains {contains})"
        else:
            row[prop_col] = "@type -- [string]"
        # The pin names the one required token; an enum on the items names every
        # permitted one. Organization carries both.
        vals = enum_values(prop_schema)
        if vals and (not contains or len(vals) > 1):
            row[opts_col] = "permitted: " + ", ".join(f'"{v}"' for v in vals)
        rows.append(row)
        return

    # ── effective schema (unwrap array) ──
    effective = resolve_node(prop_schema.get("items", {})) if is_array else prop_schema

    # ── type as array (e.g. ["string", "number"]) → CHOICE ──
    ptype = effective.get("type")
    if isinstance(ptype, list):
        bracket = "[CHOICE]" if is_array else "CHOICE"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {bracket}"
        rows.append(row)
        # opts_col can be one past the last column when prop_col is the last one;
        # every other emitter guards this, and only deeper expansion made it
        # reachable here (IndexError at depth 6, 2026-11-12).
        if opts_col < MAX_COLS:
            for t in ptype:
                r = make_row()
                r[opts_col] = t
                rows.append(r)
        return

    # ── anyOf / oneOf ──
    any_of = effective.get("anyOf", effective.get("oneOf"))
    if any_of:
        any_of = expand_union(any_of)
    # If anyOf items are only constraint refinements (e.g. different 'required'
    # sets) and the schema already has a concrete 'type', skip the anyOf and
    # treat as the base type.
    if any_of and all(set(item.keys()) <= {"required", "if", "then", "else",
                                            "not", "description"}
                      for item in any_of):
        any_of = None

    if any_of:
        # language-tagged pattern → treat as simple string
        if is_lang_tagged_pattern(any_of):
            sfx = "[string]" if is_array else "string"
            row = make_row()
            row[prop_col] = f"{prop_name} -- {sfx}"
            rows.append(row)
            return

        options = classify_anyof(any_of)
        kind_set = set(o[0] for o in options)

        # all-string → simple string
        if kind_set <= {"string"}:
            sfx = "[string]" if is_array else "string"
            row = make_row()
            row[prop_col] = f"{prop_name} -- {sfx}"
            rows.append(row)
            return

        # all object-reference → simple ref
        if kind_set <= {"object_reference"}:
            sfx = "[object reference]" if is_array else "object reference"
            row = make_row()
            row[prop_col] = f"{prop_name} -- {sfx}"
            rows.append(row)
            return

        # genuine CHOICE
        bracket = "[CHOICE]" if is_array else "CHOICE"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {bracket}"
        rows.append(row)

        for opt in options:
            emit_choice_option(opt, opts_col, depth, rows, visited_types)
        return

    # ── simple types ──
    ptype = effective.get("type")

    if ptype == "string":
        sfx = string_suffix(effective)
        if is_array:
            sfx = f"[{sfx}]"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {sfx}"
        rows.append(row)
        return

    if ptype == "boolean":
        sfx = "[boolean]" if is_array else "boolean"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {sfx}"
        rows.append(row)
        return

    if ptype in ("number", "integer"):
        sfx = "[number]" if is_array else "number"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {sfx}"
        rows.append(row)
        return

    if "enum" in effective:
        vals = ", ".join(f'"{v}"' for v in effective["enum"])
        sfx = f"[enum]" if is_array else "enum"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {sfx} -- {vals}"
        rows.append(row)
        return

    if ptype == "object":
        emit_object_property(prop_name, effective, is_array, depth, rows, visited_types)
        return

    # ── const ──
    if "const" in effective:
        row = make_row()
        row[prop_col] = f'{prop_name} -- const("{effective["const"]}")'
        rows.append(row)
        return

    # fallback
    row = make_row()
    row[prop_col] = f"{prop_name}"
    rows.append(row)


def emit_object_property(prop_name, schema, is_array, depth, rows, visited_types):
    """Emit rows for a property whose value is an object."""
    prop_col = 1 + 2 * depth
    opts_col = 2 + 2 * depth

    if is_id_only_object(schema):
        sfx = "[object reference]" if is_array else "object reference"
        row = make_row()
        row[prop_col] = f"{prop_name} -- {sfx}"
        rows.append(row)
        return

    tc = get_type_contains(schema)
    sfx = "[object]" if is_array else "object"

    row = make_row()
    row[prop_col] = f"{prop_name} -- {sfx}"
    if tc and opts_col < MAX_COLS:
        row[opts_col] = type_option_label(schema, tc)
    rows.append(row)

    # Expand each shape once, and say where it is not expanded again.
    key = ExpandedShapes.key(tc, schema)
    if tc and key in visited_types:
        pointer = elision_row(tc, prop_col + 2)
        if pointer is not None:
            rows.append(pointer)
        return

    # A shape is claimed only where it is really expanded: a site with no room left
    # would otherwise claim it and emit nothing, sending a later site that did have
    # room to a pointer with nothing behind it. The add stays before the recursion,
    # which is what stops a cycle.
    if depth + 1 <= MAX_DEPTH:
        child_props = {k: v for k, v in schema.get("properties", {}).items()
                       if k != "@type"}
        if child_props:
            visited_types.add(key)
        for cname, cschema in child_props.items():
            emit_property(cname, cschema, depth + 1, rows, visited_types)


def emit_choice_option(opt, opts_col, depth, rows, visited_types):
    """Emit one option within a CHOICE."""
    if opts_col >= MAX_COLS:
        return

    kind = opt[0]
    item = opt[1]

    if kind == "string":
        fmt = item.get("format", "")
        label = f"string({fmt})" if fmt else "string"
        row = make_row()
        row[opts_col] = label
        rows.append(row)

    elif kind == "number":
        row = make_row()
        row[opts_col] = "number"
        rows.append(row)

    elif kind == "boolean":
        row = make_row()
        row[opts_col] = "boolean"
        rows.append(row)

    elif kind == "object_reference":
        row = make_row()
        row[opts_col] = "object reference"
        rows.append(row)

    elif kind == "enum":
        vals = ", ".join(f'"{v}"' for v in item.get("enum", []))
        row = make_row()
        row[opts_col] = f"enum -- {vals}"
        rows.append(row)

    elif kind == "typed_object":
        tc = opt[2]
        row = make_row()
        row[opts_col] = type_option_label(item, tc)
        rows.append(row)

        key = ExpandedShapes.key(tc, item)
        if key in visited_types:
            pointer = elision_row(tc, opts_col + 1)
            if pointer is not None:
                rows.append(pointer)
            return

        if depth + 1 <= MAX_DEPTH:
            child_props = {k: v for k, v in item.get("properties", {}).items()
                           if k != "@type"}
            if child_props:
                visited_types.add(key)
            for cname, cschema in child_props.items():
                emit_property(cname, cschema, depth + 1, rows, visited_types)

    elif kind == "object":
        # untyped object — show its properties
        row = make_row()
        row[opts_col] = "object"
        rows.append(row)

        if depth + 1 <= MAX_DEPTH:
            child_props = {k: v for k, v in item.get("properties", {}).items()
                           if k != "@type"}
            for cname, cschema in child_props.items():
                emit_property(cname, cschema, depth + 1, rows, visited_types)

    elif kind == "array":
        # array option — language tagged etc; just show "array"
        row = make_row()
        row[opts_col] = "array"
        rows.append(row)

    else:
        row = make_row()
        row[opts_col] = str(kind)
        rows.append(row)


# ── top-level entry ──────────────────────────────────────────────────────

def generate_property_tree(resolved_schema_path):
    """Generate the full property tree rows from a resolved schema."""
    with open(resolved_schema_path, encoding="utf-8") as f:
        schema = json.load(f)

    global _DEFS
    _DEFS = schema.get("$defs", {}) or {}

    # determine root type
    tc = get_type_contains(schema)
    root_label = tc if tc else "root"

    # header
    header = make_row()
    for i in range(0, MAX_COLS, 2):
        if i == 0:
            header[i] = "object"
        else:
            header[i] = "options"
    for i in range(1, MAX_COLS, 2):
        header[i] = "property"

    rows = [header]

    # root object row
    root_row = make_row()
    root_row[0] = root_label
    rows.append(root_row)

    # walk all properties, root allOf included
    props = collect_root_properties(schema)
    for pname, pschema in props.items():
        emit_property(pname, pschema, 0, rows, ExpandedShapes())

    return rows


def write_worksheet(ws, rows):
    """Write rows to an openpyxl worksheet with formatting."""
    header_font = Font(bold=True)
    header_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2",
                              fill_type="solid")
    wrap = Alignment(wrap_text=True, vertical="top")

    for r_idx, row_data in enumerate(rows, start=1):
        for c_idx, val in enumerate(row_data, start=1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.alignment = wrap
            if r_idx == 1:
                cell.font = header_font
                cell.fill = header_fill

    # auto-width (rough estimate)
    for col_cells in ws.columns:
        max_len = 0
        col_letter = col_cells[0].column_letter
        for cell in col_cells:
            if cell.value:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = min(max_len + 2, 60)


# ── CLI ──────────────────────────────────────────────────────────────────

# ── provenance ───────────────────────────────────────────────────────────

NOTES_SHEET = "notes"

# The suffix conventions, restated in the workbook itself. Until 2026-11-25 these
# lived only in this module's docstring and, for cdifCore_properties.xlsx, in two
# floating Excel TextBoxes -- which openpyxl does not round-trip: the one on a sheet
# this tool replaces is deleted outright, and the one on an untouched sheet survives
# with only its first text run ("[..]"), a silent truncation of a hand-written legend.
# Carrying the legend as cells is what makes the workbook survive regeneration.
LEGEND = [
    ("[..]", "value is an array (JSON list)"),
    ("object", "value is an object; its properties are expanded to the right"),
    ("object reference", "JSON-LD reference, {@id: URI}"),
    ("string", "literal string"),
    ("string(uri)", "string with URI format"),
    ("string(date)", "string with date format"),
    ("boolean / number", "literal boolean / number"),
    ("CHOICE", "anyOf across mixed types; the options follow in the options column"),
    ("enum", "closed value list; the permitted values follow"),
    ("const(...)", "a single pinned value"),
    ("(see <type> above)", "shape already expanded earlier in this sheet; not repeated"),
]


V1_SHEET = "propertyTree"

# Sheets this tool does not write carry no record of which schema vintage they
# describe, and nothing regenerates them -- so they can disagree with the generated
# sheet without anything saying so. Two kinds, and the distinction is worth keeping:
# a sheet named exactly `propertyTree` is leftover output of the v1 generator, dead
# since 2026-05-28 and archived on 2026-11-25 as archive/add_property_tree.py; every
# other sheet was written by hand. Both are flagged, neither is touched.
STALE_NOTE = {
    V1_SHEET: "stale GENERATED output of the retired v1 tool "
              "(archive/add_property_tree.py, dead since 2026-05-28) -- "
              "superseded by the generated sheet above",
}
HAND_NOTE = ("hand-maintained; not regenerated, schema vintage unrecorded -- "
             "may disagree with the generated sheet above")


def other_sheet_rows(wb, sheet_name):
    """(sheet, flag) for every sheet in wb this tool neither writes nor checks."""
    return [(s, STALE_NOTE.get(s, HAND_NOTE))
            for s in wb.sheetnames if s not in (sheet_name, NOTES_SHEET)]


def git_out(repo, *args):
    """Stdout of one git command in repo, or None if git cannot answer."""
    try:
        out = subprocess.run(["git", "-C", str(repo), *args],
                             capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    val = out.stdout.strip()
    return val if out.returncode == 0 and val else None


def git_show(repo, fmt, *extra):
    """One `git log -1` field for repo, or None if git cannot answer."""
    return git_out(repo, "log", "-1", f"--format={fmt}", *extra)


def schema_provenance(schema_path, generator_repo):
    """Rows for the notes sheet: which schema, from which commit, by which tool.

    The commit recorded is the last one to touch the schema FILE, in the repository
    that holds it -- not the generating repo's HEAD. For a release repo that is the
    point: its *StructuredSchema.json is a copy taken at release time and may lag
    mBB, so the spreadsheet must cite the release commit it actually describes, and
    citing mBB's HEAD there would be a false provenance for a file mBB did not emit.
    Both the file's commit and the holding repo's HEAD are recorded, because a clean
    worktree means the tree matches the branch, not that the branch matches origin.
    """
    schema_path = Path(schema_path).resolve()
    repo = schema_path.parent
    while repo != repo.parent and not (repo / ".git").exists():
        repo = repo.parent
    has_git = (repo / ".git").exists()

    rel = schema_path.name
    if has_git:
        try:
            rel = str(schema_path.relative_to(repo)).replace("\\", "/")
        except ValueError:
            pass

    rows = [
        ("Source schema", rel),
        ("Source repository", repo.name if has_git else "(not a git repository)"),
    ]
    if has_git:
        remote = git_out(repo, "remote", "get-url", "origin")
        if remote:
            rows.append(("Source remote", remote))
        branch = git_out(repo, "rev-parse", "--abbrev-ref", "HEAD")
        if branch:
            rows.append(("Branch checked out", branch))
        rows += [
            ("Schema last changed in commit",
             git_show(repo, "%H", "--", str(schema_path)) or "(not committed)"),
            ("  commit date",
             git_show(repo, "%cI", "--", str(schema_path)) or "—"),
            ("  commit subject",
             git_show(repo, "%s", "--", str(schema_path)) or "—"),
            ("Repository HEAD at generation", git_show(repo, "%H") or "—"),
            ("  HEAD date", git_show(repo, "%cI") or "—"),
        ]

    gen_repo = Path(generator_repo)
    rows += [
        ("Generator", "tools/generate_property_tree2.py"),
        ("Generator repository", gen_repo.name),
        ("Generator commit", git_show(gen_repo, "%H") or "—"),
        ("Generated (UTC)",
         datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
    ]
    return rows


def write_notes_sheet(wb, schema_path, generator_repo, row_count, sheet_name):
    """Create (replacing) the notes sheet carrying provenance and the legend."""
    if NOTES_SHEET in wb.sheetnames:
        del wb[NOTES_SHEET]
    ws = wb.create_sheet(NOTES_SHEET)
    bold = Font(bold=True)

    ws.cell(row=1, column=1, value="Property tree provenance").font = Font(bold=True,
                                                                           size=12)
    r = 3
    for label, value in schema_provenance(schema_path, generator_repo):
        ws.cell(row=r, column=1, value=label).font = bold
        ws.cell(row=r, column=2, value=value)
        r += 1
    ws.cell(row=r, column=1, value="Generated sheet").font = bold
    ws.cell(row=r, column=2, value=sheet_name)
    r += 1
    ws.cell(row=r, column=1, value="Rows (incl. header)").font = bold
    ws.cell(row=r, column=2, value=row_count)
    r += 2

    ws.cell(row=r, column=1, value="Legend").font = Font(bold=True, size=12)
    r += 1
    ws.cell(row=r, column=1, value="suffix").font = bold
    ws.cell(row=r, column=2, value="meaning").font = bold
    r += 1
    for suffix, meaning in LEGEND:
        ws.cell(row=r, column=1, value=suffix)
        ws.cell(row=r, column=2, value=meaning)
        r += 1
    r += 1
    ws.cell(row=r, column=1,
            value="A row's depth is its column pair: col 1/2 = depth 0, "
                  "col 3/4 = depth 1, and so on.")
    ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")

    others = other_sheet_rows(wb, sheet_name)
    if others:
        r += 2
        ws.cell(row=r, column=1,
                value="Other sheets in this workbook -- NOT generated").font = Font(
                    bold=True, size=12)
        r += 1
        ws.cell(row=r, column=1,
                value="Only the two sheets named above were written by this run. "
                      "The sheets below predate it, carry no provenance of their "
                      "own, and are not checked against the source schema.")
        ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
        r += 2
        ws.cell(row=r, column=1, value="sheet").font = bold
        ws.cell(row=r, column=2, value="status").font = bold
        r += 1
        for sheet, flag in others:
            ws.cell(row=r, column=1, value=sheet)
            ws.cell(row=r, column=2, value=flag)
            ws.cell(row=r, column=2).alignment = Alignment(wrap_text=True,
                                                           vertical="top")
            r += 1

    ws.column_dimensions["A"].width = 32
    ws.column_dimensions["B"].width = 92
    return ws


def add_sheet_to_existing(xlsx_path, sheet_name, rows, schema_path, generator_repo):
    """Add a worksheet to an existing xlsx file, replacing any sheet of that name."""
    # Read into memory rather than copying to a temp file: openpyxl keeps the source
    # archive open past wb.close(), so on Windows os.remove() of that copy raised
    # WinError 32 -- after wb.save() had already written the destination, leaving the
    # workbook modified and the run aborted partway through the target list.
    with open(xlsx_path, "rb") as f:
        buf = io.BytesIO(f.read())
    wb = openpyxl.load_workbook(buf)
    if sheet_name in wb.sheetnames:
        del wb[sheet_name]
    ws = wb.create_sheet(sheet_name)
    write_worksheet(ws, rows)
    write_notes_sheet(wb, schema_path, generator_repo, len(rows), sheet_name)
    wb.save(xlsx_path)
    wb.close()
    print(f"  Added '{sheet_name}' + '{NOTES_SHEET}' to {xlsx_path}")


def create_new_workbook(xlsx_path, sheet_name, rows, schema_path, generator_repo):
    """Create a new xlsx file with the tree sheet and its notes sheet."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet_name
    write_worksheet(ws, rows)
    write_notes_sheet(wb, schema_path, generator_repo, len(rows), sheet_name)
    Path(xlsx_path).parent.mkdir(parents=True, exist_ok=True)
    wb.save(xlsx_path)
    wb.close()
    print(f"  Created {xlsx_path} with sheets '{sheet_name}', '{NOTES_SHEET}'")


def discover_targets(profiles_root, selected="all"):
    """Profile blocks to generate for, derived from the tree rather than hardcoded.

    Every directory under the given profiles root that holds a resolvedSchema.json is
    a target. The workbook is found by globbing *_properties.xlsx in that directory --
    never by assuming <dirname>_properties.xlsx, because the names in the tree do not
    follow that pattern: CDIFDiscovery_properties.xlsx and
    CDIFDataDescriptionProfile_properties.xlsx under cdifCompositeProfile. A
    name-derived path would miss them and create a duplicate alongside, leaving the
    real propertyTree_2 sheet stale. That is how this tool broke in 3c2f5291b9.

    Both profile families are walked. Only cdifCompositeProfile was, which left the
    three module workbooks that already existed (cdifCore, cdifDataDescription,
    cdifProvenance) outside the target list -- cdifCore's propertyTree_2 was still
    12 columns wide, from a MAX_DEPTH of 5, and the other two had no such sheet at
    all. Counted 2026-11-25: 5 *_properties.xlsx in the tree, not the 2 this
    docstring used to claim, because 3 of them live under cdifProfile.

    A workbook whose name does not end _properties.xlsx is left alone by the glob and
    must stay that way. The three that used to sit beside these --
    cdifCorePropertiesBrief.xlsx and the two *_schema_summary.xlsx -- were moved to
    archive/profiles/ on 2026-11-25: hand-maintained, generated and read by nothing,
    and carrying no record of the schema vintage they described. The glob is why they
    could go stale invisibly, and why moving them changed nothing here.
    """
    profiles_root = Path(profiles_root)
    if not profiles_root.is_dir():
        raise SystemExit(f"no profiles directory at {profiles_root}")

    targets, skipped = [], []
    families = sorted(p for p in profiles_root.iterdir() if p.is_dir())
    for family in families:
        for d in sorted(p for p in family.iterdir() if p.is_dir()):
            if selected not in ("all", d.name):
                continue
            if not (d / "resolvedSchema.json").exists():
                skipped.append(f"{family.name}/{d.name}")
                continue
            books = sorted(d.glob("*_properties.xlsx"))
            if len(books) > 1:
                raise SystemExit(
                    f"{d.name}: {len(books)} candidate workbooks "
                    f"({', '.join(b.name for b in books)}) -- name one explicitly")
            targets.append({
                "name": f"{family.name}/{d.name}",
                "resolved": d / "resolvedSchema.json",
                "xlsx": books[0] if books else d / f"{d.name}_properties.xlsx",
                "existing": bool(books),
            })

    for name in skipped:
        print(f"  skipping {name}: no resolvedSchema.json")
    return targets


def main():
    parser = argparse.ArgumentParser(
        description="Generate propertyTree_2 worksheets from resolved schemas")
    # Deliberately no choices=: the valid values are the block directory names,
    # and a hardcoded list is what went stale across two reorgs.
    parser.add_argument("--profile", default="all",
                        help="profile block directory name, or 'all' (default)")
    # Release-repo mode. A release repo's *StructuredSchema.json is a copy of a
    # block's resolvedSchema.json taken at release time and may lag mBB, so its
    # spreadsheet has to be generated from that file rather than from mBB's current
    # one -- otherwise it describes something the repo does not publish.
    parser.add_argument("--schema",
                        help="generate from this schema file instead of walking the "
                             "profiles tree (use with --xlsx)")
    parser.add_argument("--xlsx",
                        help="workbook to write when --schema is given")
    args = parser.parse_args()

    base = Path(__file__).resolve().parent.parent

    if args.schema or args.xlsx:
        if not (args.schema and args.xlsx):
            raise SystemExit("--schema and --xlsx must be given together")
        schema = Path(args.schema)
        if not schema.is_file():
            raise SystemExit(f"no schema file at {schema}")
        xlsx = Path(args.xlsx)
        print(f"Generating propertyTree_2 from {schema}...")
        rows = generate_property_tree(schema)
        print(f"  {len(rows)} rows generated")
        if xlsx.exists():
            add_sheet_to_existing(str(xlsx), "propertyTree_2", rows, schema, base)
        else:
            create_new_workbook(str(xlsx), "propertyTree_2", rows, schema, base)
        return

    profiles_root = base / "_sources" / "profiles"
    targets = discover_targets(profiles_root, args.profile)
    if not targets:
        available = sorted(
            p.name for fam in profiles_root.iterdir() if fam.is_dir()
            for p in fam.iterdir() if (p / "resolvedSchema.json").exists())
        raise SystemExit(
            f"no profile block matched --profile {args.profile!r}; "
            f"available: {', '.join(available)}")

    for t in targets:
        print(f"Generating propertyTree_2 for {t['name']}...")
        rows = generate_property_tree(t["resolved"])
        print(f"  {len(rows)} rows generated")

        if t["existing"]:
            add_sheet_to_existing(str(t["xlsx"]), "propertyTree_2", rows,
                                  t["resolved"], base)
        else:
            create_new_workbook(str(t["xlsx"]), "propertyTree_2", rows,
                                t["resolved"], base)


if __name__ == "__main__":
    main()
