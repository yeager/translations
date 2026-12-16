# OctoPrint Swedish review — 2026-12-16

Transifex project `o:octoprint:p:octoprint`, resource `Messages`, Swedish (`l:sv`).

- All 1,982 active rows were reviewed individually against their source, context, terminology, markup, variables and terminal punctuation.
- 196 unique corrections were submitted and all 196 were verified by a final live API readback.
- The full reviewed Swedish catalog is in `reviewed.sv.po`; per-row decisions are in `reviewed-rows.json` and `line-review-coverage-0001-1982.json`.
- Explicit terminal punctuation checks: 0 findings across all 1,982 entries.
- `l10n-lint`: 0 errors and 14 findings across four rules (markup boundary, forbidden-term substring in code identifiers, length ratio, and unchanged product names); report retained for inspection.
- `msgfmt --check` passes. Hunspell and svlang output are retained as review aids; their lists include code, markup, product names and structured UI fragments.
- The OctoPrint TMX was updated from the reviewed results and all 1,982 translation units were checked against the reviewed catalog.

`final-api-readback.json` records that every submitted correction matches the current Transifex value.
