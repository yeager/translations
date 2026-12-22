# Balancia batch 0033 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

Checked the live component list, Swedish statistics and workflow. `messages` is nested JSON and remains locked with `auto_lock_error=true`; the `glossary` component is TBX with no terms. Latest release is v3.1.0, published 2026-12-15; current upstream `main` commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21. Weblate stats remain 1,828/3,656 translated (50%), 0 fuzzy and 23 failing checks. Workflow API returned 404 and repository API 403.

## Review

Reviewed 100 current empty strings (positions 2732–2831): receipt error/review, item assignment, and reminder composition. Read current upstream `receipt-review.tsx`, `item-assignment.tsx`, `remind-sheet.tsx`, and reminder message logic. Added 100 translations, corrected 0 existing translations. Local progress is 2,828/3,656 (828 still empty). Live postflight verified all 100 IDs, contexts and sources still match; all targets remain empty and non-fuzzy. No upload was attempted while locked.

## Validation

- `msgfmt --check` passes for the delta PO.
- Delta and full `l10n-lint` without `--gtk`: 0 errors and 0 warnings; expected untranslated entries excluded on the full catalog.
- JSON and custom checks pass: variables, plural categories, markup, URLs, accelerator markers, percent signs, newlines and boundary whitespace.
- `svlang` writing rules, anglicism scan (with interpolation keys removed from prose scan) and consistency checks pass. Per-string naturalness: 10.0/10 average; no low scores.
- Hunspell exceptions and TM/TBX choices are documented in adjacent files.

## Blocker

Weblate still reports the component locked by an unresolved repository rebase conflict. The reviewed delta is local and archived; upload/readback of translations cannot proceed until the component is unlocked.
