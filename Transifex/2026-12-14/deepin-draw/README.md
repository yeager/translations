# Deepin Draw Swedish review — 2026-12-14

Release eligibility: Deepin Draw 6.5.44, 2026-10-30.

## Review status

- Nine Transifex resources contain 724 Swedish rows and 356 unique source/context groups.
- Three unique strings had been reviewed previously; the other 353 unique groups were reviewed in this pass. The 368 duplicate copies were not independently re-reviewed and were synchronized to the approved wording.
- 142 distinct source/context groups were corrected, changing 278 Transifex rows relative to the original snapshot. All 285 affected rows were checked by API readback.
- Current Swedish coverage is 724/724 with zero blank translations. Transifex reviewer flags remain false for this account.
- `row-review-001-724.tsv` records every row, its previous translation variants, final wording and decision. `unique-rows.json` records how duplicate source/context strings were handled.

## Checks

- `msgfmt --check`: passed.
- `l10n-lint` results: see `l10n-lint.txt`.
- svlang Swedish writing rules and anglicism checks: see `svlang-writing-rules.txt` and `svlang-anglicisms.txt`.
- Hunspell-SV results: `hunspell-unknown.txt`; technical names and UI labels were checked manually and not added to the dictionary unless they are valid Swedish words.
- Swedish FOSS terminology queried for canvas/rityta, crop/beskär, pencil/penna, eraser/suddgummi, blur/oskärpa and keyboard shortcut/tangentbordsgenväg. Exact supporting rows are in `terminology-lookups.txt`.

Source, translation and readback API snapshots, correction rationales and per-resource upload receipts are included in this directory.
