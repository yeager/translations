# Discourse Core release: batch 115 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Samtliga 32 aktuella strängar radgranskades mot källtext och sammanhang.
- 32 saknade strängar fick svenska förslag och verifierades genom API-återläsning. En etikett förbättrades efter återläsning: `Tokenslutpunkt` ersattes med `Slutpunkt för token`; båda förslagsspåren bevaras i kvittot.
- Inga godkännanden tillkom eller ändrades (0 före och efter).
- TMX: 0 exakta käll-/målspråksträffar.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända.
- Hunspell `sv_SE` flaggade produktnamnet `Discourse`, tekniska termerna `MCP`, `OAuth`, `åtkomsttoken` samt korrekta svenska sammansättningar som `klientmetadata`. Undantagen är manuellt kontrollerade och dokumenterade.
- Platshållar-, siffer-, markup-, accelerator- och länkgranskning: inga avvikelser; tooltipens `30` bevarades. Inga strängar innehåller tre identiska bokstäver i följd.
- Crowdin QA-flaggorna är stavningsflaggor; inga fel i format, markup eller platshållare. Efter rättelsen av `Tokenslutpunkt` minskade batchens QA-flaggor med en.

## Crowdin QA

- `229653`: Spellcheck found 1 possible error: "klientmetadata"
- `229657`: Spellcheck found 1 possible error: "OAuth-klient-ID"
- `229659`: Spellcheck found 1 possible error: "OAuth-klienthemlighet"
- `229661`: Spellcheck found 1 possible error: "OAuth-omfattningar"
- `229663`: Spellcheck found 1 possible error: "OAuth-anslutning"
- `229665`: Spellcheck found 1 possible error: "OAuth-status"
- `229683`: Spellcheck found 1 possible error: "klientmetadata"
- `229687`: Spellcheck found 1 possible error: "Åtkomsttokenet"
- `229693`: Spellcheck found 1 possible error: "återkallning"
- `229697`: Spellcheck found 1 possible error: "OAuth-felet"
- `229705`: Spellcheck found 2 possible errors: "Discourse", "MCP-servern"
- `229717`: Spellcheck found 1 possible error: "MCP-servern"
- `229719`: Spellcheck found 1 possible error: "MCP-servern"

## Status efter uppladdning

Core `release`: 14 592/21 503 fraser (61 %) och 90 154/145 569 ord är översatta; 6 911 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 765 godkända och 841 misslyckade kontroller, varav batchens dokumenterade stavningsflaggor.

## Underlag

`batch-115-current-source-and-translations.json`, `batch-115-proposed.json`, `batch-115-reviewed.po`, `batch-115-ids.json`, `batch-115-upload-receipts.json`, `batch-115-post-upload-verification.json`, `batch-115-pre-upload-approvals.json`, `batch-115-post-upload-approvals.json`, `batch-115-progress-after-upload.json`, `batch-115-post-upload-qa.json`, `batch-115-tm-check.json`, `batch-115-sv-only.txt`, `batch-115-custom-checks.json` och `upload-batch-115.py`.
