# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 300 previously empty strings in five line-by-line batches. Every edited string was checked for emptiness in Transifex before upload and read back exactly afterward. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-005.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1112 / 1303 translated; 191 still empty
- 0 entries currently carry the Transifex reviewed flag and 0 carry the proofread flag
- 191 untranslated strings remain for row review

## Quality checks

- Batch 5 `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: writing rules clean, no anglicisms detected, naturalness 10/10
- Placeholder tokens and source line breaks match; no HTML markup or Qt accelerators occur in this batch
- Hunspell exceptions are technical identifiers, file extensions, product names and the correct Merkaartor possessive
- `feature` is translated as `objekt` in the OSM data model, following this project’s established domain terminology rather than the generic termbank’s `funktion`

## Source issues reported

Three typos in current upstream English source strings were reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322): `loose` → `lose`, `Exteriror` → `Exterior` and `SpatiLite` → `SpatiaLite`.

## Terminology decisions

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, `objekt` for OSM feature, and `lager med osparade ändringar` for the dirty layer. Translate `tag key` as `taggens nyckel`. Preserve official product and file-format names such as `SpatiaLite`, `Geography Markup Language` (GML), and Protobuf. [OpenStreetMap: Sv:Tagg](https://wiki.openstreetmap.org/wiki/Sv:Tags)
