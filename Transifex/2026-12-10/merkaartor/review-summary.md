# Merkaartor Swedish review — 2026-12-10

Line-reviewed 551 rows in ten batches. This filled the 491 strings that were blank at the start; batch 10 also reviewed 60 existing translations and corrected 31. Every edited translation had a preflight and exact readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-010.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; no blanks remain
- 752 rows remain for line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batch 10 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: writing rules clean, no anglicisms detected
- Hunspell exceptions are technical identifiers and product names; detected typo `shema` was corrected to `schema`
- Corrected the wrong term `Skräplager`, conflict typo `konfilkten`, and malformed `*.mss` filter; corrected 31 entries in total

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
