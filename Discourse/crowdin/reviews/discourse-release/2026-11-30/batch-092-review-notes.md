# Discourse release – batch 092: AI och LLM-rapport (2026-11-30)

32 aktuella saknade strängar hämtades för fil 2371. 31 översättningsförslag skickades; den återstående strängen är produktnamnet `Discourse AI`, som enligt Crowdins kontext normalt lämnas oöversatt.

## Inskick och kontroll

- 31 förslag skickades via Crowdin-API och samtliga återlästes.
- Fil 2371 hade 0 godkännanden före och efter. Inga godkännanden ändrades.
- Crowdin QA-förkontrollen flaggade fyra former av tekniska termer: `LLM-modell` tre gånger och `LLM-token` en gång. Dessa är korrekta facktermer och flaggorna behölls som dokumenterade undantag.
- Efter batchen: 13 911/21 503 fraser och 86 530/145 569 ord översatta; 6 339 fraser godkända. QA: 731 misslyckade (13 194 passerade).

## Språk- och formatkontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler` och Hunspell-sv kördes. Lint och svlang passerade. Hunspell markerade `LLM`, `LLM-modell` och `LLM-token`, som behålls enligt AI-kontexten. Platshållare, format och trippelbokstäver kontrollerades.

## Translation Memory

`swedish-tm/sv-discourse.tmx` gav exakta träffar för `Days` → `dagar` och `Model` → `Modell`; båda användes i rätt gränssnittskontext.

## Granskade texter

- `201449` `Emotion` → `Känsla`
- `201453` `Group by` → `Gruppera efter`
- `201459` `Create LLM model` → `Skapa LLM-modell`
- `201461` `Update LLM model` → `Uppdatera LLM-modell`
- `201463` `Delete LLM model` → `Ta bort LLM-modell`
- `201471` `Create AI tool` → `Skapa AI-verktyg`
- `201473` `Update AI tool` → `Uppdatera AI-verktyg`
- `201475` `Delete AI tool` → `Ta bort AI-verktyg`
- `201477` `Create AI embedding` → `Skapa AI-inbäddningsmodell`
- `201479` `Update AI embedding` → `Uppdatera AI-inbäddningsmodell`
- `201481` `Delete AI embedding` → `Ta bort AI-inbäddningsmodell`
- `201483` `Update AI spam settings` → `Uppdatera AI-inställningar för skräppost`
- `201485` `Sender` → `Avsändare`
- `201487` `The user that will send the report` → `Användarkontot som rapporten skickas från`
- `201489` `Receivers` → `Mottagare`
- `201491` `The users that will receive the report (emails will be sent direct emails, usernames will be sent a PM)` → `Användarna som tar emot rapporten (e-postadresser får ett e-postmeddelande och användarnamn ett privat meddelande)`
- `201495` `The topic ID to post the report to` → `Ämnes-ID där rapporten ska publiceras`
- `201499` `The title of the report` → `Rapportens rubrik`
- `201501` `Days` → `Dagar`
- `201503` `The timespan of the report` → `Rapportens tidsperiod`
- `201505` `Offset` → `Tidsförskjutning`
- `201507` `When testing you may want to run the report historically, use offset to start the report in an earlier date` → `När du testar kan det vara användbart att köra rapporten för en tidigare period. Använd tidsförskjutningen för att ange hur långt tillbaka rapporten ska börja`
- `201509` `Instructions` → `Instruktioner`
- `201511` `The instructions provided to the large language model` → `Instruktionerna som ges till den stora språkmodellen`
- `201513` `Sample Size` → `Urvalsstorlek`
- `201515` `The number of posts to sample for the report` → `Antalet inlägg som ska ingå i rapportens urval`
- `201517` `Tokens per post` → `Token per inlägg`
- `201519` `The number of LLM tokens to use per post` → `Antalet LLM-token som ska användas per inlägg`
- `201521` `Model` → `Modell`
- `201523` `LLM to use for report generation` → `LLM som ska användas för att skapa rapporten`
- `201527` `Filter topics only to these categories` → `Begränsa ämnena till dessa kategorier`

Källsnapshot, produktnamnsundantag, TM-träffar, granskad PO, QA-förkontroll, API-kvitton, återläsning och godkännandekontroller finns i `batch-092-*`.
