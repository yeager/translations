# Discourse Core release — batch 107: AI-krediter och schemalagda översättningar (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Tre hade redan svenska förslag och lämnades orörda. 29 saknade översättning och fick nya förslag, inklusive båda pluralformerna i en sträng. Efter QA rättades en kreditvarning där den svenska måltexten hade en extra parentes kring `%{reset_time}`. Rättelsen lästes tillbaka och parenteskontrollen försvann.

- Före: 14 335/21 503 fraser, 88 809/145 569 ord; 6 339 godkända; QA 800 misslyckade.
- Efter: 14 364/21 503 fraser, 89 007/145 569 ord; 6 339 godkända; QA 802 misslyckade och 13 576 passerade.
- Alla 31 uppladdade textformer (29 nya förslag plus rättelse) återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 141 fraser (Core release 7 139, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav inga exakta träffar för saknade strängar. Swedish FOSS terminology kontrollerades bland annat för `message` och `translation`. `modellens instruktioner` används för användarsynligt promptbegrepp; den tekniska funktionssignaturen `llm.generate()` bevaras exakt. `personligt meddelande` representeras konsekvent av `privat meddelande`, och AI-credit-varningar använder `AI-krediter`.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna platshållarkontroller kördes. Alla passerade. En extra parentes som QA hittade efter första uppladdningen togs bort; Crowdins efterkontroll på den strängen är nu tom. Kvarvarande batchflaggor gäller `LLM-modell` och kodidentifieraren `llm.generate()`, vilka behålls som tekniska termer. Ingen måltext innehåller `plugin`, `Top P` eller tre identiska bokstäver i följd.

## Förslag

- `215601` `Prompt caching mode` → `Läge för cachelagring av modellens instruktioner`
- `215603` `Never - Do not use prompt caching` → `Aldrig - cachelagra inte modellens instruktioner`
- `215605` `Tool Results - Cache when tool results are present (recommended)` → `Verktygsresultat - cachelagra när det finns verktygsresultat (rekommenderas)`
- `215607` `Always - Always use prompt caching` → `Alltid - använd cachelagring av modellens instruktioner`
- `215617` `Enable AI search discoveries` → `Aktivera AI-sammanfattningar i sökresultat`
- `215639` `Schedule translations` → `Köa översättningar`
- `215641` `Scheduled translation for %{count} untranslated post.` / `Scheduled translation for %{count} untranslated posts.` → `Översättning schemalagd för %{count} inlägg.` / `Översättningar schemalagda för %{count} inlägg.`
- `215643` `Failed to schedule translations. Please try again.` → `Det gick inte att lägga översättningarna i kö. Försök igen.`
- `215775` `You have reached the AI credit limit for your plan. Responses will be unavailable until your limit resets at %{reset_time}.` → `Du har nått AI-kreditgränsen för ditt abonnemang. AI-svar är inte tillgängliga förrän krediterna återställs. Tid till återställning: %{reset_time}.` (QA-rättad efter uppladdning)
- `215777` `You have reached the AI credit limit for your plan. Responses will be unavailable until your limit resets.` → `Du har nått AI-kreditgränsen för ditt abonnemang. Du kan inte få AI-svar förrän krediterna återställs.`
- `215799` `Translations are paused due to credit limits. They will resume when credits reset.` → `Översättningar har pausats eftersom kreditgränsen har nåtts. De återupptas när krediterna återställs.`
- `215893` `Translations are paused due to credit limits. They will resume when credits reset at %{reset_time}.` → `Översättningar har pausats eftersom kreditgränsen har nåtts. De återupptas när krediterna återställs: %{reset_time}.`
- `215895` `This community has reached its AI credit limit for today. Please try again after %{reset_time} or contact your site administrator for more information.` → `Forumet har nått sin AI-kreditgräns för i dag. Försök igen efter %{reset_time} eller kontakta forumets administratör om du vill veta mer.`
- `215897` `This community has reached its AI credit limit for today. Responses will be unavailable until your limit resets. Please contact your site administrator for more information.` → `Forumet har nått sin AI-kreditgräns för i dag. Du kan inte få AI-svar förrän gränsen återställs. Kontakta forumets administratör om du vill veta mer.`
- `215903` `Try again` → `Försök igen`
- `215925` `Reasoning` → `Resonemang`
- `215927` `LLM` → `LLM`
- `215929` `Scan History` → `Skanningshistorik`
- `215931` `Sent Message` → `Skickat meddelande`
- `215933` `System Prompt` → `Systeminstruktion`
- `216203` `Credits remaining` → `Återstående krediter`
- `216249` `Included in plan` → `Ingår i abonnemanget`
- `216251` `Included usage` → `Användning som ingår`
- `216253` `Billed usage` → `Debiterad användning`
- `216255` `Cost` → `Kostnad`
- `221873` `AI Tool` → `AI-verktyg`
- `221875` `The AI tool to execute when the automation triggers` → `AI-verktyget som ska köras när automatiseringen utlöses`
- `221877` `LLM Model` → `LLM-modell`
- `221879` `Language model for tools that use llm.generate() (optional)` → `Språkmodell för verktyg som använder llm.generate() (valfritt)`

Källsnapshot, granskad PO, terminologi-/TM-underlag, API-kvitton, återläsning, siffer-/parenteskontroller, approvals och progress finns i samma katalog.
