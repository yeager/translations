# Stellarium Swedish localization — 2026-12-12

## Current status

Fresh Transifex API data and per-row readbacks report 48,390 translated rows: 22,575 reviewed and 25,815 unreviewed. All 11,790 rows in the selected scope are reviewed. Sky Cultures, Sky-culture descriptions and Planetary Features remain excluded. See [scope-audit.md](scope-audit.md) and [live-status-summary.json](live-status-summary.json).

## Batch 030: constellation names and genitives

Reviewed 88 IAU constellation labels and 88 catalog genitives. Each Swedish constellation label matches the Swedish name list at [Namnen.se](https://namnen.se/stjarnbilder-alla-88-med-svenska-namn/); Latin genitives are retained as standard catalog forms. No target text changed. All 176 rows were marked reviewed via the Transifex API and then read back successfully.

Quality checks: `l10n-lint` found 0 errors and 0 warnings; `svlang` found no anglicisms, writing-rule issues or per-entry naturalness issues. Hunspell flags `Eridanus` and `Berenikes`, both proper forms. The terminology glossary contains no applicable core or sky-catalog entries. TM reconciliation added all 176 IDs to the project and aggregate Stellarium TMX files.

Artifacts include the two reviewed PO files, proposal and API readback JSON, QA outputs, TMX batch and refreshed full API snapshot. The refreshed statistics show 100 additional reviews in excluded Planetary Features during the status refresh; no excluded rows were inspected or changed.

Historical batches 011–021 and earlier API reconciliation artifacts are retained in this archive. Their counts describe those earlier checkpoints; the current totals are in the scope audit and live summary. No upstream issue, pull request or report was opened.


## Batch 031

17 in-scope strings corrected, marked reviewed, and verified by fresh Transifex API readback. The PO patch and TMX batch are included. Scope exclusions remain Sky Cultures and Planetary Features.
