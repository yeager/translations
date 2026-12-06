# bareFTP Swedish review

- Project: Chreide / bareFTP
- Resource: `master`
- Live Transifex resource: 160 Swedish strings; none were untranslated or previously marked reviewed.
- Review: all 160 source and target pairs were inspected. Exact Transifex TM matches were compared for every row; 30 translations were corrected. All 160 rows are marked reviewed.
- API verification: the final full-resource readback confirmed all 160 targets and all 160 reviewer flags.
- Quality checks: writing rules passed for the full target file and prose sample. The prose-focused svlang score was 10/10; the mixed file score is lower because it contains short UI labels, mnemonics, code and brand names. Hunspell found no ordinary Swedish words left to fix; remaining flags are protocol/product names and the FTP literal `anonymous`.
- l10n-lint: 0 errors. Four punctuation notices come from two English source strings that end in `..`; Swedish uses a proper ellipsis.
- Tool correction: `ohanterad`, `ohanterade` and `ohanterat` were present in Hunspell’s base dictionary but missing from the expanded dictionary. Added those forms and regression cases on `yeager/hunspell-sv` main; no release was created.

The full receipt, source/target lint catalog, lint output, exact TM comparison and QA logs are stored alongside this file.
