# Balancia batch 0039 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

Fresh Weblate API checks before review: current project/component list, Swedish statistics, workflow and source queue. `messages` remains locked (`locked=true`, `auto_lock_error=true`); workflow API returned 404 and repository API 403. Swedish stats: 1,828/3,656 translated (50%), 0 fuzzy. Latest release is v3.1.0, published 2026-12-15; upstream main commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21.

## Review

Reviewed 100 current empty strings (positions 3332–3431): telemetry test reporting, demo access and cloud backup setup, recovery-key handling, providers and connection fields. Consulted current backup settings/overview/setup components, provider and age-key implementation, backup documentation, and telemetry source. Added 100 translations; corrected 0 existing translations. Local progress is 3,428/3,656, with 228 empty. Live postflight confirmed all 100 IDs, contexts and sources still match; server targets remain empty and non-fuzzy. No upload was attempted while locked.

Preserved runtime placeholders, `age-keygen`, the public-key prefix `age1`, the exact provider folder name `Balancia Backups` and provider names. User-facing instructions and headings were translated naturally.

## Validation

- `msgfmt --check`: passes with complete PO headers.
- Delta and full `l10n-lint` without `--gtk`: 0 errors, 0 warnings. The full catalog check disables only the expected missing-translation rule.
- JSON parse and custom comparisons: no placeholder, ICU selector/branch, markup, URL/domain, accelerator, percent, newline or boundary-whitespace mismatches.
- `svlang` writing rules and consistency pass. The two anglicism flags are documented exact names: `Swiss Backup` and `Balancia Backups`. Per-string naturalness: 9.98/10 average, 8.46/10 minimum; none below 8.
- Hunspell exceptions documented in `hunspell-exceptions-0039.md`. Parsed the full Swedish FOSS TBX and inspected 18 exact-source matches. All 45 exact Swedish TM candidates from GNOME, Crowdin and Weblate were reviewed individually; none was accepted automatically. The Weblate glossary is empty.

Gitleaks scanned the archive and found no leaks.

## Blocker

The Weblate repository rebase conflict still locks this component. Reviewed files and reports are archived locally pending resolution. Upload and server readback remain blocked until the maintainer unlocks `messages`.
