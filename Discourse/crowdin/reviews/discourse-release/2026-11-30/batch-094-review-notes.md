# Discourse Core release — batch 094: AI-triage och funktioner (2026-11-30)

## Omfattning och status före batchen

32 oöversatta strängar i Core `release`, fil 2371, granskades. Källor, kontexter och svensk översättningsstatus hämtades på nytt via Crowdin API för samtliga 32 före översättningen. De är sammanhängande med AI-triage och AI-funktionernas administrationsvy. Filen hade 0 godkännanden före uppladdning.

- Core `release` före batchen: 13 943/21 503 fraser, 86 749/145 569 ord, 6 339 godkända; QA 733 misslyckade och 13 224 passerade.
- Alla 32 strängar saknade svensk översättning. Inga befintliga översättningar rättades.

## Terminologi och TM

Sökning i `swedish-tm/sv-discourse.tmx` gav två exakta träffar för `Flag post` → `Flagga inlägg`; formuleringen användes efter kontroll av kontexten. Ingen annan fras i batchen hade en exakt TM-träff. Swedish FOSS terminology gav användbara poster för `Chatbot` → `chattbot`, `Features` → `Funktioner` och `Explain` → `Förklara`. Posten `Bot` → `Bott` bedömdes inte passa sammanhanget; modulrubriken blev `Chattbotar`. TM-förslag behandlades inte automatiskt.

`Personal messages` återges som `privata meddelanden` enligt befintliga Discourse-översättningar. En staff-only `whisper` kallas `privat viskning`, AI-output återges som `utdata`, och `embeddings` som `inbäddningar`. Produktnamnet `Discord`, tekniska akronymer `AI`/`LLM` och källans kod-/identifierarvärden bevaras. Ingen svensk måltext använder `plugin`.

## Uppladdning och verifiering

Samtliga 32 förslag skickades via Crowdin-API och återlästes med exakt textmatchning. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

Core `release` efter batchen: 13 975/21 503 fraser och 86 902/145 569 ord översatta; 6 339 fraser godkända. QA: 736 misslyckade och 13 253 passerade. De tre nya QA-flaggorna gäller `chattbot`/`Chattbotar`, som stöds av SAOL och Swedish FOSS terminology.

## Kontroller

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och Crowdin QA kördes. `msgfmt`, lint, svlang och egna kontroller passerade. Hunspell flaggade `LLM`, `Chattbot`, `Chattbotar`, `chattbot` och `Discord`; det är en akronym, SAOL-/termbankstöd och produktnamn. Crowdin flaggade de tre chattbotformerna; de behölls eftersom Swedish FOSS terminology och SAOL stöder dem. Platshållare, markup, acceleratorer, förbudet mot `plugin` och regeln mot tre identiska bokstäver passerade.

## Granskade texter

- `201629` `Flag post` → `Flagga inlägg`
- `201631` `Flags post (either as spam or for review)` → `Flaggar inlägg (som skräppost eller för granskning)`
- `201633` `Include personal messages` → `Ta med privata meddelanden`
- `201635` `Also scan and triage personal messages` → `Skanna och granska även privata meddelanden`
- `201637` `Reply as Whisper` → `Svara med en privat viskning`
- `201639` `Whether the AI's response should be a whisper` → `Om AI-svaret ska vara en privat viskning`
- `201653` `Max output tokens` → `Maximalt antal token i svaret`
- `201655` `When specified, sets an upper bound to the maximum number of tokens the model can generate. Respects LLM's max output tokens limit` → `Om du anger ett värde begränsas antalet token som modellen kan generera. Modellens egen gräns för utdata gäller också`
- `201657` `AI` → `AI`
- `201659` `Features` → `Funktioner`
- `201673` `No LLM selected` → `Ingen LLM har valts`
- `201685` `Chatbot` → `Chattbot`
- `201687` `Bot` → `Chattbotar`
- `201689` `A chat bot that can answer questions and assist users in personal messages, forum and in chat` → `En chattbot som kan svara på frågor och hjälpa användare i privata meddelanden, på forumet och i chatten`
- `201699` `No features found matching your filters.` → `Inga funktioner matchar filtren.`
- `201703` `Summaries` → `Sammanfattningar`
- `201705` `Makes a summarization button available that allows visitors to summarize topics` → `Visar en knapp som låter användare sammanfatta ämnen`
- `201707` `Topic summaries` → `Sammanfattningar av ämnen`
- `201709` `Topic list's short summaries` → `Korta sammanfattningar i ämneslistan`
- `201713` `Enhances search experience by providing AI-generated answers to queries` → `Förbättrar sökningen med AI-genererade svar på frågor`
- `201717` `Embeddings` → `Inbäddningar`
- `201723` `Discord integration` → `Integration med Discord`
- `201727` `Discord search` → `Sökning på Discord`
- `201729` `Inferred concepts` → `Härledda begrepp`
- `201731` `Classifies topics and posts into areas of interest / labels.` → `Klassificerar ämnen och inlägg efter intresseområde eller etikett.`
- `201733` `Concepts inference` → `Skapa begrepp`
- `201735` `Concepts matching` → `Matcha begrepp`
- `201737` `Concepts deduplication` → `Ta bort dubbletter av begrepp`
- `201741` `Assists users in community interaction, such as creating topics, writing posts, and reading content` → `Hjälper användare att delta i gemenskapen, till exempel genom att skapa ämnen, skriva inlägg och läsa innehåll`
- `201743` `Proofread text` → `Korrekturläsning av text`
- `201745` `Suggest titles` → `Föreslå rubriker`
- `201747` `Explain` → `Förklara`
