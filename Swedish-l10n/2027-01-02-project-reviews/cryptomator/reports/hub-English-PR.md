## Summary

Swedish translations already exist in `sv-SE.json`, but the file is not imported or registered. Swedish browser preferences therefore fall back to English, and Swedish is absent from the profile language selector.

Complete the 61 missing Swedish messages, correct seven existing count/wording errors, and register `sv-SE` for messages, browser-language detection, date formats and number formats. Add the language-name entry so the selector can display Swedish. The resulting Swedish catalogue has 694 messages, including the new language label.

Also clarify the reactivation warning in English and Swedish: reactivation would exceed the licensed seat limit, rather than asserting that it is already exceeded. This follows the maintainer’s clarification in #515.

Fixes #515

## Validation

- Reviewed the entire Swedish catalogue using hunspell-sv, l10n-lint, swedish-tm, svlang and swedish-foss-terminology. No remaining real errors; the three svlang “Community” findings refer to the product-tier name “Community Edition”.
- Compiled all 694 English and Swedish messages and checked their interpolation using Vue i18n 11.4.24. Placeholder identities and counts are preserved.
- Transpiled and ran the actual i18n module with TypeScript 6.0.3. Verified Swedish detection for `sv`, `sv-SE`, `sv_SE` and `sv-FI`, message loading, Swedish date/percent formatting and preservation of the 13 previously registered locales.
- Confirmed that the existing profile selector enumerates `Locale`, so registration exposes the new option.
- JSON roundtrip and `git diff --check` pass. The English catalogue adds the Swedish language label and clarifies the reactivation warning.

Full frontend typechecking/builds and authenticated application UI smoke tests were not run. The module checks above were run in isolation.

## Checklist

- [ ] I have run the tests locally and they pass
- [x] I have used generative AI tools to create this contribution and fully understand, reviewed, and tested the result (see [Use of Generative AI](https://github.com/cryptomator/.github/blob/main/CONTRIBUTING.md#-use-of-generative-ai))
- [x] I agree to follow the [Code of Conduct](https://github.com/cryptomator/.github/blob/main/CODE_OF_CONDUCT.md)

AI assistance: prepared and reviewed with Codex. The local catalogue and module checks described above passed; the full-app test checkbox is intentionally left unchecked.
