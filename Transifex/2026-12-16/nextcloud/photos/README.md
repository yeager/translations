# Nextcloud Photos Swedish row review — 2026-12-16

## Scope and reconciliation

The live Transifex resource is `o:nextcloud:p:nextcloud:r:photos`; the account has Swedish translator membership in the Nextcloud Server team. The resource is part of the current Nextcloud Server project; the 24-month release filter is met by the official Nextcloud Server v35.0.4 release on 2026-12-10 ([release](https://github.com/nextcloud/server/releases/tag/v35.0.4), [maintenance schedule](https://github.com/nextcloud/server/wiki/Maintenance-and-Release-Schedule)).

The resource had 271 live Swedish rows and 280 singular/plural forms. The 2026-12-12 backup documented only 21 completed blank rows, not a row-by-row review of all translated content. Exactly 21 live rows match that earlier evidence on stable resource-string ID, source text, every form, and target. Those 21 were reused without duplicate review. The remaining 250 rows were manually reviewed across all forms.

- 23 translation units were corrected; every current target form was verified through a fresh Transifex API readback.
- 0 empty target forms remain.
- 9 plural units / 18 forms were checked separately, including singular “one” and plural “other” strings.
- API reviewed/proofread flags were left unchanged; account role is translator.
- The `Share` button had the incorrect Swedish `Resurs`; it now reads `Dela`, consistent with the source action that opens Nextcloud Files sharing.
- `Focal length` was corrected to `Brännvidd`, using the project TM and Swedish FOSS term bank.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: 0 errors; 3 warnings and 6 informational notes are documented in `l10n-lint.json`. The warnings are expected UI punctuation and identical Swedish forms for “{years} year(s) ago”; placeholder boundary notes are expected after natural Swedish word order.
- `svlang skrivregler`: no writing-rule errors.
- `svlang svengelska`: two false positives, `Taggade` and `Taggat`, in the valid Photos UI term for tagged media; “tagga” is accepted by the tool itself in technical context.
- Hunspell flags in `hunspell-unknown.txt` were inspected. Remaining entries are source placeholders, product/API names, or valid technical compounds such as `otilldelat` and `flerdagarsevenemang`.
- Placeholder and plural-form signatures were checked against the English source; no mismatches.

## Artifacts

`live-final.json` and `source-strings-final.json` are fresh API snapshots. `reviewed-rows.json` records one decision per live row, `readback-final.json` verifies all edits, and `photos-reviewed.tmx` contains the current reviewed source/target pairs.
