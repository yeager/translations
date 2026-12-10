# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 240 previously empty strings in four line-by-line batches. Every edited string was checked for emptiness in Transifex before upload and read back exactly afterward. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-004.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1052 / 1303 translated; 251 still empty
- 0 entries currently carry Transifex reviewed or proofread flags
- 251 untranslated strings remain for row review

## Quality checks

- `l10n-lint`: batch 4 had 60 entries, 0 errors and 0 warnings; notices are informational for moved accelerator markers, identical Swedish/English cognate `Polygon`, or terminal punctuation
- `svlang` writing rules: clean; PO naturalness score 9/10. Long shortcut instructions were manually reviewed
- Placeholder, HTML-tag, escaped-quote and Qt accelerator counts match
- Hunspell exceptions are brand/technology identifiers (OpenStreetBugs, Bing, GDAL, JOSM, SpatiaLite), HTML `head`, and the literal OSM tag `source`
- Hunspell now recognizes the Swedish technical verb `extrudera` and its regular forms, attested in technical Swedish sources

## Source issues to report

- `Exteriror` in `PaintStyleEditor` should be `Exterior` in the English source
- `SpatiLite` in `MainWindow` should be `SpatiaLite`; the Swedish target already uses the official spelling

## Terminology decisions

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `lager med osparade ändringar` for the dirty layer. Translate `tag key` as `taggens nyckel`, consistent with the Swedish OSM wiki’s key/value description. [OpenStreetMap: Sv:Tagg](https://wiki.openstreetmap.org/wiki/Sv:Tags)
