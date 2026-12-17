# Parted 3.8.14 Swedish catalog review

The complete active Swedish catalog was checked against its English source strings. It contains 587 active entries, all translated, with no fuzzy or empty entries. Obsolete entries were preserved without review. The review suggests changes to 116 active entries. The original PO file is included beside the review copy.

## Main findings

- Several messages need clearer Swedish or corrected meaning. These include the `--dry-run` description, a missing partprobe instruction, disk geometry and GPT messages, and the resizing prompts.
- In the GNU Hurd diagnostics, “translator” names a Hurd translator process. Translating it as an ordinary person who translates text gives the wrong meaning.
- Some command help has grammatical problems or confuses an optional argument with a required one.
- Several signal diagnostic strings retain English explanations. The proposal translates these explanations while retaining the signal identifiers.
- The quotes used to wrap shell arguments need distinct opening and closing Swedish quotation marks.
- The stock “report bugs” strings contain additional Translation Project contact text and extra line breaks. These are retained in the review copy for the translator to decide whether they are intentional in runtime output.
- The copyright/license string includes an added Swedish legal note. It was retained for review because it may be an intentional convention.

## Tool results

- `msgfmt --check --statistics`: 587 translated messages, no format errors.
- `l10n-lint`: 4 errors and 30 warnings. The four escaped-newline errors are all in existing entries that append Translation Project contact text or the Swedish legal note. There are also warnings for those additions, duplicated wording and display syntax such as percentages.
- `svlang svengelska`, `svlang skrivregler`, and `svlang consistency`: no findings.
- `hunspell-sv` was run on the reviewed target strings. The unknown-word list includes technical names, command-line options, identifiers, and compounds that need human interpretation.
- Translation memory and the Swedish FOSS terminology list were consulted for terminology and exact matches. Existing corpus matches were treated as suggestions because this catalog is older and can contain the same defects being reviewed.

## Files

- `parted.sv.original.po`: downloaded source copy.
- `parted.sv.reviewed.po`: review copy with proposed changes. Nothing was submitted upstream.
- `parted.sv.patch`: diff from source copy to review copy.
- `proposed-changes.json`: old and suggested strings with source references.
- `line-review.csv`: status for every active string.
- QA reports are stored alongside these files.
