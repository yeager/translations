# Merkaartor Swedish review — 2026-12-10

Line-reviewed 671 rows in twelve batches. The review filled all 491 strings that were blank at the start; batches 10–12 also reviewed 180 existing translations and corrected 103. Every edited translation had a preflight and exact readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-012.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; no blanks remain
- 632 rows remain for line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batch 12 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: Swedish writing rules clean, no anglicisms detected
- GeoImage/GPS context was checked against current project source; GPS time formats, placeholders, image extensions and coordinate-variable identifiers were preserved
- Corrected 37 existing translations, including clipboard direction, date/time format literals and invalid coordinate-name substitutions

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
