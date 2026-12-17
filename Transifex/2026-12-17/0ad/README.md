# 0 A.D. Swedish row review

The live Transifex API snapshot contains 7,486 rows across 18 resources. The project meets the 24-month release rule: the official site records Release 28 on 2026-02-18. All live rows were already marked reviewed in Transifex, but the prior local record documented only selected corrections, so this pass tracks actual row-by-row coverage separately.

Rows 1–950 have now been reviewed line by line. Three hundred fourteen unique corrections are verified in Transifex, including reviewed status. `review-progress.json` is the authoritative coverage count; 6,536 rows remain.

All nineteen batches passed `l10n-lint` with zero errors and warnings. Informational findings concerned unchanged proper names or a long faction label. Swedish writing-rule and anglicism checks passed. Hunspell and `svlang` only flagged technical placeholders, acronyms, or proper names. Source-code context informed the corrections to the mod label and the message shown when no mods are enabled.

Batch 601–650: 13 corrections were submitted and read back with reviewed status. `l10n-lint` reported zero errors and warnings; its single informational finding concerns a placeholder at the start of the source and a Swedish sentence at the start of the target. `svlang` naturalness scored 10.0/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and a time format.

Batch 651–700: 28 corrections were read back from Transifex with reviewed status. This included restoring the em dash before author attributions in 16 quote strings. `l10n-lint` reported zero errors and warnings; its single informational finding concerns a placeholder boundary. `svlang` naturalness scored 10.0/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 701–750: 48 corrections were read back with reviewed status. This included restoring source attribution dashes, correcting mistranslations and spelling, and standardizing classical author names against NE. Nineteen follow-up citation-name patches across rows 651–750 were also read back. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.3/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 751–800: 41 corrections were read back with reviewed status. They correct mistranslations in historical quotations, localize proper names and repair Swedish syntax. One duplicate-gloss warning was fixed and read back. `l10n-lint` then reported zero errors and warnings; `svlang` naturalness scored 9.5/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 801–850: 42 corrections were read back with reviewed status. They correct mistranslations in quotations, incomplete citations, title and name forms, and several unidiomatic constructions. Three punctuation/duplicate-word warnings were fixed and read back. `l10n-lint` then reported zero errors and warnings; `svlang` naturalness scored 8.4/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 851–900: 37 corrections were read back with reviewed status. They fix mistranslations, punctuation, historical names and unidiomatic prose. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.3/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and proper names.

Batch 901–950: 17 corrections were read back with reviewed status. They correct an English remainder, a placeholder boundary error, chat and hotkey labels, and several UI status messages. `l10n-lint` reported zero errors and warnings; `svlang` naturalness scored 9.9/10, with no anglicisms or writing-rule findings. Hunspell flagged only placeholders and technical tokens.
