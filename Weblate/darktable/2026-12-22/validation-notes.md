# Validation notes

## Changed strings

`msgfmt --check` passes for both `2026-12-22-darktable-sv-reviewed.po` and `2026-12-22-darktable-sv-delta.po`.

`l10n-lint --language sv` and `l10n-lint --language sv --terminology` were run without `--gtk` on both files. Both have 0 errors. The 40-entry delta has one warning: `keyboard-shortcut-missing` for the black-point tooltip because English `B&W` contains an ampersand. The Swedish text spells this out as `svartvita`; it is not an accelerator.

Custom structural checks verify all 6,810 active source keys are represented exactly once, no target is empty or fuzzy, 24 new strings and 16 intentional corrections are the only changes, and placeholders, plurals, markup, URLs, line breaks and accelerator underscores match. Film format identifiers and numeric values remain exact.

## Full-file warnings

The full file has 59 `l10n-lint` warnings and no errors. They were reviewed by category:

- Eight plural warnings are valid Swedish: `element` and `förråd` have identical singular/plural forms; the imported-items and selected-image sentences remain grammatical in both variants.
- Eight accelerator warnings are false positives for literal `B&W` or `copy&paste` text; the corresponding Swedish strings use `svartvitt` or localized wording and have no accelerator markup.
- Thirteen context-prefix warnings refer to pipe-separated search tags in darktable modules. The separators and technical tag names are preserved; translatable tag text is translated where appropriate.
- Thirteen punctuation/end-stop warnings come from older, already reviewed translations whose Swedish sentence punctuation differs from the source. They were retained because the wording is grammatical and punctuation is not a program value.
- The remaining four length-ratio warnings concern valid Swedish terms/compounds. No truncation or changed meaning was found.

The 16 targeted corrections remove the `plugin` terminology warning and the `[PATH]` metavariable warning, and fix the two-period `arbetar..` typo. The old black-point help text was also corrected after direct source-context review.
