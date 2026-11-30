# Discourse Core release: batch 117 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Alla 32 aktuella källsträngar radgranskades mot sammanhanget.
- 32 strängar saknade översättning. Förslagen skickades och alla 32 lästes tillbaka via Crowdin API.
- Inga befintliga översättningar rättades; inga godkännanden ändrades (0 före och efter).
- Translation Memory: 0 exakta träffar.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända.
- Hunspell `sv_SE` flaggade tekniska termerna `OAuth`, `JSON-objekt`, `null`, `uppdateringstoken`, `bildindata` samt filändelserna `txt`, `csv`, `docx`, `xlsx`. De är manuellt granskade; `null` och filändelserna behölls som bokstavliga värden enligt källkontexten.
- Platshållare, siffror, JSON-exempel, parenteser och pilen `→` kontrollerades. `%{field}`, JSON-nycklar/värden och `{}` bevarades exakt. Inga format-, markup-, accelerator- eller länkavvikelser; inga tredubbla bokstäver.
- Crowdin QA flaggade enbart stavning enligt listan; inga format- eller platshållarproblem rapporterades.

## Crowdin QA

- `233631`: Spellcheck found 1 possible error: "OAuth-parametrar"
- `233633`: Spellcheck found 2 possible errors: "JSON-objekt", "null"
- `233637`: Spellcheck found 1 possible error: "OAuth-parametrar"
- `233639`: Spellcheck found 3 possible errors: "JSON-objekt", "tokenförfrågningar", "null"
- `233643`: Spellcheck found 1 possible error: "uppdateringstoken"
- `233645`: Spellcheck found 2 possible errors: "uppdateringstoken", "OAuth-anslutningen"
- `233647`: Spellcheck found 1 possible error: "JSON-objekt"
- `236734`: Spellcheck found 1 possible error: "bildindata"
- `236738`: Spellcheck found 4 possible errors: "txt", "csv", "docx", "xlsx"

## Status efter uppladdning

Core `release`: 14 656/21 503 fraser (62 %) och 90 438/145 569 ord är översatta; 6 847 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 814 godkända och 856 misslyckade kontroller, inklusive batchens dokumenterade stavningsflaggor.

## Underlag

`batch-117-current-source-and-translations.json`, `batch-117-proposed.json`, `batch-117-reviewed.po`, `batch-117-ids.json`, `batch-117-upload-receipts.json`, `batch-117-post-upload-verification.json`, `batch-117-pre-upload-approvals.json`, `batch-117-post-upload-approvals.json`, `batch-117-progress-after-upload.json`, `batch-117-post-upload-qa.json`, `batch-117-tm-check.json`, `batch-117-sv-only.txt`, `batch-117-custom-checks.json` och `upload-batch-117.py`.
