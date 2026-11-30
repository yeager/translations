# Discourse Core release — batch 101: AI-hjälp och inbäddningar (2026-11-30)

## Omfattning och Crowdin-status

32 oöversatta strängar i Core `release`, fil 2371, granskades var för sig i sin UI-kontext. De omfattar AI-hjälpens menyer, fotnots- och redigeringsfunktioner, modellträffsäkerhet samt inbäddningskonfiguration. Aktuell källa, sammanhang och översättningsstatus hämtades på nytt via Crowdin API före uppladdning; alla 32 saknade svensk text.

- Före: 14 167/21 503 fraser, 87 948/145 569 ord; 6 339 godkända; QA 770 misslyckade.
- Efter: 14 199/21 503 fraser, 88 186/145 569 ord; 6 339 godkända; QA 773 misslyckade och 13 440 passerade.
- Alla 32 förslag skickades in och återlästes. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

## Terminologi och TM

`inbäddning` används genomgående för `embedding`, i linje med tidigare Discourse-granskning och svensk terminbank. `Relaterade ämnen` och `AI-sökning` följer de granskade Core-termerna. `prompt` återges som `instruktion`, fotnot som `fotnot`, miniatyr som `miniatyrbild`, och `Accuracy` som `träffsäkerhet`. `Matryoshka`-förklaringen behåller analogin med ryska dockor. `nomic-embed` och `stella` är modellnamn och står oförändrade.

TM gav en exakt träff för `Run test` → `Kör test`, granskad och använd i knappsammanhanget. `swedish-foss-terminology` kontrollerades för inbäddning och fotnot. Inga maskinella översättningar användes.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna kontroller kördes. Formatkontroller, lint och svlang passerade. Platshållare som `%{language}` och `%{error}` bevarades exakt. Ingen markup, accelerator, URL, pluralform eller formatargument förekom. Ingen måltext innehåller `plugin` eller tre likadana bokstäver i följd.

Crowdin QA har stavningsflaggor för `Discourse` (202549) och modellnamnen `nomic-embed` och `stella` (202585, 202587). Hunspell flaggar dessutom ord i de oförändrade platshållarna `%{language}` och `%{error}`. Dessa är avsiktliga produkt-/modellnamn och tekniska platshållare.

## Strängar

- `202489` `Enter a custom prompt...` → `Skriv en egen instruktion...`
- `202491` `Send prompt` → `Skicka instruktion`
- `202493` `Translate to %{language}` → `Översätt till %{language}`
- `202495` `Ask AI` → `Fråga AI`
- `202497` `Ask AI` → `Fråga AI`
- `202499` `AI is generating` → `AI genererar`
- `202509` `Add footnote` → `Lägg till fotnot`
- `202511` `Automatic insertion disabled, click copy button and edit it in manually` → `Automatisk infogning är inaktiverad. Kopiera med knappen och infoga för hand`
- `202513` `Explanation by AI` → `AI-förklaring`
- `202515` `Suggest edit` → `Föreslå ändring`
- `202517` `Suggested thumbnails` → `Föreslagna miniatyrbilder`
- `202541` `Add content first to perform AI actions on it` → `Lägg först till innehåll som AI kan arbeta med`
- `202543` `Model used:` → `Modell:`
- `202545` `Accuracy:` → `Träffsäkerhet:`
- `202547` `Embeddings` → `Inbäddningar`
- `202549` `Embeddings are numerical representations of data that capture meaning and relationships, enabling Discourse AI features like Related Topics and AI Search to understand and connect content.` → `Inbäddningar är numeriska representationer av data som fångar upp betydelser och samband. De hjälper Discourse AI-funktioner som Relaterade ämnen och AI-sökning att förstå och koppla samman innehåll.`
- `202551` `New embedding` → `Ny inbäddningskonfiguration`
- `202557` `Embedding configuration saved` → `Inbäddningskonfigurationen har sparats`
- `202561` `Are you sure you want to remove this embedding configuration?` → `Vill du verkligen ta bort den här inbäddningskonfigurationen?`
- `202563` `You haven't setup embeddings yet` → `Du har inte konfigurerat några inbäddningar än`
- `202565` `Select a preset...` → `Välj en förinställning...`
- `202567` `Configure manually` → `Konfigurera manuellt`
- `202573` `Run test` → `Kör test`
- `202575` `Running test...` → `Testar...`
- `202579` `Attempting to generate an embedding resulted in: %{error}` → `Försöket att skapa en inbäddning misslyckades: %{error}`
- `202581` `Once saved, this value can't be changed.` → `Det här värdet kan inte ändras efter att det har sparats.`
- `202583` `Defines the size of nested embeddings used for hierarchical or multi-layered representation of data, similar to how nested dolls fit within each other.` → `Anger storleken på nästlade inbäddningar som representerar data i flera nivåer, ungefär som ryska dockor som ryms i varandra.`
- `202585` `Task instruction prefix when generating embeddings of forum content. ONLY for embeddings models that require prefixes, like nomic-embed or stella. Not needed for most models.` → `Instruktionsprefix som används när inbäddningar skapas av foruminnehåll. ENDAST för inbäddningsmodeller som kräver prefix, till exempel nomic-embed eller stella. De flesta modeller behöver inget prefix.`
- `202587` `Task instruction prefix when generating embeddings of search queries. ONLY for embeddings models that require prefixes, like nomic-embed or stella. Not needed for most models.` → `Instruktionsprefix som används när inbäddningar skapas av sökfrågor. ENDAST för inbäddningsmodeller som kräver prefix, till exempel nomic-embed eller stella. De flesta modeller behöver inget prefix.`
- `202589` `The maximum number of tokens that can be processed at once when creating embeddings or handling a query.` → `Det högsta antalet token som kan bearbetas samtidigt när inbäddningar skapas eller en fråga behandlas.`
- `202591` `Determines how similarity between embeddings is calculated, using either cosine distance (measuring the angle between vectors) or negative inner product (measuring overlap of vector values).` → `Anger hur likheten mellan inbäddningar beräknas: med cosinusavstånd (vektorernas vinkel) eller negativ skalärprodukt (överlapp mellan vektorernas värden).`
- `202597` `Embeddings service URL` → `URL till inbäddningstjänsten`

Färsk käll- och översättningssnapshot, ID-lista, granskad PO, TM/termbanksresultat, QA, API-kvitton/återläsning, godkännandestatus, progress och validering finns i samma katalog.
