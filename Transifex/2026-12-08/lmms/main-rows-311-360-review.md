# LMMS main resource: rows 311–360

- Manually reviewed 50 consecutive rows (311–360).
- Corrected 13 translations in this interval and reconciled 13 repeated translations elsewhere in LMMS.
- Verified all 26 updates by exact Transifex API readback. No Transifex review flags were changed.
- Linter: 26 entries, 0 errors, 0 warnings. `svlang` scored each of the 13 new targets 10/10; writing-rule check found no issues.
- Hunspell flagged `SV-lågpass`, `SV-bandpass`, `SV-högpass`, and `SV-bandspärr`. They are valid state-variable filter type labels and remain noted as dictionary candidates.

## Technical references

- [LMMS Bitcrush manual](https://docs.lmms.io/user-manual/effects/bitcrush) describes sample-rate reduction, bit-depth reduction and stereo difference.
- [LMMS Compressor manual](https://docs.lmms.io/user-manual/effects/compressor) explains compressor controls and terminology.
- LMMS source defines `Tripole` as a filter type in [BasicFilters.h](https://github.com/LMMS/lmms/blob/master/include/BasicFilters.h).

## Reconciled repeated entries

- `Delay samples`: rows 313 and 428.
- `DC Offset Removal`: rows 323, 1401 and 2682.
- Six RC filter labels: rows 343–348 and 517–522.
- Four SV filter labels: rows 351–354 and 525–528.
