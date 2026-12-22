# Balancia `messages` — batch 0028 review (2026-12-22)

## Project and workflow checked before review

- Weblate project components: `messages` and `glossary`. `messages` uses `json-nested`, source `messages/en.json`, and allows Swedish (`effective_new_lang: add`).
- Swedish server statistics before and after this local batch: 1,828/3,656 translated, 0 fuzzy, 23 failing checks. No server strings changed.
- Latest release: [v3.1.0](https://github.com/sebitr/balancia/releases/tag/v3.1.0), published 2026-12-15. Upstream `main` commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` was published 2026-12-21.
- Weblate still reports `locked: true`, `auto_lock_error: true`; translation workflow endpoint returns 404 and repository endpoint returns 403. The component remains locked after its queued rebase conflict. No upload was attempted.
- The complete Swedish file and Weblate English source were downloaded earlier today and retained in the component archive. This batch used the current English export plus live unit checks; no second full Swedish file download was made.

## Batch

- Reviewed the next 100 empty, non-fuzzy targets, positions 2231–2330, covering member/group statistics and recurring expenses.
- Rechecked all 100 target unit IDs through Weblate. All context and source values still match; every target remains empty and non-fuzzy.
- Added 100 Swedish strings locally. No existing translation was corrected in this batch. The local working file now has 2,328/3,656 non-empty values (1,328 remaining); the server remains at 1,828/3,656. These translations are pending the maintainer clearing the lock.
- Read current UI/source context from upstream `group-statistics.tsx`, `group-stats-service.ts`, `recurring-page.tsx`, and `recurring-table.tsx` at the current main commit. In particular, recurring `due` means the scheduled date has passed but the server’s next daily job has not yet generated the entry; it is translated as “Dags att lägga till · servern lägger till posten vid nästa dagliga körning”.

## QA

- JSON parse succeeds. `l10n-lint` without `--gtk`, with terminology enabled: delta 100 entries, 0 errors/0 warnings; full 3,656-key file 0 errors/0 warnings with the 1,328 expected missing-translation findings disabled.
- Structural checks on both the delta and the entire local catalog: no mismatches in placeholders, ICU types/selectors/plurals, markup, URLs, percent signs, plural `#`, newlines or boundary whitespace.
- `svlang skrivregler`: no writing-rule errors. `svlang svengelska`: no anglicisms. Per-string naturalness averages 10.0/10, with no strings below 7. The aggregate plain-text `svlang check` joins adjacent UI labels and misreads the preserved `::.0` ICU number skeleton as punctuation; those are format/input false positives.
- Hunspell exceptions are documented in `hunspell-exceptions-0028.md`; all flagged tokens are ICU/markup placeholders or selectors. No ordinary Swedish spelling error remains.
- The project Weblate glossary has 0 terms. The local FOSS TBX parses as XML and contains 325,971 entries; terminology lint is clean. Gitleaks scanned the review archive and found no leaks.
- Exact lookup in the Weblate, GNOME and Crowdin Swedish TMX files returned 62 candidates for 16 source strings. Each was checked in context. Generic `Hela tiden`, the mojibake `Ãppet`, and verb `Dela` were rejected for these contexts; terminology follows the app’s existing `andel`, `Betalat`, and `Poster` choices where applicable.

## Blocker

No server upload or readback could occur because Weblate has auto-locked the component after the repository rebase conflict. Maintainer repair and unlock are required. The reviewed delta and local full working file are archived here for upload after the lock is cleared.
