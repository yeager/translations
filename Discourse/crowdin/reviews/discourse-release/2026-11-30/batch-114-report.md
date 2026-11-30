# Discourse Core release: batch 114 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`; batchen omfattade 27 unika strängar.
- Fem befintliga svenska förslag granskades och behölls.
- 22 saknade strängar fick svenska förslag; pluralsträngen `Feature(s):` skickades som två Crowdin-former (`one` och `other`), alltså 28 översättningsformer totalt i denna batch.
- Inga befintliga förslag ändrades. Inga godkännanden tillkom eller ändrades (0 före och 0 efter).
- Crowdin API läste tillbaka samtliga 28 former med exakt föreslagen text.
- TMX-sökning: 0 exakta käll-/målspråksträffar. TM användes som kontroll, inte som facit.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --glossary ...`: godkänd efter att hjälptextens avslutande parentes bevarats.
- `svlang svengelska` och `svlang skrivregler`: godkända.
- Hunspell `sv_SE` rapporterade tekniska namn och sammansättningar: AI-chattbot-varianterna, LLM, MCP-server-varianterna, `mcp` (sökmetadata), `modellkontextprotokoll` och OAuth-sammansättningar. De är avsiktliga produkt-/protokolltermer eller korrekt bildade svenska sammansättningar; QA-flaggorna är dokumenterade, inte maskinellt godkända.
- Platshållare, tal, markup, länkar och acceleratorer: inga förekomster som kräver särskild kontroll i denna batch. Keywordfältet behåller pipe-avgränsning och tekniska söktermer.
- Crowdin QA flaggade endast stavning för strängarna nedan; inga markup-, format- eller placeholder-flaggor.

## Crowdin stavningsflaggor

- `229591`: Spellcheck found 1 possible error: "AI-chattbot"
- `229593`: Spellcheck found 1 possible error: "AI-chattbotens"
- `229595`: Spellcheck found 1 possible error: "AI-chattboten"
- `229611`: Spellcheck found 3 possible errors: "mcp", "mcp", "modellkontextprotokoll"
- `229617`: Spellcheck found 1 possible error: "MCP-servrar"
- `229623`: Spellcheck found 1 possible error: "MCP-server"
- `229625`: Spellcheck found 2 possible errors: "MCP-serverns", "OAuth-klienthemlighet"
- `229627`: Spellcheck found 1 possible error: "MCP-servrar"
- `229629`: Spellcheck found 1 possible error: "MCP-server"
- `229651`: Spellcheck found 1 possible error: "OAuth-klientregistrering"

## Status efter uppladdning

Core `release`: 14 560/21 503 fraser översatta (61 %), 90 052/145 569 ord. 6 943 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. Crowdin QA: 13 746 godkända och 828 underkända kontroller (inklusive kända stavningsflaggor).

## Underlag

`batch-114-current-source-and-translations.json`, `batch-114-proposed.json`, `batch-114-reviewed.po`, `batch-114-ids.json`, `batch-114-upload-receipts.json`, `batch-114-post-upload-verification.json`, `batch-114-post-upload-approvals.json`, `batch-114-progress-after-upload.json`, `batch-114-post-upload-qa.json`, `batch-114-tm-check.json`, `batch-114-sv-only.txt`, `batch-114-custom-checks.json` och `upload-batch-114.py`.
