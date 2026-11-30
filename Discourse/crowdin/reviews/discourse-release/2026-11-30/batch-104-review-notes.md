# Discourse Core release — batch 104: AI-kompositör och rapporter (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API med svensk status före granskning. 19 saknade översättning och fick nya förslag. En tydlig böjningsmiss rättades: filtervärdet `Neutralt` ändrades till `Neutral`, så det passar som ett självständigt alternativ bredvid `Positiv` och `Negativ`. Tolv befintliga förslag bedömdes godtagbara och lämnades orörda.

- Före: 14 257/21 503 fraser, 88 367/145 569 ord; 6 339 godkända; QA 790 misslyckade.
- Efter: 14 276/21 503 fraser, 88 421/145 569 ord; 6 339 godkända; QA 790 misslyckade och 13 500 passerade.
- Samtliga 21 textformer återlästes via API, inklusive båda pluralformerna. Godkännanden: 0 före och efter. Inga batchspecifika QA-flaggor.
- Återstående enligt inventeringen: 7 229 fraser (Core release 7 227, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav en exakt träff för `Neutral` → `Neutralt`; den befintliga formuleringen var olämplig i en adjektivlista och rättades till `Neutral`. Övriga källsträngar hade inga exakta TM-träffar. Swedish FOSS terminology kontrollerades för bland annat `conversation` (`konversation`). I rapportdelen används `Känsloanalys`, `Känsloläge`, `Positiv`, `Neutral` och `Negativ` så att de fyra sentimentfiltren fungerar som parallella alternativ. AI-beskrivningen behåller den naturliga fortsättningen `med AI-sammanfattningar`.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna kontroller kördes. Alla passerade. Pluralmeddelandet använder samma naturliga svenska formulering i båda Crowdins pluralformer och behåller `%{count}` exakt. Övriga strängar saknar platshållare, markup, acceleratorer och länkar. Ingen måltext innehåller `plugin`, `Top P` eller tre identiska bokstäver i följd.

## Förslag

- `202757` `Submit question` → `Skicka frågan`
- `202761` `Ask a question...` → `Ställ en fråga …`
- `202763` `New Question` → `Ny fråga`
- `202765` `Message must be %{count} character or longer` / `Message must be %{count} characters or longer` → `Meddelandet måste innehålla minst %{count} tecken` / `Meddelandet måste innehålla minst %{count} tecken`
- `202767` `Conversations` → `Konversationer`
- `202775` `Upload files` → `Ladda upp filer`
- `202777` `Cannot submit while uploads are in progress` → `Det går inte att skicka medan filer fortfarande laddas upp`
- `202783` `Sentiment analysis` → `Känsloanalys`
- `202785` `Copy link to chart` → `Kopiera länk till diagrammet`
- `202789` `Positive` → `Positiv`
- `202791` `Neutral` → `Neutral` (rättelse av befintligt `Neutralt`)
- `202793` `Negative` → `Negativ`
- `202799` `Sentiment` → `Känsloläge`
- `202813` `Close summary panel` → `Stäng sammanfattningspanelen`
- `202815` `Compact` → `Kompakt`
- `202817` `Expanded` → `Expanderad`
- `202819` `with AI summaries` → `med AI-sammanfattningar`
- `202829` `Loading conversation` → `Läser in konversation`
- `202845` `There are no relevant settings available at this time` → `Det finns inga relevanta inställningar just nu`
- `202847` `AI-Flagged post` → `AI-flaggat inlägg`

Källsnapshot, ID-lista, granskad PO, valideringar, TM-/termbanksunderlag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
