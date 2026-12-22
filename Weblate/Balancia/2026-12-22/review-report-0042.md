# Balancia batch 0042 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

Fresh Weblate API checks before review: current project/component list, Swedish statistics, workflow and source queue. `messages` remains locked (`locked=true`, `auto_lock_error=true`); workflow API returned 404 and repository API 403. Swedish stats: 1,828/3,656 translated (50%), 0 fuzzy. Latest release is v3.1.0, published 2026-12-15; upstream main commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21.

## Review

Reviewed all 28 current empty strings: recovery-key rotation, cloud-provider administration and the last password-setting/error messages. Consulted the current backup management, admin-provider/network controls and authentication source. Added 28 translations; corrected 0 existing translations. The local Swedish JSON now has all 3,656 source keys translated and 0 empty strings. Live postflight confirmed all 28 IDs, contexts and sources still match; server targets remain empty and non-fuzzy. No upload was attempted while locked.

## Validation

- `msgfmt --check`: passes with complete PO headers.
- Delta and full `l10n-lint` both without `--gtk` and with terminology: 0 errors, 0 warnings.
- JSON parse and custom comparisons: no placeholder, ICU selector/branch, markup, URL/domain, accelerator, percent, newline or boundary-whitespace mismatches.
- `svlang` writing rules, anglicism scan and consistency pass. Per-string naturalness: 9.95/10 average and 8.71/10 minimum; none below 8.
- Hunspell exceptions documented in `hunspell-exceptions-0042.md`. Parsed the full Swedish FOSS TBX and inspected 6 exact-source matches. All 16 exact Swedish TM candidates from GNOME, Crowdin and Weblate were reviewed individually; none was accepted automatically. The Weblate glossary is empty.

Gitleaks scanned the archive and found no leaks.

## Blocker

The Weblate repository rebase conflict still locks this component. The local file is fully translated and all batches are archived, but Weblate remains at 1,828/3,656 (50%). Upload and server readback remain blocked until the maintainer unlocks `messages`.
