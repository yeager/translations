# Merkaartor Swedish review — 2026-12-10

**Complete:** all 1,303 rows in the Transifex resource have been reviewed line by line. The review filled the 491 strings that were blank at the start and corrected 359 existing translations. Every reviewed pair is archived in `merkaartor-reviewed-batch-001-023.tmx`. The final full-resource API snapshot confirms 1,303/1,303 translations present, with no remaining rows.

## Final Transifex status

- Resource: `merkaartor_ents` (`o:merkaartor:p:merkaartor:r:merkaartor_ents`)
- 1,303 / 1,303 strings have Swedish text; 0 blanks remain
- 1,303 / 1,303 rows line-reviewed; 0 rows remain
- The API reports 0 reviewed flags and 0 proofread flags. Review evidence is recorded in the backed-up TMX and batch records.

## Quality checks

- Batch 22 `l10n-lint`: 60 entries, 0 errors, 0 warnings
- Batch 23 `l10n-lint`: 32 entries, 0 errors, 0 warnings
- `svlang`: no anglicisms detected; the only writing-rule signal is `xxx`, an upstream UI placeholder
- `hunspell-sv`: all targets checked; `xxx` remains unaccepted as a Swedish word and product/API/acronym names are retained
- Exact source matches were checked in `swedish-tm`; relevant terminology matches were checked in `swedish-foss-terminology`
- All 92 rows in batches 22–23 matched fresh API reads; 21 changed rows were individually patched and read back
- Corrected a verified false positive in `l10n-lint` for unchanged quoted syntax examples; regression checks passed and commit `f68622d` is on `yeager/l10n-lint` main
- The earlier TMX body structure was repaired; the final 1,303-unit TMX parses as well-formed XML

## Source issues reported

The three English source spelling defects are reported in [openstreetmap/merkaartor#322](https://github.com/openstreetmap/merkaartor/issues/322). Two visible `xxx` labels in `MinimumRoadProperties.ui` and `MinimumTrackPointProperties.ui` were reported in [an additional issue comment](https://github.com/openstreetmap/merkaartor/issues/322#issuecomment-7596705086).
