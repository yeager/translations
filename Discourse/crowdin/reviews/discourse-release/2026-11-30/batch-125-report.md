# Discourse Core release: rättelse av Top P (2026-11-30)

## Resultat

Två aktuella strängar i Core `release` radgranskades via Crowdin API efter användarens påpekande att “Top P” inte är svenska. De hade tidigare granskats felaktigt och lämnats på engelska. Den redan inskickade rättelsen `Kärnsampling` samt den fullständiga hjälpraden med samma term återfanns i live-API:t (översättnings-ID 3603532 och 3603534). Ingen dubblett skickades upp och inga godkännanden ändrades.

- `229551` `Top P` → `Kärnsampling`
- `229553` `Top P to use for the LLM, increase to increase randomness (leave empty to use model default, generally a value from 0.0 to 1.0)` → `Kärnsampling för LLM:en. Höj värdet för att öka slumpmässigheten (lämna tomt för modellens standardvärde, vanligtvis ett värde mellan 0.0 och 1.0)`

Termen följer användarens önskemål och redan tillämpad svensk Discourse-terminologi för nucleus sampling. API-svaret märkte dessa poster som inskickade av användaren; de fanns alltså inte vid den tidigare felaktiga kontrollen, men är nu live och exakt verifierade.

## Validering

- `msgfmt --check --check-format`: passerad. PO-huvudets metadata finns; `msgfmt` kan fortfarande meddela att några frivilliga headerfält saknas.
- `l10n-lint --language sv --glossary discourse-glossary.tsv`: inga problem.
- `svlang svengelska` och `svlang skrivregler`: inga problem.
- Hunspell flaggar endast `LLM:en`, en teknisk initialförkortning med svensk böjningsändelse; dokumenterat som rimligt undantag.
- Inga tredubbla bokstäver, `plugin` eller oöversatt `Top P`; sifferintervall och formatering bevarade.

## Underlag

`batch-125-proposed.json`, `batch-125-reviewed.po`, `batch-125-sv-only.txt`, `batch-125-live-verification.json` och `batch-125-hunspell-exceptions.txt` sparar granskningsunderlaget.
