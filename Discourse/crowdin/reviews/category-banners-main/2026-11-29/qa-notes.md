# QA notes — Category Banners

- Enum values `all`, `no_sub`, and `only_sub` remain byte-for-byte unchanged, and the three-line `value - explanation` layout is preserved.
- `NAMES` emphasis is reflected by the explicit Swedish “namn”.
- No placeholders, markup, accelerators, plurals, or shortcuts occur.

- `l10n-lint` reports one boundary-character note because the translated fixed title is enclosed in Swedish quotation marks; the full sentence is grammatical and complete. No errors or warnings were reported.
- Hunspell flags only the unchanged enum values and the valid Swedish plural `emojier`; all are documented.
