# Merkaartor Swedish review — 2026-12-10

Reviewed and uploaded 420 previously empty strings in seven line-by-line batches. Every edited string had an empty-target preflight and an exact Transifex readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-007.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1232 / 1303 translated; 71 still empty
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag
- 71 untranslated strings remain for row review

## Batch 7 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings, 1 informational length notice
- `svlang`: writing rules clean, no anglicisms detected
- Hunspell exceptions are technical identifiers, acronyms, file formats, product names and OSM key names
- HTML markup, line break, URLs, protocol names and format identifiers were preserved or correctly localized
- Source typo `Exteriror` was translated according to intended meaning and is already reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322)

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
