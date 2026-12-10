# Merkaartor Swedish review — 2026-12-10

Line-reviewed 971 rows in seventeen batches. The review filled all 491 strings that were blank at the start; batches 10–17 also reviewed 480 existing translations and corrected 247. Every edited translation had a preflight and exact readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-017.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; no blanks remain
- 332 rows remain for line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batch 17 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: Swedish writing rules clean, no anglicisms detected
- Rewrote the full KML copyright warning to preserve its legal meaning, references and line breaks
- Corrected terminology for objects, house numbers, relations, export formats and file filters

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
