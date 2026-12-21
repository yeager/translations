# AntiMicroX — Weblate review (2026-12-21)

Checked current components, Swedish statistics, workflow lock, complete TS files, English source TS, glossary TBX and unit snapshots before editing. Upstream is active; latest release is 3.6.2 (2026-11-13).

## GUI

Weblate statistics: 1,238/1,241 translated (99.7%), 0 fuzzy. Failing checks decreased 29 → 28 during the work. Four existing Swedish translations were corrected and uploaded: button assignment wording for Slots, controller profile selector wording, log file chooser wording, and punctuation/clarity in “Show app window when hidden”. A fifth visible label, `<New>` → `<Ny>`, was corrected to avoid double escaping and verified after TS file import. All five values were read back from Weblate and matched.

Validation: full Qt TS compiles with `lrelease6` (1,238 finished, 3 unfinished). Full `l10n-lint` without `--gtk`: 3 errors for three blank/unfinished entries and 22 warnings; those three strings are blocked as described below. Delta lint for the angle-bracket label: 0 errors, 0 warnings. Full structural check has one expected plural message with two forms; no placeholder, newline, plural, markup or accelerator mismatch after special-casing the visible `<New>`/`<Ny>` label. `svlang` returned no writing-rule or anglicism findings. Hunspell findings were manually reviewed; remaining flags are largely proper names, identifiers, markup, technical terms and Qt labels, with raw results archived.

Three entries remain incomplete. Two long HTML/about-maintainer texts have empty API source fields, preventing safe unit update; their archived Swedish candidates were rejected by Weblate file import as “string too long”. The third is the full GPLv3 license text; it is also absent as an API source string and was not newly translated. Whitespace-only/trailing-space source values are stripped by Weblate import and remain service limitations. No fuzzy entries remain.

## Glossary

3/3 terms, 0 fuzzy, 0 failing. TBX saved and reviewed (`Gamepad` → `handkontroll`, `D-Pad` → `styrkors`, `about` → `om`). No glossary changes.

Original files, reviewed TS, API preflights/readbacks, diffs, full-file and delta QA output, release evidence and blocker details are archived in this folder. No secrets are included.
