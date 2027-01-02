Add a complete Swedish language directory: 577 PHP interface texts, the help page and all three notification email templates. The directory uses `swedish`, matching the existing `sv_SE` mapping in the module's language seed data. Non-translatable definitions and support files are retained.

The localization review also found three English source problems: the block count says “tables” although it limits language packages, the module description is unfinished, and the help page describes ModuleBuilder instead of wgTransifex. Correct these and replace the old manual short link with the direct XOOPS installation guide. Normalize the otherwise empty default PHP template's trailing whitespace when copying it into the new locale.

Validation:
- All 577 PHP texts and four templates were line-reviewed with hunspell-sv, l10n-lint, swedish-tm, svlang and swedish-foss-terminology. Remaining informational/false-positive findings were reviewed individually.
- All 582 PHP definitions are accounted for: 577 texts, one intentionally empty value and four computed values/aliases.
- All 11 PHP files in the new locale pass `php -l`; the review catalogues pass GNU gettext format checks.
- Native PHP string round-trips, constant names, format arguments (including custom `%p`, `%l`, `%t`), HTML, Smarty tokens, email variables and newline counts are verified. Copyright comments are preserved.
- `git diff --check` passes. English PHP edits change only text literals and trailing whitespace.

XOOPS installation, rendered UI and Smarty execution have not been tested. Swedish was not uploaded to Transifex: the project API returns 404 with the available credentials, and approval of the Swedish join attempt could not be verified. Existing platform targets could therefore not be compared. This PR provides a complete source-based locale for maintainer review; any Transifex import should first be checked against its current resource versions.
