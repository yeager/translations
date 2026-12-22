# Weblate check review

Reviewed all 35 units currently marked `has:check` after upload using the Weblate interface's check labels and API source/target/context values. No additional translation change was warranted.

- **Återanvänd översättning:** 20 units. The pairs are case variants or semantically equivalent labels, such as `Hash generator` / `Hash Generator`, `Copy to Clipboard` / `Copy to clipboard`, `indent` / `indentation`, and singular/plural CRON labels. The shared Swedish text is natural and accurate.
- **Oförändrad översättning:** 19 occurrences. These are valid cognates (`Exponent`, `Precision`, `Decimal`, `Hexadecimal`, `representation`), established technical names/identifiers (`Base64`, `PSourceFunc`, `blake3`, URI), or correct words already matching Swedish (`Certificate` category labels are translated; the unchanged entries are different items).
- **Identiska pluralformer:** 2 occurrences for “The document is valid against the provided schema.” Both source plural forms are identical and the natural Swedish result is identical.
- **Flera versaler:** 1 occurrence on `PSourceFunc`, a technical identifier that must remain unchanged.

The exact API units, order and decisions are in `weblate-check-review.json`. These are valid check warnings, not unresolved translation defects.
