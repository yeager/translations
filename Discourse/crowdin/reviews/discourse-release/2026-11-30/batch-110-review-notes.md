# Discourse Core release — batch 110: AI-agenter och verktyg (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Ett befintligt svenskt förslag (`Not set` → `Inte inställd`) lämnades orört. De övriga 31 fick nya förslag, inklusive båda pluralformerna för verktygsantal.

- Före: 14 418/21 503 fraser, 89 205/145 569 ord; 6 339 godkända; QA 805 misslyckade.
- Efter: 14 449/21 503 fraser, 89 387/145 569 ord; 6 339 godkända; QA 807 misslyckade och 13 656 passerade.
- Alla 32 textformer återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 056 fraser (Core release 7 054, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM hade inga exakta träffar för batchens saknade källfraser. Crowdins befintliga svenska form `Svara med en privat viskning` återanvändes för `Reply as Whisper`. Gist-funktionen följer tidigare Core-översättning: `Korta sammanfattningar i ämneslistan`. `AI-agent`, `AI-verktyg`, `MCP-server` och `verktyg` används konsekvent. `tagging topics` uttrycks som `lägga till taggar` för naturlig svenska.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna platshållar-/dublettkontroller kördes. Alla passerade. Svenskan använder samma pluralform `verktyg` i båda grammatiska formerna, vilket är korrekt för det oböjda neutrumordet; linterflaggan dokumenteras. Crowdin QA/Hunspell flaggar `MCP-servrar` och `tokenförbrukningen`, vilka dokumenteras som akronym plus svensk sammansättning.

## Förslag

- `229297` `Allows AI search` → `Tillåter AI-sökning`
- `229299` `Allows streaming AI agent completions` → `Tillåter strömning av AI-agenters svar`
- `229301` `Allows updating AI agents` → `Tillåter uppdatering av AI-agenter`
- `229303` `Allows managing AI artifacts (list, view, create, update, delete)` → `Tillåter hantering av AI-artefakter (lista, visa, skapa, uppdatera, ta bort)`
- `229305` `Create AI agent` → `Skapa AI-agent`
- `229307` `Update AI agent` → `Uppdatera AI-agent`
- `229309` `Delete AI agent` → `Ta bort AI-agent`
- `229311` `Agent` → `AI-agent`
- `229313` `AI agent to use for report generation` → `AI-agent som ska användas för att skapa rapporter`
- `229315` `Agent` → `AI-agent`
- `229317` `AI agent to use for triage (must have default LLM and User set)` → `AI-agent som ska användas för granskning (måste ha både standardmodell och användare angivna)`
- `229319` `Reply as Whisper` → `Svara med en privat viskning`
- `229321` `Whether the agent's response should be a whisper` → `Om AI-svaret ska vara en privat viskning`
- `229323` `Silent Mode` → `Tyst läge`
- `229325` `In silent mode the agent will receive the content but will not post anything on the forum - useful when performing triage using tools` → `I tyst läge får agenten innehållet men publicerar inget på forumet – användbart när granskningen görs med verktyg`
- `229327` `Agent` → `AI-agent`
- `229329` `Agent used to triage, be sure for it to reply with a single word you can use to trigger the action` → `Välj en AI-agent för granskningen. Ställ in den så att svaret består av ett enda ord som kan utlösa åtgärden`
- `229331` `Reply Agent` → `Svarsagent`
- `229333` `AI agent to use for replies (must have default LLM), will be prioritized over canned reply` → `AI-agent för svar (måste ha en standardmodell) som används i första hand i stället för ett förskrivet svar`
- `229335` `AI Agent` → `AI-agent`
- `229337` `The AI agent to use for analyzing and tagging topics` → `AI-agenten som ska analysera ämnen och lägga till taggar`
- `229343` `Back to AI features` → `Tillbaka till AI-funktioner`
- `229351` `Agents` → `Agenter`
- `229353` `Edit AI helper settings` → `Redigera inställningar för AI-assistenten`
- `229355` `AI Helper` → `AI-assistent`
- `229357` `Agents` → `Agenter`
- `229361` `Select agent` → `Välj AI-agent`
- `229363` `Tools` → `Verktyg`
- `229365` `MCP servers` → `MCP-servrar`
- `229367` `Selected MCP servers expose all of their tools by default. Narrow them per agent to reduce token usage and keep tool choice focused.` → `MCP-servrar ger som standard agenten tillgång till alla sina verktyg. Begränsa listan för varje agent för att minska tokenförbrukningen och hjälpa den att välja rätt verktyg.`
- `229369` `%{count} tool` / `%{count} tools` → `%{count} verktyg` / `%{count} verktyg`

Källsnapshot, granskad PO, terminologi-/TM-underlag, lintervarning, QA-/Hunspell-undantag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
