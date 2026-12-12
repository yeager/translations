# Weblate Swedish localization review — 2026-12-12

Full reviewed Swedish catalogs are included for the components changed in this run, with local proposals, QA reports and API readback. The Documentation PO includes all 14,443 active entries. Obsolete strings were left untouched.

## Result

- 142 units uploaded across eight non-documentation components.
- 465 Documentation units reviewed and submitted; 464 are marked translated in Hosted Weblate. Unit 233460698 remains “needs rewriting” because both enforced reStructuredText checks report “The reStructuredText is too long to check.” Its reviewed Swedish target is included in the PO but excluded from the translation memory until Hosted Weblate marks it translated.
- No strings were approved.

## Quality checks

`msgfmt --check --check-format` passed. `l10n-lint` found no errors; its 168 warnings were pre-existing and none applied to the changed strings. Swedish writing-rule checks found no issues. The anglicism scan’s 15 hits are mainly technical identifiers and source-exact reStructuredText labels required by Hosted Weblate checks.
