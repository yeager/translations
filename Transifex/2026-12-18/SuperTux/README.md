# SuperTux Swedish review

## Scope and progress

The project contains 2,418 strings in 25 resources. This session reviewed 433 rows across eleven resources (`bonus-1` 41, `bonus-2` 33, `bonus-3` 50, `bonus-4` 40, `community-island-2016` 17, `credits` 108, `halloween-2014` 8, `levels-of-wolfs` 10, `incubator` 40, `fiona` 42, and `lolkats-levels` 44). Forty-three translations were improved and submitted through the Transifex API; all forty-three were read back successfully. The remaining 390 targets were reviewed and kept.

The account has translator permission for SuperTux, not reviewer permission, so the review did not set Transifex's reviewer-only `reviewed` flag. The records here document line review; they do not claim that the UI marks these rows reviewed.

## Checks

`msgfmt --check`, `l10n-lint --language sv --terminology`, `svlang skrivregler`, and `svlang svengelska` passed on all reviewed bonus, credits, Halloween, and levels-of-wolfs, incubator, fiona, and lolkats-levels catalogs. The community island catalog has one documented punctuation warning: its source title is an incomplete question, and the complete Swedish question needs a question mark. Hunspell flags only names, technical identifiers, project terminology, and untranslated proper song titles; each was checked in context. Hunspell flags only names, game identifiers, a smiley, and game title fragments. All were checked in context.

## Files

- `bonus-1-line-review.json`, `bonus-2-line-review.json`, `bonus-3-line-review.json`, `bonus-4-line-review.json`, `community-island-2016-line-review.json`, `credits-line-review.json`, `halloween-2014-line-review.json`, `levels-of-wolfs-line-review.json`, `incubator-line-review.json`, `fiona-line-review.json`, and `lolkats-levels-line-review.json`: decisions, rationale, and proposed target for each row.
- `bonus-1-reviewed.sv.po`, `bonus-2-reviewed.sv.po`, `bonus-3-reviewed.sv.po`, `bonus-4-reviewed.sv.po`, `community-island-2016-reviewed.sv.po`, `credits-reviewed.sv.po`, `halloween-2014-reviewed.sv.po`, `levels-of-wolfs-reviewed.sv.po`, `incubator-reviewed.sv.po`, `fiona-reviewed.sv.po`, and `lolkats-levels-reviewed.sv.po`: reviewed catalogs.
- `api-write-readback.json`, `bonus-2-api-write-readback.json`, `bonus-3-api-write-readback.json`, `bonus-4-api-write-readback.json`, `community-island-2016-api-write-readback.json`, `credits-api-write-readback.json`, `halloween-2014-api-write-readback.json`, `levels-of-wolfs-api-write-readback.json`, `incubator-api-write-readback.json`, `fiona-api-write-readback.json`, and `lolkats-levels-api-write-readback.json`: submitted corrections and API readback verification.
