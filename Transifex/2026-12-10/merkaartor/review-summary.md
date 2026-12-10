# Merkaartor Swedish review — 2026-12-10

Filled and line-reviewed 491 previously empty strings across nine batches. Every edited string had an empty-target preflight and an exact Transifex readback. The reviewed pairs are archived in `merkaartor-reviewed-batch-001-009.tmx`.

## Current Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1303 / 1303 strings have Swedish text; no blanks remain
- The 812 strings that already had translations before this review still need line-by-line review
- 0 entries carry the Transifex reviewed flag and 0 carry the proofread flag

## Batches 7–9 quality checks

- `l10n-lint`: batch 7, 60 entries; batch 8, 60 entries; batch 9, 11 entries; zero errors and zero warnings
- `svlang`: Swedish writing rules clean, no anglicisms detected
- Hunspell exceptions are technical identifiers, acronyms, file formats, product names and OSM key names
- HTML markup, line breaks, URLs, protocol names, placeholders and format identifiers were checked

## Source issues reported

Three upstream English source errors are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322).

## Terminology

Use `väg` for OSM way, `nod` for node, `relation` for relation, and `ändringsuppsättning` for changeset. Use `insticksmodul` for plugin, `panel` for dock, and `OSM-objekt` for feature.
