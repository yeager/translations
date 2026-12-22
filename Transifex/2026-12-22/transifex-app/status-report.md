# Transifex app — Swedish completion

Date: 2026-12-22
Project/resource: `o:transifex:p:transifex-app:r:transifex-app`
Language: Swedish (`sv`)
Activity: Transifex's own translation resource changed on 2026-12-21, so the project is active.

## Duplicate-work check

The `yeager/translations` archive contains a full manual row-review snapshot from 2026-12-20 covering all 8,388 existing Swedish translations. The 1,201 target changes since that snapshot all match entries in the archived correction list and its live readbacks; no unarchived changes were found. The source text for those 8,388 strings is unchanged. Only two newly added strings were untranslated, so only those two were reviewed and translated.

## Result

- Before: 8,388/8,390 translated; 2 untranslated.
- Added: 2 new translations; 0 existing translations changed.
- After: 8,390/8,390 translated; 0 untranslated.
- API PATCH readback: 2/2 exact.
- Blockers: none.

## Validation

- `msgfmt --check --check-format`: passed.
- `l10n-lint --language sv_SE`: passed with no warnings.
- `svlang check`: 10.0/10, no findings.
- `svlang skrivregler`: no writing-rule errors.
- `hunspell-sv`: no unknown words in the two new targets.
- Custom placeholder, markup, newline and URL comparison: 0 issues. The `$(n)` placeholder is unchanged.
- Relevant template occurrences were checked: `order_form.html:87` and `signup_form.html:210`.
