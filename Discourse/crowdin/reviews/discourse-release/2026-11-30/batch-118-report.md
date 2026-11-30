# Discourse Core release: batch 118 (2026-11-30)

## Resultat

- Komponent/fil: Core `release`, file ID `2371`. Alla 32 källsträngar radgranskades mot aktuellt sammanhang.
- 32 saknade strängar fick svenska förslag. Crowdin API läste tillbaka samtliga 32.
- Inga befintliga översättningar rättades; inga godkännanden ändrades (0 före och efter).
- TMX hade en unik exakt käll-/målparsträff (`Editing post` → `Redigerar inlägg`); den förekom två gånger i TMX. Träffen kontrollerades mot kontexten.

## Validering

- `msgfmt --check --check-format`, `l10n-lint --language sv --glossary ...`, `svlang svengelska` och `svlang skrivregler`: godkända.
- Hunspell `sv_SE` flaggade `LLM-modell`, `Resoneringsparser` och `vLLM`, samt den oförändrade arbetsflödesuttryckens del `json.post.upload` och platshållaren `%{value}`. Produktnamn, tekniska sammansättningar och uttryck är manuellt granskade och dokumenterade.
- Platshållare, siffror, koduttrycket `={{ $json.post.upload_ids }}`, tekniska identifierare och tooltipens exakt citerade toggeltext kontrollerades. Inga skillnader i platshållare eller siffror; inga tredubbla bokstäver.
- Inga markup-, accelerator- eller länkfel. Crowdin QA listade enbart två stavningsflaggor nedan.

## Crowdin QA

- `241050`: Spellcheck found 1 possible error: "LLM-modell"
- `241096`: Spellcheck found 2 possible errors: "Resoneringsparser", "vLLM"

## Status efter uppladdning

Core `release`: 14 688/21 503 fraser (62 %) och 90 649/145 569 ord är översatta; 6 815 fraser återstår. 6 339 fraser är godkända; batchen ändrade inte godkännanden. QA totalt: 13 844 godkända och 858 misslyckade kontroller, inklusive de dokumenterade stavningsflaggorna.

## Underlag

`batch-118-current-source-and-translations.json`, `batch-118-proposed.json`, `batch-118-reviewed.po`, `batch-118-ids.json`, `batch-118-upload-receipts.json`, `batch-118-post-upload-verification.json`, `batch-118-pre-upload-approvals.json`, `batch-118-post-upload-approvals.json`, `batch-118-progress-after-upload.json`, `batch-118-post-upload-qa.json`, `batch-118-tm-check.json`, `batch-118-sv-only.txt`, `batch-118-custom-checks.json` och `upload-batch-118.py`.
