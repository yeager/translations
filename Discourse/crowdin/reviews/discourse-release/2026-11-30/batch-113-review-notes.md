# Discourse Core release — batch 113: kärnsampling och agentexempel (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Tre befintliga förslag lämnades orörda. Ett uppenbart fel i en maskinöversättning rättades: `Key` är ett JSON-fältnamn i användargränssnittet och översattes till `Nyckel`. De övriga 28 saknade strängarna fick nya förslag.

- Före: 14 505/21 503 fraser, 89 697/145 569 ord; 6 339 godkända; QA 812 misslyckade.
- Efter: 14 533/21 503 fraser, 89 946/145 569 ord; 6 339 godkända; QA 818 misslyckade och 13 729 passerade.
- Alla 29 förslag återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 6 972 fraser (Core release 6 970, Follow 1, Salesforce 1).

## Terminologi och TM

Användarens anmärkning om `Top P` följdes: fältnamnet och hjälpen översattes med `Kärnsampling`, i linje med redan granskade Core-strängar i batch 093 och 100. `Key` → `Nyckel` stöds av Swedish TM, som hade båda förslagen men också hade lämnat det engelska ordet oförändrat i en 100-procentig träff. `Priority` följer TM med `Prioritet`. `System prompt/message` skrivs `systeminstruktion`, konsekvent med tidigare batcher.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, decimal-/platshållarkontroller och kontroller av att `Top P` saknas i måltexterna kördes. Alla passerade. Crowdins stavningsflaggor gäller `AI:ns`, `tokenförbrukningen`, `RAG-modellen`, `Discourse-forum` och JSON-termer; de dokumenteras som tekniska namn eller svenska sammansättningar. Intervallen `0.0`–`2.0` och `0.0`–`1.0` bevarades exakt.

## Förslag

- `229525` `Too many tools` → `För många verktyg`
- `229527` `Excess tools degrade AI performance by taking up valuable conversation memory. Consider removing non-essential tools.` → `För många verktyg försämrar AI:ns resultat eftersom de tar upp värdefullt utrymme i konversationens minne. Ta bort verktyg som inte behövs.`
- `229529` `Each tool's definition is sent to the model on every request. Having many tools increases token usage and can confuse the model, leading to worse tool selection. Only keep tools this agent actually needs.` → `Varje verktygsbeskrivning skickas till modellen för varje förfrågan. Många verktyg ökar tokenförbrukningen och kan förvirra modellen så att den väljer fel verktyg. Behåll bara verktyg som agenten behöver.`
- `229531` `Forced tools` → `Tvingade verktyg`
- `229535` `Are you sure you want to delete this agent?` → `Vill du ta bort den här agenten?`
- `229537` `New agent` → `Ny AI-agent`
- `229539` `You have not created any agents yet` → `Du har inte skapat några AI-agenter än`
- `229541` `Agents` → `AI-agenter`
- `229543` `Agents` → `AI-agenter`
- `229547` `Temperature` → `Temperatur`
- `229549` `Temperature to use for the LLM. Increase to increase creativity (leave empty to use model default, generally a value from 0.0 to 2.0)` → `Temperatur för LLM:en. Höj värdet för att öka kreativiteten (lämna tomt för modellens standardvärde, vanligtvis ett värde mellan 0.0 och 2.0)`
- `229551` `Top P` → `Kärnsampling`
- `229553` `Top P to use for the LLM, increase to increase randomness (leave empty to use model default, generally a value from 0.0 to 1.0)` → `Kärnsampling för LLM:en. Höj värdet för att öka slumpmässigheten (lämna tomt för modellens standardvärde, vanligtvis ett värde mellan 0.0 och 1.0)`
- `229555` `Priority` → `Prioritet`
- `229557` `Priority agents are displayed to users at the top of the agent list. If multiple agents have priority, they will be sorted alphabetically.` → `Prioriterade AI-agenter visas högst upp i listan. Om flera agenter är prioriterade sorteras de alfabetiskt.`
- `229559` `Tool options` → `Verktygsalternativ`
- `229561` `Search conversation chunks` → `Antal textavsnitt att hämta`
- `229563` `The number of chunks to use for the RAG model searches. Increase to increase the amount of context the AI can use.` → `Antal textavsnitt som RAG-modellen ska hämta vid sökning. Höj värdet för att ge AI:n mer sammanhang.`
- `229565` `Agents are a powerful feature that allows you to customize the behavior of the AI engine in your Discourse forum. They act as a 'system message' that guides the AI's responses and interactions, helping to create a more personalized and engaging user experience.` → `AI-agenter är en kraftfull funktion som gör att du kan anpassa hur AI:n i ditt Discourse-forum beter sig. De fungerar som systeminstruktioner som styr AI:ns svar och samspel, så att användarupplevelsen blir mer personlig och givande.`
- `229567` `JSON response format` → `JSON-svarsformat`
- `229569` `No JSON format specified` → `Inget JSON-format har angetts`
- `229573` `Response structure` → `Svarsstruktur`
- `229575` `Key` → `Nyckel` (rättelse av befintligt `Key`)
- `229577` `Examples` → `Exempel`
- `229579` `Simulate previous interactions with the LLM and ground it to produce better result.` → `Simulera tidigare samtal med språkmodellen för att styra den mot bättre svar.`
- `229581` `New example` → `Nytt exempel`
- `229583` `Delete example` → `Ta bort exempel`
- `229585` `Example #%{number}` → `Exempel %{number}`
- `229587` `User message` → `Användarmeddelande`

Källsnapshot, granskad PO, TM-/terminologiunderlag, validering, QA-/Hunspell-undantag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
