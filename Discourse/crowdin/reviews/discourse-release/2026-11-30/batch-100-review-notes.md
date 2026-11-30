# Discourse Core release — batch 100: leverantörsinställningar och AI-hjälp (2026-11-30)

## Omfattning och status i Crowdin

32 oöversatta strängar i Core `release`, fil 2371, granskades rad för rad. Gruppen omfattar modell-/leverantörsinställningar, parametrar för resonemang och strömning samt AI-hjälpen i ämnesredigeraren. Aktuella källor, sammanhang och översättningsstatus hämtades via Crowdin API före uppladdning; alla 32 saknade svensk text.

- Före: 14 135/21 503 fraser, 87 785/145 569 ord; 6 339 godkända; QA 765 misslyckade.
- Efter: 14 167/21 503 fraser, 87 948/145 569 ord; 6 339 godkända; QA 770 misslyckade och 13 411 passerade.
- Alla 32 förslag återlästes. ID `202437` fick ett rättat förslag för att undvika en onaturlig böjning av “begäran”; båda alternativen finns kvar, men det rättade förslaget lästes tillbaka från Crowdin.
- Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

## Terminologi

Användarens uttryckliga termval följs: `Top P` återges som **kärnsampling** i ID `202451`, även om källkommentaren föreslår att parameternamnet behålls. Tekniska API-identifierare påverkas inte. `Temperature` blir `temperatur`, `reasoning` blir `resonemang`, `system message` blir `systemmeddelande` och `streaming` blir `strömning/strömmande`. Discourse-TM hade inga exakta träffar. Swedish FOSS terminology kontrollerades för bland annat systemmeddelande, strömning och kvantisering; den svenska termen `kvantisering` användes. Leverantörs- och produktnamn behålls oförändrade.

API-värdena `fp16,fp8` bevarades exakt och kommaseparerade utan mellanslag. Inga maskinöversatta träffar användes.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna kontroller kördes. Formatkontroller, lint och svlang passerade. Ingen svensk text innehåller `plugin` eller tre likadana bokstäver i följd. Acceleratorer, markup, platshållare, URL:er och formateringsargument saknades; de särskilda API-värdena bevarades.

Fem Crowdin QA-stavningsrader återstår: `Ollama`, `SambaNova`, `OpenRouter`, `Bedrock-åtkomstnyckelns` och `fp16`/`fp8`. Det är produktnamn, AWS-terminologi respektive format-/API-värden. Hunspell flaggade också `Azure`, `CDCK`, `OpenAI` och andra leverantörsnamn. Undantagen är dokumenterade som egennamn eller tekniska värden.

## Strängar

- `202407` `Azure` → `Azure`
- `202409` `Ollama` → `Ollama`
- `202411` `CDCK` → `CDCK`
- `202413` `SambaNova` → `SambaNova`
- `202415` `Mistral` → `Mistral`
- `202417` `OpenRouter` → `OpenRouter`
- `202421` `AWS Bedrock access key ID` → `AWS Bedrock-åtkomstnyckelns ID`
- `202425` `Optional OpenAI organization ID` → `Valfritt organisations-ID för OpenAI`
- `202427` `Disable system message in prompts` → `Inaktivera systemmeddelandet i modellens instruktioner`
- `202429` `Enable native tool support` → `Aktivera inbyggt stöd för verktyg`
- `202431` `Disable native tool support (use XML based tools)` → `Inaktivera inbyggt stöd för verktyg (använd XML-baserade verktyg)`
- `202433` `Provider order (comma delimited list)` → `Leverantörernas prioritetsordning (kommaseparerad lista)`
- `202435` `Order of provider quantizations (comma delimited list eg: fp16,fp8)` → `Prioriteringsordning för leverantörernas kvantiseringar (kommaseparerad lista, till exempel: fp16,fp8)`
- `202437` `Disable streaming completions (convert streaming to non streaming requests)` → `Inaktivera strömmande svar (skicka varje svar i sin helhet)`
- `202439` `Reasoning effort (only applicable to reasoning models)` → `Resonemangsnivå (gäller bara resonemangsmodeller)`
- `202441` `Enable reasoning (only applicable to reasoning models)` → `Aktivera resonemang (gäller bara resonemangsmodeller)`
- `202445` `Number of tokens used for thinking` → `Antal token för tänkande`
- `202447` `Number of tokens used for reasoning` → `Antal token för resonemang`
- `202449` `Disable temperature (some thinking models don't support temperature)` → `Inaktivera temperatur (vissa resonemangsmodeller stöder inte temperatur)`
- `202451` `Disable top P (some thinking models don't support top P)` → `Inaktivera kärnsampling (vissa resonemangsmodeller stöder inte kärnsampling)`
- `202455` `Related topics` → `Relaterade ämnen`
- `202457` `Related` → `Relaterat`
- `202459` `Suggest changes using AI` → `Föreslå ändringar med AI`
- `202461` `Choose one of the options below, and the AI will suggest you a new version of the text.` → `Välj ett av alternativen nedan så föreslår AI en ny version av texten.`
- `202463` `Hint: You can also select a portion of the text before opening the helper to rewrite only that.` → `Tips: Du kan också markera en del av texten innan du öppnar AI-hjälpen för att bara skriva om den delen.`
- `202469` `No suggestions available` → `Inga förslag tillgängliga`
- `202471` `Please enter some content to generate suggestions.` → `Skriv något för att skapa förslag.`
- `202473` `Ask AI` → `Fråga AI`
- `202475` `AI is generating` → `AI genererar`
- `202479` `Try again` → `Skapa ett nytt förslag`
- `202485` `Suggested edits` → `Föreslagna ändringar`
- `202487` `Custom prompt` → `Egen instruktion`

Färsk källsnapshot, ID-lista, granskad PO, TM-resultat, Crowdin QA, API-kvitton/återläsning, rättelse, godkännandestatus, progress och valideringsresultat finns i samma katalog.
