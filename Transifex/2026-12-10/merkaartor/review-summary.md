# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 180 previously empty strings in three line-by-line batches. Every edited string was checked for emptiness in Transifex before upload and read back exactly afterward. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-003.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 992 / 1303 translated; 311 still empty
- 0 entries currently carry Transifex reviewed or proofread flags
- 311 untranslated strings remain for row review

## Quality checks

- `l10n-lint`: batch 3 had 60 entries, 0 errors and 0 warnings; remaining notices are informational boundary differences for accelerators and quoted OSM terms
- `svlang` writing rules: clean; PO naturalness score 10/10
- Placeholder, HTML-tag, escaped-quote and Qt accelerator counts match
- Hunspell exceptions are identifiers and source layer names (OSM, Track, Extract, GeoImage, OSB, WMS, TMS, `oneway`) and fragments caused by visible Qt accelerator markers (`Na&mn`, `Å&terställ`)
- The report-only source typo `Exteriror` remains for upstream correction at context `PaintStyleEditor`; the Swedish translation should be `Exteriör`

## Terminology decisions

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `lager med osparade ändringar` for the dirty layer. Translate `tag key` as `taggens nyckel`, consistent with the Swedish OSM wiki’s key/value description. [OpenStreetMap: Sv:Tagg](https://wiki.openstreetmap.org/wiki/Sv:Tags)
