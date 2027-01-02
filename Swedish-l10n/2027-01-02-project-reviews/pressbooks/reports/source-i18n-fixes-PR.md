Book invitations display raw role slugs with English a/an articles, while the cover-title UPPERCASE option and theme-unlock link bypass gettext. Resolve and translate the invited book’s registered role name, preserve unknown-role fallback, and restore the multisite blog stack after each lookup. Make both hardcoded interface labels translatable.

Also point the book-language translation help to the current Pressbooks Open Source Crowdin project and report queued export jobs as queued in both singular and plural. These issues were found while completing and reviewing the Swedish catalogues.

Validation:
- PHP syntax checks and `git diff --check` pass for all six changed files.
- An isolated native-PHP fixture executes the actual Invitations class for standard, custom and unknown roles; it verifies localized labels, destination links and restoration of the original blog and stack.
- Actual changed PHP expressions were exercised with reviewed Swedish gettext values: cover-option machine values and unlock destination remain intact, and English queue messages correctly report one/two queued jobs.
- The existing WordPress invitation test expectation is updated; additional tests cover localized per-site custom roles, blog-stack restoration and unknown-role fallback. The full WordPress/PHPUnit suite was not run locally; the standalone fixtures use WordPress/Collection stubs.

The existing dev-branch update-pot workflow can regenerate the catalogue after merge. The two newly exposed Swedish labels have been separately reviewed with hunspell-sv, l10n-lint, swedish-tm, svlang and swedish-foss-terminology.

AI assistance: Codex was used for implementation, translation review and targeted validation.
