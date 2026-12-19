# SuperTux Swedish review

## Scope and progress

The project contains 2,418 strings in 25 resources. This session reviewed 164 rows across four bonus-level resources (`bonus-1`, 41 rows; `bonus-2`, 33 rows; `bonus-3`, 50 rows; `bonus-4`, 40 rows). Nineteen translations were improved and submitted through the Transifex API; all nineteen were read back successfully. The remaining 145 targets in these resources were reviewed and kept.

The account has translator permission for SuperTux, not reviewer permission, so the review did not set Transifex's reviewer-only `reviewed` flag. The records here document line review; they do not claim that the UI marks these rows reviewed.

## Checks

`msgfmt --check`, `l10n-lint --language sv --terminology`, `svlang skrivregler`, and `svlang svengelska` passed on both reviewed catalogs. Hunspell flags only names, game identifiers, a smiley, and game title fragments. All were checked in context.

## Files

- `bonus-1-line-review.json`, `bonus-2-line-review.json`, `bonus-3-line-review.json`, and `bonus-4-line-review.json`: decisions, rationale, and proposed target for each row.
- `bonus-1-reviewed.sv.po`, `bonus-2-reviewed.sv.po`, `bonus-3-reviewed.sv.po`, and `bonus-4-reviewed.sv.po`: reviewed catalogs.
- `api-write-readback.json`, `bonus-2-api-write-readback.json`, `bonus-3-api-write-readback.json`, and `bonus-4-api-write-readback.json`: submitted corrections and API readback verification.
