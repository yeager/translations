# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 120 previously empty strings in two line-by-line batches. Every edited string was fetched from the API before the bulk patch and read back afterward. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-002.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 932 / 1303 translated; 371 still empty
- 0 entries currently carry Transifex reviewed or proofread flags
- 371 untranslated strings remain for row review

## Quality checks

- `l10n-lint`: 60 entries; 0 errors, 0 warnings, 2 informational boundary notices for typographic quotes around the literal OSM tag `source`
- `svlang` writing rules: clean; reviewed PO naturalness score 10/10
- Placeholder, HTML-tag and Qt accelerator counts match
- Hunspell exceptions are identifiers/brands (`source`, GDAL, GeoTIFF, OSM, Maps, `maxzoom`), HTML `head`, and the Qt accelerator sequence in `Tag&gmallar`
- The report-only source typo `Exteriror` remains for review at context `PaintStyleEditor`; the Swedish translation should be `Exteriör`

## Terminology decisions

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin. Translate `tag key` as `taggens nyckel`, consistent with the Swedish OSM wiki’s key/value description. [OpenStreetMap: Sv:Tagg](https://wiki.openstreetmap.org/wiki/Sv:Tags)
