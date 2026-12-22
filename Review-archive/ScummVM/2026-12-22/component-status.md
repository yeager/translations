# ScummVM Swedish localization review — 2026-12-22

## Release and scope

Latest official ScummVM release checked: **2026.4.0**, released 2026-10-11. Sources: [ScummVM news archive](https://www.scummvm.org/news/archive/) and [downloads](https://www.scummvm.org/en/downloads/).

Reviewed `scummvm/scummvm` and `scummvm-website/news`. Existing recent work was checked first: a News review snapshot from 2026-10-11 was found locally and used to avoid repeating work; only identified new strings and actual quality fixes are in the News delta.

## Component results

| Component | Swedish before | Reviewed changes | Candidate after | Upload |
|---|---:|---:|---:|---|
| `scummvm/scummvm` | 3,417/3,583 translated (95.3%); 81 fuzzy; 85 empty; 6 failing checks | 85 new translations, all 81 fuzzy entries reviewed, plus quality corrections | 3,583/3,583 translated (100%); 0 fuzzy; 0 empty | Earlier 169/169 API entries were accepted and verified; latest live audit cleared the remaining 3 failing checks (1 net wording correction).
| `scummvm-website/news` | 922/928 translated (99.3%); 0 fuzzy; 6 empty; 0 failing checks | 6 new translations and 242 prior corrections; 1 final headline correction | 928/928 translated (100%); 0 fuzzy; 0 empty; 0 failing checks | Earlier 248/248 entries were accepted; final headline correction verified through API.

Preflight API snapshots, source catalogs, prior Swedish catalogs, full candidates, changed-only PO deltas, and machine-readable reviewed-unit data are stored beside this report.

## Validation

- `msgfmt --check`: passed on both full candidates and both changed-only PO deltas.
- Custom preservation checks for placeholders, URLs, Markdown links, newlines, markup/emphasis and accelerators: **0 findings**.
- `l10n-lint` without `--gtk`: 0 errors on both candidates. Main catalog has 38 warnings, including allowed percent spacing and UI accelerator/punctuation cases; News has 9 warnings, mostly historical date/punctuation cases. The changed News delta has 6 warnings: 2 historical date formats, 1 allowed percent-spacing case, and punctuation/style checks. No formatting or placeholder errors.
- `l10n-lint --terminology` with the saved ScummVM TBX-derived glossary: 0 terminology errors.
- `hunspell-sv`: reviewed changed text. Main unknowns are identifiers, acronyms, game/product names and technical tokens. News contains thousands of historical names, titles, handles, filenames and quoted English; suspected real spelling issues were reviewed in context. Exceptions are listed in `spelling-exceptions.md`.
- `tools/hunspell-sv/tools/check_language_policy.py`: passed (37 sourced rules, 31 corrections, 314 cases).

## Upload and server verification — 2026-12-22

The ScummVM Weblate API token was stored in Secret Service under the ScummVM host entry. It was not written to any file. Both unlocked components were uploaded directly to `translations.scummvm.org` with `method=translate`, `conflicts=replace-translated`, and fuzzy processing enabled. The full translation files were not re-downloaded; every changed unit was read back through the unit API and compared to the reviewed delta.

- `scummvm/scummvm`: API accepted 169/169 entries; 0 skipped; 169/169 readback matches; after statistics 3,583/3,583 translated (100%), 0 fuzzy.
- `scummvm-website/news`: API accepted 248/248 entries; 0 skipped; 248/248 readback matches; after statistics 928/928 translated (100%), 0 fuzzy.
- Component/API preflight snapshots are saved as `scummvm/current-pre-upload-api.json` and `scummvm-website/current-pre-upload-api.json`; upload responses and readbacks are stored beside them.
- No changes were sent to the ScummVM GitHub repository. The archive copy is stored in `yeager/translations` only.

No upload blocker remains for these components.

## Review archive

The 32 review artifacts are stored in `yeager/translations` at `Review-archive/ScummVM/2026-12-22/`. Archive commit: `41a93f580aa85705856358e602651d888d86eb1e`.


## Live API follow-up — 2026-12-22

- `scummvm/scummvm`: before the follow-up, 3,583/3,583 strings were translated, with 0 fuzzy and 3 failing checks. Three marked units were reviewed; 1 net wording correction was retained. The API read back all 3 units and now reports 0 failing checks.
- `scummvm-website/news`: before the follow-up, 928/928 strings were translated, with 0 fuzzy and 1 failing check. The Swedish headline for the 2024-10-24 Unrest article now retains Swedish quotation marks. API readback matches and the component reports 0 failing checks.
- `scummvm-website/strings`: 173/173 translated, 0 fuzzy, 0 failing checks; no changes needed.
- Both changed-only delta files pass `msgfmt --check --check-format` and `l10n-lint` without `--gtk` (0 errors, 0 warnings). Custom placeholder, markup, URL, newline, plural and accelerator checks found 0 differences. Three TBX terms were checked. Hunspell exceptions are documented.
- Full-file `msgfmt` still reports five format diagnostics on literal GUI scale percentages marked `c-format`; full-file `l10n-lint` reports three related placeholder diagnostics. Source code uses static `_s(...)` labels for these values. The changed deltas are clean, and Weblate now reports 0 failing checks.
- Gitleaks scan: no leaks. No translation changes were sent to the ScummVM GitHub repository.

Updated follow-up files and exact API readbacks are stored in the same archive directory.
