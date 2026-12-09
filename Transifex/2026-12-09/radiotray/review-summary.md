# Radio Tray Swedish review

- Manually reviewed: 46/46 rows.
- Translation edits: 3 (rows 2, 23, 39).
- Transifex API writes: all 3 accepted and verified by GET readback; reviewer status remains true.
- Existing Transifex reviewed status was true for all 46 rows before this review.
- `msgfmt --check`: passes. `l10n-lint`: 0 errors, 0 warnings. `svlang`: no anglicisms or style-rule findings.
- Hunspell only flagged the translator surname, product name, placeholder suffix (`%s` + Swedish possessive `s`), and the audio abbreviation `vol`.
- `Separator` was normalized to `avgränsare` in the relevant UI labels, following reviewed project-context terminology.
