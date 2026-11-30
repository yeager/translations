# Discourse Core release — batch 097: AI-användning, RAG och verktyg (2026-11-30)

## Omfattning och Crowdin-status

32 oöversatta strängar i Core `release`, fil 2371, granskades rad för rad. De omfattar kostnads- och tokenstatistik, RAG-indexering och filuppladdning samt insticksverktygens admintexter. Källtext, sammanhang och svensk översättningsstatus hämtades på nytt från Crowdin API före uppladdning; alla 32 saknade då svensk text.

- Före: 14 039/21 503 fraser, 87 212/145 569 ord; 6 339 godkända; QA 747 misslyckade.
- Efter: 14 071/21 503 fraser, 87 446/145 569 ord; 6 339 godkända; QA 754 misslyckade och 13 331 passerade.
- 32 förslag skickades in och alla 32 återlästes från Crowdin API. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

## Terminologi och TM

`swedish-tm/sv-discourse.tmx` hade två exakta träffar: `Last week` → `Senaste veckan` och `Last month` → `Senaste månaden`. Båda återanvändes efter kontroll av filterknapparnas sammanhang. `RAG` är en vedertagen teknisk akronym och bevarades. `chunk` blev `textdel`, `OCR` bevarades, `feature` blev `funktion`, och tool/Tool översattes som `verktyg`/`verktygsnamn`. Teknisk termbank kontrollerades för relevanta ord; inga maskinella träffar användes utan granskning.

Filändelserna i filformatstexterna bevarades ordagrant och i samma ordning: `(.pdf)`, `(.txt)`, `(.md)`, `(.png, .jpeg)`. Den synliga formuleringen skiljer verktygets namn från dess LLM-identifierare enligt sammanhanget.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA samt egna format-/filändelsekontroller kördes. Samtliga formatkontroller, lint och svlang passerade. Skyddade token, markup, acceleratorer, URL:er, tal och formatargument saknades; ingen måltext innehåller `plugin` eller tre identiska bokstäver i följd.

Crowdin QA visar sju stavningsflaggor: `indatatoken` (201907), `LLM:erna`/`LLM-inställningarna` (201909), `RAG-modellen` (202095 och 202099), filändelserna (202111 och 202113) samt `Discourse-gränssnittet` (202145). Det rör sig om avsiktliga AI-termer, filformat eller produktnamn. Hunspell flaggade dessutom `LLM:en`, `LLM:erna`, `indatatoken`, `Markdown`, `RAG`, `RAG-modellen`, `LLM-inställningarna`, `Discourse-gränssnittet` och de bevarade filändelserna; dessa undantag är dokumenterade.

## Strängar

- `201903` `Tokens used when the LLM tries to understand what you are saying` → `Token som används när LLM:en försöker förstå vad du skriver`
- `201905` `Tokens used when the LLM responds to your prompt` → `Token som används när LLM:en svarar på din instruktion`
- `201907` `Previously processed request tokens that the LLM reuses to optimize performance and cost` → `Tidigare bearbetade indatatoken som LLM:en återanvänder för att förbättra prestandan och sänka kostnaden`
- `201909` `Cumulative cost of all tokens used by the LLMs based on specified cost metrics added to LLM configuration settings` → `Sammanlagd kostnad för alla token som LLM:erna har använt, beräknad utifrån kostnadsmåtten i LLM-inställningarna`
- `201913` `Last week` → `Senaste veckan`
- `201915` `Last month` → `Senaste månaden`
- `202091` `RAG` → `RAG`
- `202093` `Upload chunk tokens` → `Token per textdel`
- `202095` `The number of tokens to use for each chunk in the RAG model. Increase to increase the amount of context the AI can use. (changing will re-index all uploads)` → `Antalet token i varje textdel i RAG-modellen. Öka värdet om AI:n ska kunna använda mer sammanhang. (Om värdet ändras indexeras alla uppladdade filer på nytt.)`
- `202097` `Upload chunk overlap tokens` → `Överlappande token per textdel`
- `202099` `The number of tokens to overlap between chunks in the RAG model. (changing will re-index all uploads)` → `Antalet token som överlappar mellan textdelar i RAG-modellen. (Om värdet ändras indexeras alla uppladdade filer på nytt.)`
- `202101` `Indexing Language Model` → `Språkmodell för indexering`
- `202103` `The language model used for OCR during indexing of PDFs and images` → `Språkmodellen som används för OCR vid indexering av PDF-filer och bilder`
- `202105` `Show upload options` → `Visa uppladdningsalternativ`
- `202107` `Hide upload options` → `Dölj uppladdningsalternativ`
- `202111` `PDF (.pdf), Plaintext (.txt) or markdown (.md)` → `PDF (.pdf), ren text (.txt) eller Markdown (.md)`
- `202113` `Plaintext (.txt), markdown (.md), PDF (.pdf) or image (.png, .jpeg)` → `Ren text (.txt), Markdown (.md), PDF (.pdf) eller bild (.png, .jpeg)`
- `202115` `Add files` → `Lägg till filer`
- `202117` `Filter uploads` → `Filtrera uppladdningar`
- `202119` `Indexed` → `Indexerad`
- `202121` `Indexing` → `Indexerar`
- `202123` `Ready to be indexed` → `Klar för indexering`
- `202127` `Remove upload` → `Ta bort uppladdning`
- `202131` `Tools` → `Verktyg`
- `202137` `Tool already exists, would you like to update it?` → `Verktyget finns redan. Vill du uppdatera det?`
- `202139` `Overwrite` → `Skriv över`
- `202141` `You have not created any tools yet` → `Du har inte skapat några verktyg än`
- `202145` `Name will show up in the Discourse UI and is the short identifier you will use to find the tool in various settings, it should be distinct (it is required)` → `Namnet visas i Discourse-gränssnittet och är den korta beteckning som du använder för att hitta verktyget i olika inställningar; det måste vara unikt (obligatoriskt)`
- `202147` `New tool` → `Nytt verktyg`
- `202149` `Tool Name` → `Verktygsnamn`
- `202155` `A clear description of the tool's purpose for the language model` → `En tydlig beskrivning av verktygets syfte för språkmodellen`
- `202161` `Summary of tools purpose to be displayed to end users` → `Sammanfattning av verktygets syfte som visas för användarna`

API-källsnapshot, IDs, granskat PO, TM-träffar, QA-svar, uppladdningskvitton/återläsning, godkännanden, progress och validatorresultat finns i samma katalog.
