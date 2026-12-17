# Audacity 4 Swedish row review

Fresh Transifex API inventory for `o:audacity:p:audacity:r:audacity4` contains 4418 Swedish rows. 4272 have been reviewed and API-readback verified; 146 remain. This includes 1670 rows whose exact source and current target match the reviewed Audacity 3 PO, plus 2602 individually reviewed rows.

All 0 currently empty targets have been filled and read back. Batches 001–052 are archived with source, context, previous target, reviewed target, tool outputs, and API readback. Each reviewed batch is checked with `l10n-lint` including `inconsistent-punctuation`, plus svlang and the reviewed Hunspell-SV dictionary. Batches 048–052 reviewed 250 rows and corrected 50 translations; all 250 rows were confirmed by API readback.

The terminal punctuation check compares the actual ending mark, not only whether a string has any punctuation. It allows known typographic equivalents such as `...` and `…`, matching terminal quote style, and explicitly recognized abbreviations. Findings require review; they are not blindly auto-corrected.

`reviewed-rows-all.json` and `review-progress.json` track row coverage. The Audacity Transifex TMX is kept at the root of `yeager/swedish-tm`.
