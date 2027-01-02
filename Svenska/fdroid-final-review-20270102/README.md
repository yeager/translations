# F-Droid website Swedish review

The local website-docs, website-pages and website-posts PO catalogs contain 2,039, 270 and 4,890 translated entries respectively. No fuzzy or untranslated entries were found by polib. All three pass msgfmt -c, with default-header warnings where applicable.

Full-catalog checks were run with l10n-lint, svlang (skrivregler and svengelska), Hunspell Swedish, Swedish FOSS Terminology and Swedish TM. l10n-lint reports 0 errors and 137, 0 and 430 warnings respectively for docs, pages and posts. The reports include markup, identifiers, quoted text and deliberate punctuation differences. The URL warning for the Kiwix entry reflects the English source's malformed https://www.wikipedia.or, which the Swedish text corrects to https://www.wikipedia.org. Terminology and TM hits are candidates for contextual review, not confirmed errors. The review was performed in batches with additional checks on changed entries.

The F-Droid Swedish Weblate components website-docs, website-pages and website-posts were still unavailable at the latest service check. No upload of these catalogs is verified. The enabled fdroid-sv-po-upload.timer will retry, respecting the shared cooldown and preserving existing translations. The website activation merge request https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688 remains open as a draft. Language creation previously returned HTTP 403. No credentials are included here.

The duplicate plain-text extraction is retained locally. A synthetic example log in it triggered the generic API-key rule, so it is omitted from this archive. The original PO and full QA reports are included.
