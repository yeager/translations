# Azahar Swedish review and QA

Resource: `o:azahar:p:azahar` (2 resources: Android `strings.xml` and desktop `en.ts`). Snapshot fetched from the Transifex API on 2026-12-23.

## Status

- 2,494 source strings and 2,494 Swedish translations; no empty targets.
- All 2,494 rows were already marked reviewed in Transifex before this audit. No duplicate full review was necessary.
- Audited the full live export with the Swedish l10n tools and corrected 10 issues found by the checks; every correction was read back from Transifex and its reviewed flag remains true.
- Recent release requirement met: Azahar 2127.1.1 released in December 2026.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: zero errors and zero warnings after corrections. Informational notes concern long natural translations, official place/product names, a translated proper-name boundary, and Swedish `processor`.
- `svlang skrivregler`: no findings.
- `svlang consistency`: consistent.
- `svlang svengelska`: flags `Setup` only inside the official product name “Azahar Artic Setup Tool”; other setup wording is translated as configuration/installation.
- All corrections, full API snapshots, PO export, QA output and TMX are stored in this directory.

The canonical project TMX is `sv-azahar.tmx`. It contains 2,495 current source/target units including plural variants, plus one genuinely historical-only unit. The old TMX had 5,025 units; entries whose source text exists in the current reviewed resource were replaced by the current reviewed Swedish translation, removing duplicate and stale alternatives.
