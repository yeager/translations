# ScummVM Swedish localization review — 2026-12-22

## Release and scope

Latest official ScummVM release checked: **2026.4.0**, released 2026-10-11. Sources: [ScummVM news archive](https://www.scummvm.org/news/archive/) and [downloads](https://www.scummvm.org/en/downloads/).

Reviewed `scummvm/scummvm` and `scummvm-website/news`. Existing recent work was checked first: a News review snapshot from 2026-10-11 was found locally and used to avoid repeating work; only identified new strings and actual quality fixes are in the News delta.

## Component results

| Component | Swedish before | Reviewed changes | Candidate after | Upload |
|---|---:|---:|---:|---|
| `scummvm/scummvm` | 3,417/3,583 translated (95.3%); 81 fuzzy; 85 empty; 6 failing checks | 85 new translations, all 81 fuzzy entries reviewed, plus 3 PO rows reflecting fuzzy/status cleanup | 3,583/3,583 translated (100%); 0 fuzzy; 0 empty | Blocked: ScummVM instance rejects the available hosted.weblate.org token (401); browser session requires sign-in. |
| `scummvm-website/news` | 922/928 translated (99.3%); 0 fuzzy; 6 empty; 0 failing checks | 6 new translations and 242 corrections to existing Swedish | 928/928 translated (100%); 0 fuzzy; 0 empty | Uploaded by ScummVM Weblate API; 248 accepted, 0 skipped; all 248 delta entries verified against the server. |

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

No translation upload blocker remains for these two components.

## Review archive

The 32 review artifacts are stored in `yeager/translations` at `Review-archive/ScummVM/2026-12-22/`. Archive commit: `41a93f580aa85705856358e602651d888d86eb1e`.
