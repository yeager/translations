# Balancia batch 0032 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

The current component list contains `messages` and an empty `glossary`. The latest release is v3.1.0, published 2026-12-15; upstream `main` commit `f8d01713` is dated 2026-12-21. Weblate reported 1,828/3,656 Swedish strings translated (50%), 0 fuzzy, and 23 failing checks. The component remains locked with `auto_lock_error=true`; the workflow endpoint returned 404 and the repository endpoint 403.

## Review

Reviewed the next 100 current empty strings (positions 2631–2730), covering notification preferences, group notification actions and receipt scanning. Consulted current UI source/context. Added 100 translations and corrected 0 existing translations. Local progress is now 2,728/3,656, with 928 empty. The live postflight verified all 100 source/context pairs still match and all targets remain empty and non-fuzzy. Server statistics remain unchanged; no upload was attempted while locked.

## Validation

- JSON parsed; 100 delta rows; 3,656 source and target leaves; no structural issues.
- `l10n-lint` without `--gtk`: delta 0 errors/0 warnings; full file 0 errors/0 warnings (expected untranslated entries excluded).
- Custom checks: variables, markup, URLs, percent signs, newlines, boundary whitespace and ICU structure passed.
- `svlang`: writing rules passed, no anglicisms, consistency passed; naturalness average 9.97/10, no low scores.
- Hunspell exceptions and individually reviewed TM/TBX decisions are documented in the adjacent files.

## Blocker

Weblate’s unresolved rebase conflict keeps this component locked. The reviewed changes are local and archived; upload and server readback cannot proceed until a maintainer unlocks/fixes the component.
