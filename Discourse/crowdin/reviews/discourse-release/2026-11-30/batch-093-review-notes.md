# Discourse release – batch 093: LLM-rapport och triage (2026-11-30)

32 strängar i LLM-rapportens och triage-automationernas inställningar granskades. Alla 32 saknade svensk text och fick förslag. De kompletterar AI-rapportens första batch.

## Inskick och kontroll

- 32 översättningsförslag skickades via Crowdin-API och samtliga återlästes. Efter granskningen ersattes de två förslagen för `Top P` via API:t: den engelska termen togs bort och de svenska förslagen lades in på nytt.
- Fil 2371 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen accepterade `Kärnsampling`; filkontrollen har sju stavningsflaggor för tekniska termer som `LLM-modell`, `LLM-triage`, `LLM-svaret` och `OAuth`.
- Efter batchen: 13 943/21 503 fraser och 86 749/145 569 ord översatta; 6 339 fraser godkända. QA: 733 misslyckade (13 224 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Lint och svlang passerade. Hunspell-markeringarna avser tekniska AI-termer. Platshållare, formatering, identifierare, förbudet mot `plugin` och trippelbokstäver kontrollerades.

## Translation Memory

Sökning i `swedish-tm/sv-discourse.tmx` gav inga exakta träffar.

## Granskade texter

- `201531` `Filter topics only to these tags` → `Begränsa ämnena till dessa taggar`
- `201533` `Exclude Tags` → `Uteslut taggar`
- `201535` `Exclude topics with these tags` → `Uteslut ämnen med dessa taggar`
- `201537` `Exclude Categories` → `Uteslut kategorier`
- `201539` `Exclude topics with these categories` → `Uteslut ämnen i dessa kategorier`
- `201541` `Allow secure categories` → `Tillåt skyddade kategorier`
- `201543` `Allow the report to be generated for topics in secure categories` → `Tillåt att rapporten skapas för ämnen i skyddade kategorier`
- `201545` `Suppress Notifications` → `Tysta aviseringar`
- `201547` `Suppress notifications the report may generate by transforming to content. This will remap mentions and internal links.` → `Förhindra aviseringar som rapporten annars kan utlösa genom att göra omnämnanden och interna länkar till vanlig text.`
- `201549` `Debug Mode` → `Felsökningsläge`
- `201551` `Enable debug mode to see the raw input and output of the LLM` → `Aktivera felsökningsläget för att se LLM:ens råa indata och utdata`
- `201553` `Priority Group` → `Prioriteringsgrupp`
- `201555` `Prioritize content from this group in the report` → `Prioritera innehåll från den här gruppen i rapporten`
- `201557` `Temperature` → `Temperatur`
- `201559` `Temperature to use for the LLM. Increase to increase randomness (leave empty to use model default)` → `Temperaturen som ska användas för LLM. Höj den för att öka variationen (lämna tomt för modellens standardvärde)`
- `201561` `Top P` → `Kärnsampling`
- `201563` `Top P to use for the LLM, increase to increase randomness (leave empty to use model default)` → `Värde för kärnsampling i LLM; höj det för att öka variationen (lämna tomt för modellens standardvärde)`
- `201593` `Max Post Tokens` → `Maximalt antal token per inlägg`
- `201595` `The maximum number of tokens to scan using LLM triage` → `Det högsta antalet token som ska analyseras i LLM-triage`
- `201597` `Stop Sequences` → `Stoppsekvenser`
- `201599` `Instruct the model to halt token generation when arriving at one of these values` → `Instruera modellen att stoppa genereringen av token när den når ett av dessa värden`
- `201601` `Search for text` → `Sök efter text`
- `201603` `If the following text appears in the LLM reply, apply these actions` → `Om följande text förekommer i LLM-svaret utförs de här åtgärderna`
- `201607` `Category to apply to the topic` → `Kategori som ska tillämpas på ämnet`
- `201611` `Tags to apply to the topic` → `Taggar som ska tillämpas på ämnet`
- `201615` `Raw text of the canned reply to post on the topic` → `Råtext för standardsvaret som ska publiceras i ämnet`
- `201617` `Reply User` → `Användare som svarar`
- `201619` `Username of the user to post the canned reply` → `Användarnamnet för kontot som ska publicera standardsvaret`
- `201621` `Hide topic` → `Dölj ämne`
- `201623` `Make topic not visible to the public if triggered` → `Dölj ämnet för allmänheten när åtgärden utlöses`
- `201625` `Flag type` → `Typ av flagga`
- `201627` `Type of flag to apply to the post (spam or simply raise for review)` → `Typ av flagga som ska läggas på inlägget (skräppost eller för manuell granskning)`

Färsk käll- och översättningssnapshot, granskad PO, TM-kontroll, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-093-*`.
