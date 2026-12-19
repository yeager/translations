# Audacity Swedish review, 2026-12-19

Full current scope: Audacity 3 (4,521 rows) and Audacity 4 (4,476 rows), 8,997 rows total. Earlier review evidence covered the Audacity 3 resource and 4,375 of Audacity 4; the 101 uncovered current rows were reviewed individually. Eighty empty rows were translated, 21 existing targets were rechecked, and six additional existing Audacity 3 rows with terminology or punctuation problems were corrected.

A complete API readback found 8,997 current rows, no empty targets, no missing/new IDs relative to the export, and no differences from the saved targets.

The full PO export has 8,996 unique gettext entries because two resource rows share an identical source/context/target key. The canonical TMX in swedish-tm contains all 8,997 current Transifex rows as 9,025 language units, plus 522 older reviewed units whose IDs are no longer live. Existing active IDs were replaced with the latest API readback; older inactive IDs remain as historical memory. Total: 9,547 units.

QA: `msgfmt --check` passes; full-catalog `l10n-lint` reports zero errors and zero warnings; 101 new rows pass per-row svlang, placeholders, terminal punctuation, repeated-letter and whitespace checks. Hunspell accepts `spektrogram` after the verified dictionary update.

The Audacity 4 duration suffixes `%1d` and `%1s` were checked against the source comments in `timedrecordingformatter.cpp`; their Swedish spaced forms retain the Qt `%1` placeholder.
