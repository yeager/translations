# Merkaartor Swedish review — 2026-12-10

Line-reviewed 611 rows in eleven batches. The review filled all 491 strings that were blank at the start; batches 10–11 also reviewed 120 existing translations and corrected 66. Every edited translation had a preflight and exact readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-011.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; no blanks remain
- 692 rows remain for line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batch 11 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: Swedish writing rules clean, no anglicisms detected
- Corrected wrong translations of OSM features, a conflict identifier typo, and inconsistent Swedish ellipses
- OSM relation members, generated layer names, placeholders and line breaks were checked against current source code

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
