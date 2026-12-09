# Deepin Device Manager Swedish line review

The live Transifex snapshot contains 1,474 rows. Batches `0500–0599`, `0600–0699`, and `0700–0761` have been reviewed line by line and all 200 main-resource rows were read back from the Transifex API. Batch 500–599 corrected eighteen current-resource translations and synchronized one exact source/context duplicate. Batch 600–699 corrected thirteen current-resource translations and synchronized five exact legacy duplicates. Batch 700–761 corrected one punctuation error in a feedback prompt. Technical CUPS and UPower field identifiers were retained as identifiers; user-facing labels and driver-manager messages were checked in context.

The main resource is reviewed through rows 0–761 (762 of 762). Legacy `DeviceBaseInfo` rows 13–112, 113–213, and 214–315 are also reviewed (300/700). Across all live resources, 1,062 of 1,186 distinct source/context pairs have review evidence; exact matching duplicates extend that to 1344 covered rows, leaving 130 live rows uncovered. The project review is complete: every live source/context pair and all 1,474 resource rows have review evidence and API readback.

The reviewed batches are API-readback verified. Batch 600–699 QA: `msgfmt --check` passes for 100 entries; l10n-lint reports 0 errors and 0 warnings; svlang reports a naturalness score of 10/10 and no issues; `skrivregler` reports 0 issues. Hunspell flags technical names, protocol identifiers, and several technical compounds; see `batches/0600-0699/hunspell.txt`.

Number spelling in batch 500–599 follows [ISOF's guidance](https://frageladan.isof.se/faqs/27138). Batch evidence, PO exports, QA output, and API receipts are stored below `batches/`.

Transifex reviewer flags remain unset: the account has translator-level access, and an earlier test received HTTP 403 `permission_denied`.

Batch 700–761 QA: `msgfmt --check` passes for 62 entries; API readback verified all 62. One punctuation correction was saved.

Retroactive correction: `ansiversion` is an `lshw` raw configuration key, so its target was restored from the erroneous `ANSI-version` to `ansiversion` in the main resource, evidence, and TMX.

Legacy rows 13–112 were read back from Transifex. Twelve target corrections reused already reviewed terminology or clarified hardware field labels; technical keys were retained.

Legacy batch 13–112 QA: 100 entries passed `msgfmt --check`; l10n-lint found 0 errors and 0 warnings; svlang score 10/10 with no issues; skrivregler reports 0 issues. One informational punctuation-boundary note concerns replacing “Core(s)” with the clearer Swedish “Processorkärnor”.

Legacy rows 113–213 QA: 100 entries passed `msgfmt --check`; l10n-lint found 0 errors and 0 warnings; svlang score 10/10 with no issues; skrivregler reports 0 issues. Nine corrections reuse reviewed terms for latency, lshw labels, Bluetooth pairability, memory fields, and device power state.

Legacy rows 214–315 QA: 100 entries passed `msgfmt --check`; l10n-lint found 0 errors and 0 warnings; svlang score 10/10 with no issues; skrivregler reports 0 issues. Six corrections carry over the previously reviewed terms for runtime size, serial number, memory set, subvendor, volatile capacity, and wake-up type.

Final batch: 130 live rows across 124 distinct source/context pairs were reviewed and read back. Six exact desktop/policy duplicates were checked and kept in sync. A full-project exact source/context audit found nine stale duplicate targets; all were synchronized to the reviewed main-resource translations and read back from the API. Twenty-six targets were corrected, including joined number compounds, number capitalization, CPU threads, monitor refresh-rate formatting, and policy punctuation. Final QA is recorded in `batches/final-unreviewed/`. The project now has 1,186 distinct source/context pairs reviewed, all 1,474 resource rows covered, and zero untranslated strings.

Transifex reviewer flags remain unset: the account is translator-level; an earlier reviewer-flag request returned HTTP 403.

TMX was rebuilt with one TU per unique source/context pair (1,186 TUs), with all Transifex row IDs and resource IDs retained as metadata.
