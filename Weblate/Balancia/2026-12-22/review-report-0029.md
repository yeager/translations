# Balancia `messages` — batch 0029 review (2026-12-22)

## Project and workflow checked before review

- Current Weblate component list: `messages` (nested JSON, `messages/*.json`) and `glossary` (TBX). Swedish is enabled for `messages` (`effective_new_lang: add`).
- Swedish `messages` statistics: 1,828/3,656 translated (50%), 0 fuzzy, 23 failing checks. The glossary has 0 terms. Current component API reports `locked: true`, `auto_lock_error: true`; its workflow endpoint returns HTTP 404. The project repository endpoint remains forbidden (403 in the prior fresh check). No upload was attempted.
- Active upstream: [v3.1.0](https://github.com/sebitr/balancia/releases/tag/v3.1.0), published 2026-12-15; upstream `main` commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21.
- The complete Swedish file and Weblate English source were downloaded once earlier today and retained. This batch used those local files and individual live unit checks; no duplicate full-file download was made.

## Batch

- Reviewed the next 100 empty, non-fuzzy targets, positions 2331–2430. They cover group settings, export, transaction details, deletion, recurring schedules and one email code helper.
- All 100 source/context values still match the live Weblate units; every target remains empty and non-fuzzy.
- Added 100 Swedish strings locally. No existing translation was changed. The local working catalog now has 2,428/3,656 non-empty values (1,228 remaining); the server remains at 1,828/3,656.
- Read current upstream UI source at commit `f8d01713` for the group settings shortcuts, transaction split labels and expense-detail context. In particular, `Shortcuts` labels navigation shortcuts (recurring, activity, import), and `Credited to` describes people receiving allocated income.

## QA

- JSON parsing passes. `l10n-lint` without `--gtk`, terminology enabled: delta 100 entries, 0 errors/0 warnings; full 3,656-leaf catalog, with expected missing translations disabled, 0 errors/0 warnings.
- Custom full/delta structural checks: no mismatch in runtime variables, ICU control variables, markup, URLs, printf placeholders, newlines or unexpected edits. The complete file has no structural issues.
- `svlang skrivregler`: no writing-rule errors. `svlang svengelska`: no anglicisms. Per-string naturalness: 10.0/10 average, no low-scoring entries. `hunspell-sv` flags only documented ICU/runtime identifiers (`amount`, `count`, `currency`, `entry`, `name`, `one`, `other`, `paid`, `received`, `revenue`, `select`, `size`).
- The project glossary contains no terms. The local FOSS TBX is valid XML with 325,971 entries; terminology lint is clean. Swedish TM exact matches were reviewed individually; uncertain/context-free suggestions were rejected. See [`tm-review-0029.md`](tm-review-0029.md) and [`hunspell-exceptions-0029.md`](hunspell-exceptions-0029.md).

## Blocker

No server upload or readback could occur because Weblate currently locks `messages` after the rebase conflict. A maintainer needs to repair the repository queue and clear the lock. The reviewed delta and local full working file are archived pending that repair.
