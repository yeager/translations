The Swedish WordPress overrides label **Edit Site** as “Visa Bok” (view book), and the storage-quota override uses an already translated Swedish string as its key. `override_core_strings()` looks up the original English WordPress msgid, so that quota override cannot match.

Correct the edit action, repair the quota lookup key and its Swedish wording, and complete the eight missing book-deletion messages using the current English overrides as the reference. All 14 book-context overrides now have Swedish text; the network context retains only the two shared entries. Also use normal Swedish sentence casing and consistent book labels.

Validation:
- `php -l languages/core-sv-se.php` and `git diff --check` pass.
- Exercised the unmodified upstream `include_core_overrides()` and `override_core_strings()` functions with locale `sv_SE`, separate book/network processes and identity translation-catalog stubs: all 14 book entries and both network entries resolve exactly. Unrelated strings keep the WordPress fallback; book-only overrides do not leak into the network context.
- Reviewed all 14 translations with hunspell-sv, l10n-lint, swedish-tm, svlang and swedish-foss-terminology. Compiled the QA messages as GNU MO and verified all three parameterized messages with native PHP `vsprintf`.

A full WordPress instance, browser layout and the repository's full PHPUnit suite were not run. In a Swedish installation, check the book admin edit/visit labels, storage-quota notice and book-deletion flow; the network dashboard should retain its existing scope.

This contribution was prepared with AI assistance (Codex). This PR changes only `languages/core-sv-se.php`; the larger Swedish PO review is being handled separately.
