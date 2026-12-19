# SuperTux Swedish review — Bonus 1

Reviewed all 41 rows in `o:arctic-games:p:supertux:r:bonus-1` line by line. Nine translations were improved and submitted through the Transifex API; all nine were read back successfully. The remaining 32 targets were reviewed and kept.

The account has translator permission for SuperTux, not reviewer permission, so the review did not set Transifex's reviewer-only `reviewed` flag. This is a language review record, not a claim that the UI marks these rows reviewed.

Quality checks: `msgfmt --check`, `l10n-lint --language sv --terminology`, `svlang skrivregler`, and `svlang svengelska` passed. Hunspell flagged only proper names and game names (`Bonusön`, `Torfi`, `Abednego`, `Matr1x`, `Serano`, `AllyTheOcelot`, `Hume`, `SuperTux`).

See `bonus-1-line-review.json` for each row and rationale, `bonus-1-reviewed.sv.po` for the reviewed catalog, and `api-write-readback.json` for the submitted corrections and API verification.
