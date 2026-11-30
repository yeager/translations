# Discourse Core release — batch 098: verktygsparametrar och LLM-inställningar (2026-11-30)

## Omfattning och Crowdin-status

32 oöversatta strängar i Core `release`, fil 2371, granskades rad för rad. De täcker AI-verktygens parametrar och bekräftelser samt formulär för LLM-modeller, tokenisering, API-uppgifter, kostnader och kvoter. Källtext, sammanhang och svensk översättningsstatus hämtades på nytt via Crowdin API före uppladdningen; alla 32 saknade då översättning.

- Före: 14 071/21 503 fraser, 87 446/145 569 ord; 6 339 godkända; QA 754 misslyckade.
- Efter: 14 103/21 503 fraser, 87 538/145 569 ord; 6 339 godkända; QA 757 misslyckade och 13 360 passerade.
- 32 förslag skickades in och samtliga återlästes via API. Fil 2371 hade 0 godkännanden både före och efter; inga godkännanden ändrades.

## Terminologi och TM

Den exakta TM-träffen `Run test` → `Kör test` granskades mot knappens sammanhang och användes. `swedish-foss-terminology` kontrollerades; dess översättning för enum-begreppet `uppräkningstyp` stödjer den korta etiketten `Uppräkning`. Programmerartermen `Tokenizer` översattes till `Tokeniserare`; tekniska identifierare och `LLM`-förkortningen behölls. Användarsynliga termer återges som `verktyg`, `parameter`, `kontextfönster`, `API-nyckel` och `kvot`. Inga maskinella förslag godtogs.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna skyddade-token-/formatkontroller kördes. Alla formatkontroller, lint och svlang passerade. Ingen markup, accelerator, URL, formatargument eller pluralform förekom. Ingen svensk måltext innehåller `plugin` eller tre identiska bokstäver i följd.

Crowdin QA flaggade tre stavningsformer: `API-nyckel` (202223), `AI-botkonto` (202229) och `LLM-modellen` (202241). Hunspell flaggade `AI-botkonto`, `LLM-modellen` och `LLM:er`; det är avsiktliga svenska sammansättningar/böjningar av tekniska förkortningar. Undantagen dokumenteras här.

## Strängar

- `202163` `Script` → `Skript`
- `202165` `Parameters` → `Parametrar`
- `202169` `Parameter type` → `Parametertyp`
- `202171` `Add parameter` → `Lägg till parameter`
- `202177` `Enum` → `Uppräkning`
- `202179` `Parameter name` → `Parameternamn`
- `202181` `Parameter description` → `Parameterbeskrivning`
- `202183` `Enum value` → `Värde i uppräkningen`
- `202185` `Add enum value` → `Lägg till uppräkningsvärde`
- `202193` `Tool saved` → `Verktyget har sparats`
- `202195` `Are you sure you want to delete this tool?` → `Vill du verkligen ta bort det här verktyget?`
- `202197` `Test AI tool` → `Testa AI-verktyg`
- `202199` `Run test` → `Kör test`
- `202201` `Test result` → `Testresultat`
- `202203` `LLMs` → `LLM:er`
- `202205` `No LLMs yet` → `Inga LLM:er ännu`
- `202207` `New model` → `Ny modell`
- `202211` `Model id` → `Modell-ID`
- `202215` `Tokenizer` → `Tokeniserare`
- `202217` `Context window` → `Kontextfönster`
- `202219` `Max output tokens` → `Max antal utdata-token`
- `202221` `URL of the service hosting the model` → `URL till tjänsten där modellen körs`
- `202223` `API Key of the service hosting the model` → `API-nyckel till tjänsten där modellen körs`
- `202229` `AI bot User` → `AI-botkonto`
- `202231` `Input cost` → `Kostnad för indata`
- `202233` `Cached input cost` → `Kostnad för cachelagrad indata`
- `202235` `Output cost` → `Kostnad för utdata`
- `202241` `LLM model saved` → `LLM-modellen har sparats`
- `202245` `Are you sure you want to delete this model?` → `Vill du verkligen ta bort den här modellen?`
- `202251` `Usage quotas` → `Användningskvoter`
- `202253` `Create new quota` → `Skapa ny kvot`
- `202257` `Max tokens` → `Max antal token`

Färsk käll- och översättningssnapshot, ID-lista, granskad PO, TM-resultat, Crowdin QA, uppladdningskvitton/återläsning, godkännandestatus, progress och valideringsresultat finns i samma katalog.
