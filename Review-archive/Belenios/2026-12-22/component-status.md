# Belenios Swedish localization review — 2026-12-22

## Activity and duplicate-work check

Belenios 3.4.0 was released on 2026-11-24, within the user's 24-month activity window ([official Belenios site](https://www.belenios.net/)). No Belenios review path was found in the current `yeager/translations` archive or in the local review backup before this work.

Project components were inventoried from Hosted Weblate before review. The voter and administrator PO components were both unlocked, use English (Developer) as source, and use AGPL-3.0-or-later. Full source and Swedish files were each downloaded once on this date; later verification used unit and statistics API responses, not another full-file download.

## Component status

| Component | Before | Changes | After | Server result |
|---|---:|---:|---:|---|
| `belenios/voter` | 252/252 (100%); 0 fuzzy; 2 failing checks | 1 correction; no new strings | 252/252 (100%); 0 fuzzy; 0 unresolved checks | API accepted 1, skipped 0. Unit 229803912 read back as `Rangordningen enligt majoritetsdom är:`. |
| `belenios/admin` | 520/520 (100%); 0 fuzzy; 5 failing checks | No translation changes | 520/520 (100%); 0 fuzzy; 0 unresolved checks | Five false-positive checks dismissed; server stats remain unchanged. |

All seven original checks were examined in Weblate. Six were “reused translation” flags for correct identical translations in parallel UI strings. The remaining flag treated the standard technical initialism `UUID` as misplaced capitalization. The API schema exposes no check-dismiss action; these verified false positives were dismissed in the UI. No Swedish text was changed to satisfy those checks.

## Translation correction

The voter result page left the method name “Majority Judgment” untranslated. The project TBX gives `Majoritetsdom`; source code confirms this text labels the ranking method. The changed-only delta contains this single corrected string. `Download ` / `Please download ` retain their final spaces because the application appends a link immediately afterward.

## Validation

- `msgfmt --check`: passed on both reviewed full PO files and the one-entry voter delta.
- `l10n-lint` without `--gtk`: 0 errors. Voter has no warnings after applying the TBX glossary. Admin has one warning for repeated literal `address` in the input-format instructions; this is intentional because `address`, `username`, and `weight` are exact fields accepted by the application.
- TBX terminology check: the `Majority Judgment` finding was corrected to the project term `majoritetsdom`; no remaining terminology warning.
- Hunspell Swedish review: remaining unknowns are proper names, election-method names, acronyms, filenames, and exact input-format fields. See `spelling-exceptions.md` and the saved unknown-word lists.
- Custom comparison for placeholders, URLs, markup, newlines, plural forms, boundary whitespace, and accelerators: 0 findings.
- `tools/hunspell-sv/tools/check_language_policy.py`: passed (37 sourced rules, 31 corrections, 314 cases).
- Exact post-upload API readback of edited unit and live component statistics are saved in `voter/upload-readback.json` and `post-check-api.json`. The daily full-file download limit was respected.

## Archive

Review artifacts are stored in `yeager/translations` at `Review-archive/Belenios/2026-12-22/`. The project release, preflight, original snapshots, source-code context, reviewed candidate files, changed-only delta, diff, TM/TBX notes, validation reports, spelling exceptions, and upload/readback receipt are included.
