# Peach – Swedish warning and diagnostic review

Downloaded 11 bilingual Weblate catalogs and checked negation and restriction wording against the English reference. The source Chinese and script context were consulted for the two corrected diagnostics.

“Label” in the link-owner diagnostic refers to the link label, not a trademark. The portrait audit reports the orphan_relink status as a candidate requiring review before files are copied. The Swedish wording now preserves that status name and the review condition.

Both corrections were uploaded as a full Swedish dev JSON file and verified by a fresh export. See changes.json and readback.json. The focused entries were checked with msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS terminology and Swedish TM.

The automated warning scan is selective and does not establish full semantic equivalence.
