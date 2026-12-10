# Home Assistant Companion for Android — Swedish review — 2026-12-10

Reviewed and completed all 4 empty Swedish strings found in the complete active-key API snapshot. Source context was verified against `home-assistant/android` revision `e1caeb325d68df01f501815a1d4f41768a89309d`.

## Decisions and checks

- `Run checks again` → `Kör kontrollerna igen`.
- Connection diagnostics sentence translated in natural Swedish.
- `%1$s (%2$d)` retained as a format pattern; both positional Android placeholders are preserved exactly.
- `Retrying…` → `Försöker igen…`.
- API writes and fresh readbacks: 4/4 exact; all have `is_unverified=false`.
- Full active-key recount after update: 1,699 keys, 0 empty Swedish translations.
- `msgfmt`: 4 translated messages, valid PO.
- `l10n-lint --language sv --terminology`: no issues.
- Placeholder parity: 0 mismatches.
- `svlang svengelska`: no anglicisms. `svlang skrivregler`: no writing-rule findings.

The archive contains the full sanitized pre-update key snapshot, source XML and revision, PO and TMX, review data, quality-check output, and API readback receipt.
