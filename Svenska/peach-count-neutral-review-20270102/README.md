# Peach – count-neutral Swedish messages

The Weblate Swedish export contains 489 base keys corresponding to English singular/plural pairs. Several Swedish strings used a plural noun immediately after a count that may be 1. The source Chinese has a single count form in the affected messages.

Fourteen messages across catalog, cleanup, follow, manage and settings were revised to use count-neutral wording. The messages retain their interpolation arguments. All five full Swedish JSON files were uploaded and all 14 values verified by fresh Weblate exports.

The focused messages were checked with msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS terminology and Swedish TM. This review does not resolve Weblate's general plural-form handling or establish that all 489 messages are correct.
