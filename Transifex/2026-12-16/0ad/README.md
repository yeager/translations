# 0 A.D. Swedish review — 2026-12-16/17

- Scope: all live Swedish translations in the active 0 A.D. Transifex project.
- Release eligibility: Release 28 “Boiorix” was published 2026-02-18.
- API inventory before this batch: 7,486 translations in 18 resources; 7,474 already reviewed, 12 unreviewed, 0 empty, 0 untranslated slots. Final API readback: 7,486/7,486 reviewed, 0 empty, 0 untranslated slots.
- Reviewed: all 12 outstanding rows. Corrected 7 targets; 5 existing targets were already correct. All 12 now have `reviewed=true`; API readback confirmed target and review state.
- QA: l10n-lint checked all 12 entries with 0 errors, 0 warnings; `msgfmt --check` passes. Hunspell flags are proper names, identifiers and technical source terms. `svlang` flagged rare proper names/identifiers and “identifiera”; this was changed to “fastställa vilka uppgifter som gäller dig”.
- Punctuation: terminal punctuation checker (`inconsistent-punctuation`) compares exact ending marks and handles matching quote pairs, ellipsis variants, abbreviations, and trailing markup. This batch has no terminal-punctuation mismatches after review. Attribution em dashes, indentation and NBSP in `0 A.D.` were preserved.
- TM: added the 12 reviewed source-target pairs to `0ad-reviewed-12.tmx`.
- Tool correction: fixed the Swedish FOSS term bank entry `Cyrus II The Great` from `Cyrus II den Store` to `Kyros II den store`; regenerations validated CSV, JSON, TBX and Weblate CSV.

Files in this directory contain the live API inventory, original unreviewed rows, review decisions, API actions/readback, QA outputs, audit scripts and TMX.
