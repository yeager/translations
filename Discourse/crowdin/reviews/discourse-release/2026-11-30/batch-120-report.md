# Discourse Core release: batch 120 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Alla 32 källsträngar radgranskades; de pluraliserade korttexterna skickades som 48 former totalt.
- Alla former lästes tillbaka med exakt föreslagen text från Crowdin API. Inga befintliga översättningar rättades.
- Inga godkännanden ändrades (0 före och efter). Translation Memory: 0 exakta träffar.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända. `l10n-lint` noterade avsiktligt oförändrade produktnamn `Google Vertex AI` och `GCP Project ID` enligt källkommentaren.
- Pluralformer, platshållare, siffror, HTML-ankare, `href` och datum-/URL-attribut kontrollerades. `<a href='%{settingsUrl}'>…</a>` bevarades exakt.
- Hunspell/Crowdin QA-flaggade `Översättningsbara` (korrekt svensk sammansättning som följer batchens konsekventa termval), produktnamnen `Vertex`, `Project`, `Responses API` och tokenordet `tokenanvändningen`. Flaggorna granskades manuellt och dokumenterades.
- Inga format-, HTML-, accelerator- eller platshållaravvikelser. Inga tredubbla bokstäver.

## Crowdin QA

- `245182` (pluralId `1`): Spellcheck found 1 possible error: "översättningsbara"
- `245182` (pluralId `5`): Spellcheck found 1 possible error: "översättningsbara"
- `245192` (pluralId `1`): Spellcheck found 1 possible error: "översättningsbara"
- `245192` (pluralId `5`): Spellcheck found 1 possible error: "översättningsbara"
- `245202` (pluralId `1`): Spellcheck found 1 possible error: "översättningsbara"
- `245202` (pluralId `5`): Spellcheck found 1 possible error: "översättningsbara"
- `245254` (pluralId `-1`): Spellcheck found 1 possible error: "Vertex"
- `245258` (pluralId `-1`): Spellcheck found 1 possible error: "Project"
- `245262` (pluralId `-1`): Spellcheck found 2 possible errors: "Responses", "tokenanvändningen"

## Status efter uppladdning

Core `release`: 14 752/21 503 fraser (62 %) och 91 024/145 569 ord är översatta; 6 751 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 896 godkända och 870 misslyckade kontroller, inklusive batchens dokumenterade stavningsflaggor.

## Underlag

`batch-120-current-source-and-translations.json`, `batch-120-proposed.json`, `batch-120-reviewed.po`, `batch-120-ids.json`, `batch-120-upload-receipts.json`, `batch-120-post-upload-verification.json`, `batch-120-pre-upload-approvals.json`, `batch-120-post-upload-approvals.json`, `batch-120-progress-after-upload.json`, `batch-120-post-upload-qa.json`, `batch-120-tm-check.json`, `batch-120-sv-only.txt`, `batch-120-custom-checks.json` och `upload-batch-120.py`.
