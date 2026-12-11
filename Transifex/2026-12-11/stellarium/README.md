# Stellarium Swedish Transifex review

Date: 2026-12-11. Current official release checked: Stellarium 26.3 (released 2026-09-28).

This batch reviewed and completed 118 previously empty entries in the core Stellarium and Remote Control resources, plus planetary feature descriptions and sky culture labels. All 118 were submitted through the Transifex API, marked reviewed using the coordinator role, and fetched back with exact text and `reviewed: true`.

Project snapshot after this batch, checked against all 13 live resource-stat records: 47,922 of 48,390 strings translated, 468 still empty. 15,905 are reviewed; 32,017 translated entries remain unreviewed.

QA: `msgfmt --check` passes for both batches; `l10n-lint` reports no errors or warnings; `svlang svengelska` finds no anglicisms; `svlang skrivregler --enable-interpunktion` finds no writing-rule issues. Placeholders and escaped line breaks were checked. Hunspell flags proper names, protocol/API names and specialist astronomical vocabulary, which were checked manually. Established Swedish terms were cross-checked against Stellarium's Swedish PO files: *stjärnbild*, *asterism*, and *månstation/månhus*.

Artifacts: `live-rows.json` and `stats.json` are the initial snapshots of the five resources with blanks. `live-rows-after.json.gz` shows those same resource records with exact readbacks for this batch. `stats-live-after.json` contains the live stats for all 13 resources. The reviewed PO and TMX files contain the 118 additions.
