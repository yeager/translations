# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 360 previously empty strings in six line-by-line batches. Every edited string was checked for emptiness in Transifex before upload and read back exactly afterward. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-006.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1172 / 1303 translated; 131 still empty
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag
- 131 untranslated strings remain for row review

## Quality checks

- Batch 6 `l10n-lint`: 60 entries, 0 errors, 0 warnings; remaining notices are a long link label and a deliberately unchanged unit
- `svlang`: writing rules clean, no anglicisms detected, naturalness 10/10
- Placeholder tokens, line breaks, technical identifiers and URLs were checked; OAuth 2.0 protocol notation is preserved
- Hunspell exceptions are file extensions, product names, acronyms and code identifiers. The valid technical noun `extrudering` is now covered by Hunspell-SV
- `feature` is translated as `objekt` in the OSM data model, following this project’s domain terminology rather than the generic termbank translation `funktion`

## Source issues reported

Three typos in current upstream English source strings were reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322): `loose` → `lose`, `Exteriror` → `Exterior` and `SpatiLite` → `SpatiaLite`.

## Terminology decisions

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, `objekt` for OSM feature, and `lager med osparade ändringar` for the dirty layer. Translate `tag key` as `taggens nyckel`. Use `WGS 84`, preserve the official `OAuth 2.0` version notation, and preserve OSM service URLs. [OpenStreetMap: Sv:Tagg](https://wiki.openstreetmap.org/wiki/Sv:Tags)
