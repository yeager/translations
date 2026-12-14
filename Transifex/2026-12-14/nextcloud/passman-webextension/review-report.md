# Nextcloud Passman WebExtension – radgranskning

## Dubblettavstämning och release

- Releasevillkoret är uppfyllt: v3.2.0 publicerades 2026-08-07 enligt [projektets GitHub-releaser](https://github.com/nextcloud/passman-webextension/releases).
- Aktuell Transifex-resurs `o:nextcloud:p:nextcloud:r:passman-webextension` har 491 rader.
- De två raderna i den tidigare kvittensen från 2026-12-07 matchar exakt stabila ID:n, källor och mål i live-API:t; de har inte granskats igen. De saknades i kanonisk Nextcloud-TMX och har nu lagts in.

## Batch 1

- 40 nya rader radgranskade (appearance order 1–40); 3 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna ger menyposten ”Lösenordsgenerator”, gör avancerade alternativ mer idiomatiska och klargör kravet att använda alla teckentyper.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om att `Password (repeat)` omformulerats till ”Upprepa lösenordet” är avsiktlig. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 40 mål; TMX matchar batchens alla former. De två historiskt granskade posterna har också lagts i kanonisk TMX.
- Totalt: 42/491 rader/former täckta (2 historiska + 40 nya). 449 återstår.
