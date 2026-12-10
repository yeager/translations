# Merkaartor Swedish review — 2026-12-10

Line-reviewed 1211 rows in twenty-one batches. The review filled all 491 strings that were blank at the start; batches 10–21 also reviewed 720 existing translations and corrected 338. Every edited translation had a preflight and exact readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-021.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; 0 blanks remain
- 92 rows remain for line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batch 21 quality checks

- `l10n-lint`: 60 entries, 0 errors, 0 warnings
- `svlang`: writing rules clean, no anglicisms detected
- `hunspell-sv`: remaining signals are technical identifiers (osmChange, NGT, NMEA)
- 19 changed rows were read back exactly from Transifex

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
