# Nextcloud `memegen` — Swedish review

**Date:** 2026-12-14  
**Status:** Complete for the 16 rows in the verified live snapshot.

Every row was reviewed individually with source, context, occurrence, placeholder, and Swedish usage checks. Seven corrections were sent via the Transifex API and verified by readback. The other nine targets were retained. Fresh reconciliation found 16/16 decisions and readbacks, no empty target, no source or target mismatch, no placeholder mismatch, and no reviewer/proofread flag changes.

The term *meme* follows Isof's recommendation **mem**. Existing plural **memer** is correct and retained; Isof also accepts **memes**. Detailed terminology rationale and tool results are in [terminology-and-tool-evidence.md](terminology-and-tool-evidence.md).

## Evidence files

- `memegen-live-final.json`: final API snapshot.
- `memegen-reviewed.json`: row-level review decisions and readback status.
- `memegen-final-reconciliation.json`: counts and final audit.
- `memegen-reviewed.sv.po`, `memegen-reviewed.tmx`: reviewed resource exports.
- `l10n-lint.json`, `svlang-*.json`, `svlang-natural-per-row.json`, `hunspell-*.txt`: QA outputs.

The 16 reviewed forms were added to the canonical Nextcloud TMX in the root of `yeager/swedish-tm`. Next resource in Transifex order: **`memories`**. The project is still in progress.
