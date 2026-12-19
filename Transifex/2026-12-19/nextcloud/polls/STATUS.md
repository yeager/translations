# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`; latest full API snapshot: 2026-12-19.
- Live resource: 791 source rows and 791 Swedish translations; 0 missing and 0 empty.
- Review coverage: rows 1–350 individually reviewed with stable IDs and exact API targets; 441 remain. All reviewed decisions (350/350) match the latest API snapshot.
- Corrections: 87 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2, 25 in batch 3, 2 in batch 4, 3 in batch 5, 12 in batch 6, 16 in batch 7). Batch 7 has 50 rows and 50 forms.
- TMX: all 350 reviewed source rows are present in the single Nextcloud TMX at `projekt/sv-nextcloud.tmx`; 355 Polls form-level units total. XML parsing, unique TUIDs, source hashes and target hashes verified.
- Batch 7 QA: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings; svlang writing rules, anglicisms and consistency report 0 findings; naturalness average 10.00/10 with 0 findings; Hunspell-SV 0 flags; placeholders and terminal punctuation 0 mismatches.
- For batch 7 the TM audit found 0 prior stable-ID matches and two exact-source matches; both include the reviewed target among context-dependent variants. The Nextcloud Polls source was checked at commit `9f89c3af204727d262862c0051dd4da9f7c9f365`; TM and `swedish-foss-terminology` were consulted.
- Transifex API does not grant reviewer/proofreader flags to the current translator role; the strings are submitted and read back, with those flags unchanged.

Latest records: `review-batch-0001.json` through `review-batch-0007.json`; latest full snapshot: `joined-live-after-0007.json`. The resource review remains active; continue from row 351.
