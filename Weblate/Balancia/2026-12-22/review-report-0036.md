# Balancia batch 0036 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

Checked the live component list, Swedish statistics and workflow. `messages` remains locked with `auto_lock_error=true`; the `glossary` is TBX with no terms. Latest release is v3.1.0, published 2026-12-15; current upstream `main` commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21. Weblate stats are 1,828/3,656 translated (50%), 0 fuzzy and 23 failing checks. Workflow API returned 404 and repository API 403.

## Review

Reviewed 100 current empty strings (positions 3032–3131): receipt-scan summary, repayment details and outcomes, saved/error states, deletion, duplicate detection and voice-input controls. Consulted current receipt blocks, entry form, settlement outcome logic and voice control source. Added 100 translations, corrected 0 existing translations. Local progress is 3,128/3,656 (528 still empty). Live postflight verified all 100 IDs, contexts and sources still match; targets remain empty and non-fuzzy. No upload was attempted while locked.

## Validation

- `msgfmt --check` passes for the delta PO.
- Delta and full `l10n-lint` without `--gtk`: 0 errors and 0 warnings; expected untranslated entries excluded on the full catalog.
- JSON and custom checks pass: variables, ICU selectors/branches, markup, URLs, accelerator markers, percent signs, newlines and boundary whitespace.
- `svlang` writing rules, anglicism scan (with interpolation keys removed from prose scan) and consistency checks pass. Per-string naturalness: 10.0/10 average, no low scores.
- Hunspell exceptions and TM/TBX decisions are documented in adjacent files.

## Blocker

Weblate still reports the component locked by an unresolved repository rebase conflict. The reviewed delta is local and archived; upload/readback of translations cannot proceed until the component is unlocked.
