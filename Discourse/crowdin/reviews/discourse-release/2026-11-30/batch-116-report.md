# Discourse Core release: batch 116 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. 32 aktuella källsträngar radgranskades; fyra källsträngar har två pluralformer vardera, totalt 36 förslag.
- Alla 32 saknade strängar fick svenska förslag. Samtliga 36 former lästes tillbaka från Crowdin API med exakt föreslagen text.
- Inga befintliga översättningar rättades. Inga godkännanden ändrades (0 före och efter).
- Translation Memory: 0 exakta träffar.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända. `l10n-lint` noterade en avsiktligt oförändrad AWS-produkt/API-etikett.
- Hunspell `sv_SE` flaggade tekniska produktnamn/API-termer (`AWS Bedrock`, `Gemini`, `application inference profile ARN`), det bevarade enumvärdet `priority`, svensk sammansättning `tokenbudget`, förkortningen/pluralformen `LLM:er`, chattbottermen samt tekniska platshållare (`%{count}`, `%{name}`). Samtliga är manuellt granskade och förklarade i undantagsfilen.
- Platshållare (`%{count}`, `%{name}`, `%{agent}`, `%{version}`), siffror (bland annat Gemini- och Claude-versioner), enumvärden (`flex`, `priority`), markup och länkar kontrollerades. Inga avvikelser; inga svenska strängar innehåller tre likadana bokstäver i följd.
- Crowdin QA flaggade endast stavning enligt listan nedan; inga format-, markup- eller platshållarfel rapporterades.

## Crowdin QA

- `229753`: Spellcheck found 1 possible error: "Bedrock"
- `229755`: Spellcheck found 4 possible errors: "Bedrock", "application", "inference", "profile"
- `229757`: Spellcheck found 1 possible error: "priority"
- `229761`: Spellcheck found 2 possible errors: "Gemini", "tokenbudget"
- `229763`: Spellcheck found 1 possible error: "Gemini"
- `229779`: Spellcheck found 1 possible error: "AI-chattbot"

## Status efter uppladdning

Core `release`: 14 624/21 503 fraser (62 %) och 90 284/145 569 ord är översatta; 6 879 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 791 godkända och 847 misslyckade kontroller, där batchens dokumenterade stavningsflaggor ingår.

## Underlag

`batch-116-current-source-and-translations.json`, `batch-116-proposed.json`, `batch-116-reviewed.po`, `batch-116-ids.json`, `batch-116-upload-receipts.json`, `batch-116-post-upload-verification.json`, `batch-116-pre-upload-approvals.json`, `batch-116-post-upload-approvals.json`, `batch-116-progress-after-upload.json`, `batch-116-post-upload-qa.json`, `batch-116-tm-check.json`, `batch-116-sv-only.txt`, `batch-116-custom-checks.json` och `upload-batch-116.py`.
