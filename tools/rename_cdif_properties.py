"""Convert CDIF records and sources to the 2.0 property names (decisions D29 and D41).

Every CDIF property taken from DDI-CDI moves from cdi: to cdif:, and no property
name keeps an underscore. The one exception is the identifier, which is
schema:identifier on every class. Class names (cdi:InstanceVariable and so on) do
not change. The table below is the whole mapping, including keys that only the 1.1
schemas used.

    python tools/rename_cdif_properties.py record.jsonld [more files or folders]
    python tools/rename_cdif_properties.py --check folder      # report, write nothing

Files are edited in place as text, so formatting and line endings are kept. In a
JSON file that gains a cdif: name and declares no cdif prefix, the prefix is added
to @context. A file in which two keys of one object would collapse into one is
reported and left unchanged.
"""
import argparse
import json
import re
import sys
from pathlib import Path

CDI = "http://ddialliance.org/Specification/DDI-CDI/1.0/RDF/"
CDIF = "https://w3id.org/cdif/"
SCHEMA = "http://schema.org/"

# cdi: keys that keep their local name
_SAME = """
algorithmSpecification algorithmVersion arrayBase characterSet classificationLevel
commentPrefix computationBase content decimalPositions defaultDecimalSeparator
defaultDigitGroupSeparator defaultValue delimiter describedUnitOfMeasure description
escapeCharacter externalDefinition fingerprint for formatPattern function hasHeader
hasIntendedDataType hasWeight headerIsCaseSensitive headerRowCount indexes
isDelimited isDescribedBy isFixedWidth isRequired isStructuredBy isWeighted length
lineTerminator locator logicalExpression maximumLength maximumValueExclusive
maximumValueInclusive measures minimumLength minimumValueExclusive
minimumValueInclusive nullSequence numberPattern platformType qualifies quoteCharacter
refersTo regularExpression scale semantic simpleUnitOfMeasure skipBlankRows
skipDataColumns skipInitialSpace skipRows source statistic tableDirection
takesSentinelValuesFrom takesSubstantiveValuesFrom textDirection
treatConsecutiveDelimitersAsOne trim typeOfFingerprint typeOfNumericValue
typeOfStatistic unitOfMeasureKind value
""".split()

TABLE = {f"cdi:{name}": f"cdif:{name}" for name in _SAME}
TABLE.update({
    # underscores removed
    "cdi:has_DataStructureComponent": "cdif:hasDataStructureComponent",
    "cdi:has_ForeignKey": "cdif:hasForeignKey",
    "cdi:has_PrimaryKey": "cdif:hasPrimaryKey",
    "cdif:formats_InstanceVariable": "cdif:formatsInstanceVariable",
    "cdif:has_CategoryStatistics": "cdif:hasCategoryStatistics",
    "cdif:has_ForeignKey": "cdif:hasForeignKey",
    "cdif:has_PrimaryKey": "cdif:hasPrimaryKey",
    "cdif:has_Statistics": "cdif:hasStatistics",
    "cdif:isDefinedBy_DescriptorVariable": "cdif:isDefinedByDescriptorVariable",
    "cdif:isDefinedBy_RepresentedVariable": "cdif:isDefinedByRepresentedVariable",
    "cdif:isDescribedBy_StatisticsCollection": "cdif:isDescribedByStatisticsCollection",
    "cdif:uses_Concept": "cdif:usesConcept",
    # D03: components and InstanceVariables use one property
    "cdif:isDefinedBy_Variable": "cdif:isDefinedByRepresentedVariable",
    # 2026-12-08 to 2026-12-10 only: the name 76266a8fd6 introduced and the team rolled back
    "cdif:isDefinedByVariable": "cdif:isDefinedByRepresentedVariable",
    # spellings older than 1.1 that some records still carry
    "cdi:hasPhysicalMapping": "cdif:hasPhysicalMapping",
    "cdi:intendedDataType": "cdif:hasIntendedDataType",
    "cdi:physicalDataType": "cdif:physicalDataType",
    # D04
    "cdif:references_PrimaryKey": "cdif:references",
    # an identifier is schema:identifier on every class
    "cdi:identifier": "schema:identifier",
    "cdif:identifier": "schema:identifier",
})


def _full(curie):
    prefix, local = curie.split(":", 1)
    return {"cdi": CDI, "cdif": CDIF, "schema": SCHEMA}[prefix] + local


# compact names, and the same names written as full IRIs
REPLACEMENTS = dict(TABLE)
REPLACEMENTS.update({_full(old): _full(new) for old, new in TABLE.items()})
PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])("
    + "|".join(re.escape(k) for k in sorted(REPLACEMENTS, key=len, reverse=True))
    + r")(?![A-Za-z0-9_\-])"
)
SUFFIXES = {".json", ".jsonld", ".yaml", ".yml", ".ttl", ".shacl", ".rq", ".md"}


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    doubled = sorted({k for k in keys if keys.count(k) > 1})
    if doubled:
        raise ValueError(f"two keys would become one: {', '.join(doubled)}")
    return dict(pairs)


def _declare_cdif(text):
    """Add the cdif prefix to the first @context object that lacks it."""
    # an object, or the first object of a list that starts with context URLs
    start = re.search(r'"@context"\s*:\s*(\[(\s*"[^"]*"\s*,)*\s*)?\{', text)
    if not start:
        return text, False
    newline = "\r\n" if "\r\n" in text else "\n"
    rest = text[start.end():]
    indent = re.match(r"(\r?\n)([ \t]*)", rest)
    entry = f'"cdif": "{CDIF}",'
    entry = newline + indent.group(2) + entry if indent else " " + entry
    return text[:start.end()] + entry + rest, True


def convert(text, is_json):
    """Return (new text, number of names changed, notes)."""
    new, count = PATTERN.subn(lambda m: REPLACEMENTS[m.group(1)], text)
    notes = []
    if not count or not is_json:
        return new, count, notes
    uses_prefix = re.search(r'"cdif:', new)
    if uses_prefix and not re.search(r'"cdif"\s*:', new):
        new, added = _declare_cdif(new)
        if not added:
            notes.append("declare the cdif prefix by hand: no @context object found")
    json.loads(new, object_pairs_hook=_no_duplicates)
    return new, count, notes


def files(paths):
    for path in map(Path, paths):
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*")
                              if p.suffix.lower() in SUFFIXES and ".git" not in p.parts)
        else:
            yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--check", action="store_true", help="report only; exit 1 if any old name is found")
    args = parser.parse_args()

    changed = names = failed = 0
    for path in files(args.paths):
        try:
            text = path.read_bytes().decode("utf-8")
            new, count, notes = convert(text, path.suffix.lower() in (".json", ".jsonld"))
        except (UnicodeDecodeError, ValueError) as error:
            print(f"SKIPPED {path}: {error}")
            failed += 1
            continue
        if not count:
            continue
        changed += 1
        names += count
        for note in notes:
            print(f"NOTE {path}: {note}")
        if not args.check:
            path.write_bytes(new.encode("utf-8"))
    verb = "would change" if args.check else "changed"
    print(f"{verb} {names} names in {changed} files; {failed} skipped")
    return 1 if failed or (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
