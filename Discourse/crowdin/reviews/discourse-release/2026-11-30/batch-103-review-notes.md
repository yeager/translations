# Discourse Core release — batch 103: AI-konversationer (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 kontrollerades mot färsk Crowdin-källa och svensk status. 26 saknade översättning och fick nya förslag. En befintlig översättning rättades: `Request` hade förslaget `Förfrågning`, som är en tydlig kvalitetsbrist; `Begäran` skickades som ett nytt Crowdin-förslag. Fem befintliga förslag bedömdes godtagbara och lämnades orörda.

- Före: 14 231/21 503 fraser och 88 291/145 569 ord; 6 339 godkända; QA 781 misslyckade.
- Efter: 14 257/21 503 fraser och 88 367/145 569 ord; 6 339 godkända; QA 790 misslyckade och 13 481 passerade.
- Alla 27 skickade förslag återlästes via API. Godkännanden: 0 före och efter.
- Total återstående enligt inventeringen: 7 248 fraser (Core release 7 246, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav en exakt träff för `Request` → `Förfrågning`; den bedömdes felaktig i detta tekniska sammanhang och ersattes med `Begäran`. Övriga källsträngar hade inga exakta TM-träffar. Swedish FOSS terminology kontrollerades bland annat för `request` och `conversation` (`begäran`, `konversation`). `AI` och samtliga modell-/produktnamn behålls. `Fake Test Bot` översattes till `Falsk testchattbot`; kontexten säger att identifieraren är för test och inte visas i produktion. Formuleringen `Top P` förekommer inte i batchen.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell samt egna kontroller kördes. Formatkontroll, lint, svlang och kontroller mot `plugin`, `Top P`, tre identiska bokstäver och platshållare passerade. Strängarna saknar platshållare, markup, acceleratorer, länkar och pluralformer.

Hunspell och Crowdin QA flaggar `testchattbot` och modell-/produktnamnen `Sonnet`, `Cohere`, `Command`, `GPT-4`, `Omni`, `GPT-3.5`, `Gemini`, `Mixtral-8x7B` och `V0.1`. Det är dokumenterade tekniska identifierare/produktnamn eller en testidentifierare och behålls därför.

## Förslag

- `202689` `Copy response` → `Kopiera svaret`
- `202695` `Request` → `Begäran` (rättelse av befintligt `Förfrågning`)
- `202703` `Share conversation publicly` → `Dela konversationen offentligt`
- `202705` `Share and copy link` → `Dela och kopiera länken`
- `202707` `Update and copy link` → `Uppdatera och kopiera länken`
- `202709` `Delete share` → `Ta bort delningen`
- `202711` `Share AI conversation` → `Dela AI-konversation`
- `202713` `Share this AI conversation publicly` → `Dela AI-konversationen offentligt`
- `202717` `Invite to AI conversation` → `Bjud in till AI-konversation`
- `202719` `AI` → `AI`
- `202721` `Conversation with AI` → `Konversation med AI`
- `202723` `Copy AI conversation` → `Kopiera AI-konversation`
- `202727` `Interactions to share:` → `Antal frågor och svar att dela:`
- `202729` `Alternatively, you can share the entire conversation` → `Du kan också dela hela konversationen`
- `202731` `Fake Test Bot` → `Falsk testchattbot`
- `202733` `Claude 3 Opus` → `Claude 3 Opus`
- `202735` `Claude 3 Sonnet` → `Claude 3 Sonnet`
- `202737` `Claude 3 Haiku` → `Claude 3 Haiku`
- `202739` `Cohere Command R Plus` → `Cohere Command R Plus`
- `202741` `GPT-4` → `GPT-4`
- `202743` `GPT-4 Turbo` → `GPT-4 Turbo`
- `202745` `GPT-4 Omni` → `GPT-4 Omni`
- `202747` `GPT-3.5` → `GPT-3.5`
- `202749` `Claude 2` → `Claude 2`
- `202751` `Gemini` → `Gemini`
- `202753` `Mixtral-8x7B V0.1` → `Mixtral-8x7B V0.1`
- `202755` `What can I help with?` → `Vad kan jag hjälpa dig med?`

Källsnapshot, ID-lista, granskad PO, TM-/termbanksunderlag, lokala QA-resultat, Crowdin-kvitton, återläsning, approvals och progress finns i samma katalog.
