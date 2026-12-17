# Audacity 4 Swedish row review

Fresh Transifex API inventory for `o:audacity:p:audacity:r:audacity4` contains 4418 Swedish rows. 4418 have been reviewed and API-readback verified; none remain. This includes 1670 rows whose exact source and current target match the reviewed Audacity 3 PO, plus 2748 individually reviewed rows.

All 0 currently empty targets have been filled and read back. Batches 001–055 are archived with source, context, previous target, reviewed target, tool outputs, and API readback. Each reviewed batch is checked with `l10n-lint` including `inconsistent-punctuation`, plus svlang and the reviewed Hunspell-SV dictionary. Batches 048–055 reviewed 396 rows and corrected 79 translations; all 396 rows were confirmed by API readback. One previously reviewed context variant was also corrected retroactively and API-confirmed.

The terminal punctuation check compares the actual ending mark, not only whether a string has any punctuation. It allows known typographic equivalents such as `...` and `…`, matching terminal quote style, and explicitly recognized abbreviations. Findings require review; they are not blindly auto-corrected.

`reviewed-rows-all.json` and `review-progress.json` track row coverage. A full live API reconciliation on 2026-12-17 verified every source and target. Two targets were corrected retroactively and read back. `review-progress.json` marks all 4,418 rows complete. The Audacity Transifex TMX is kept at the root of `yeager/swedish-tm`.
