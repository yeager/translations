# Discourse Core release: batch 119 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. 32 färska källsträngar radgranskades mot aktuell kontext.
- 32 saknade strängar fick översättningsförslag. Alla lästes tillbaka via Crowdin API. Ett förslag rättades efter markup-QA: den extra parentesen i sträng 245142 togs bort och ersattes med en svensk formulering som passar tidsplatshållaren.
- Inga godkännanden ändrades (0 före och efter).
- TMX gav två unika exakta träffar: `Retry` → `Försök igen` och `Locale` → `Språkvariant`. En av träffarna fanns som dubblett i TMX. Båda granskades i aktuell UI-kontext.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända.
- Hunspell `sv_SE` flaggade `Discourse`, `vLLM`-namn/sammansättningar, `Tokenbudget`, `Resoneringsparser`, `resonemangstoken`, den bokstavliga flaggan `--reasoning-parser` samt ord som kommer från tekniska platshållare. Dessa är manuellt granskade och dokumenterade.
- Platshållare (`%{relative_time}` med flera), siffror, produktnamn och flagg-/parameteridentifierare (`--reasoning-parser`, `reasoning_effort`) kontrollerades. Inga platshållare eller tekniska värden ändrades. Inga tredubbla bokstäver.
- Markupkontrollen fångade en parentes som inte fanns i källan; den rättades före slutkontrollen. Crowdin QA har därefter inga parentes-/markupflaggor.

## Crowdin QA efter rättelsen

- `241100`: Spellcheck found 1 possible error: "Tokenbudget"
- `241102`: Spellcheck found 3 possible errors: "vLLM-serverns", "-reasoning-parser", "Discourse"
- `241104`: Spellcheck found 1 possible error: "vLLM-chattmallar"
- `241106`: Spellcheck found 1 possible error: "vLLM"
- `241108`: Spellcheck found 2 possible errors: "resonemangstoken", "vLLM-resoneringsparser"
- `245164`: Spellcheck found 1 possible error: "Översättningsbara"

## Status efter uppladdning

Core `release`: 14 720/21 503 fraser (62 %) och 90 811/145 569 ord är översatta; 6 783 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 870 godkända och 864 misslyckade kontroller, inklusive dokumenterade stavningsflaggor.

## Underlag

`batch-119-current-source-and-translations.json`, `batch-119-proposed.json`, `batch-119-reviewed.po`, `batch-119-ids.json`, `batch-119-upload-receipts.json`, `batch-119-post-upload-verification.json`, `batch-119-pre-upload-approvals.json`, `batch-119-post-upload-approvals.json`, `batch-119-progress-after-upload.json`, `batch-119-post-upload-qa.json`, `batch-119-tm-check.json`, `batch-119-sv-only.txt`, `batch-119-custom-checks.json` och `upload-batch-119.py`.
