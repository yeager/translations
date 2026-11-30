# Discourse Core release — batch 102: inbäddningstjänst och AI-konversationer (2026-11-30)

## Omfattning och status i Crowdin

32 saknade strängar i Core `release`, fil 2371, granskades rad för rad. De omfattar inbäddningstjänstens inställningar, AI-sökningens resultat och AI-konversationer. Källor, sammanhang och svensk status hämtades direkt från Crowdin API före uppladdningen; samtliga 32 saknade svensk översättning.

- Före: 14 199/21 503 fraser, 88 186/145 569 ord; 6 339 godkända; QA 773 misslyckade.
- Efter: 14 231/21 503 fraser, 88 291/145 569 ord; 6 339 godkända; QA 781 misslyckade och 13 464 passerade.
- Samtliga 32 förslag återlästes från API. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

## Terminologi och TM

Discourse-TM hade inga exakta träffar. Swedish FOSS terminology kontrollerades för `embedding` och `footnote`; svensk termen `inbäddning` och `fotnot` används. AI-funktionerna följer etablerade Core-översättningar: `Related Topics` → `Relaterade ämnen`, `AI Search` → `AI-sökning`, `Chatbot` → `chattbot`. `prompt` skrivs `instruktion`, `cosine distance` blir `cosinusavstånd` och `negative inner product` blir `negativ skalärprodukt`. Modellnamnen nomic-embed och stella bevaras. Inga maskinella träffar godtogs.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna kontroller kördes. Lint, formatkontroll, svlang, platshållare, fyrkantiga parenteser och förbudskontroller passerade. Ingen markup, accelerator, URL, pluralform eller formatargument förekom. Ingen måltext innehåller `plugin` eller tre identiska bokstäver i följd.

Crowdin QA visar åtta stavningsrader: `API-nyckel`, `Matryoshka-dimensioner`, `Hugging Face`, `Esc` och böjningarna `AI-chattbot`/`AI-chattbotar` (inklusive bestämd form). De är tekniska termer, produktnamn eller svensk chattbot-terminologi och dokumenteras som rimliga stavningsundantag. Hunspell flaggar samma undantag.

## Strängar

- `202599` `Embeddings service API Key` → `Inbäddningstjänstens API-nyckel`
- `202601` `Tokenizer` → `Tokeniserare`
- `202603` `Embedding dimensions` → `Inbäddningsdimensioner`
- `202605` `Sequence length` → `Sekvenslängd`
- `202607` `Embed prompt` → `Instruktionsprefix för inbäddning`
- `202609` `Search prompt` → `Instruktionsprefix för sökning`
- `202611` `Matryoshka dimensions` → `Matryoshka-dimensioner`
- `202613` `Distance function` → `Avståndsfunktion`
- `202615` `Negative inner product` → `Negativ skalärprodukt`
- `202617` `Cosine distance` → `Cosinusavstånd`
- `202619` `Hugging Face` → `Hugging Face`
- `202621` `OpenAI` → `OpenAI`
- `202625` `Cloudflare` → `Cloudflare`
- `202627` `CDCK` → `CDCK`
- `202631` `Model name` → `Modellnamn`
- `202633` `Topics (Semantic)` → `Ämnen (semantisk sökning)`
- `202647` `When enabled, additional AI search results will be added below.` → `När det här är aktiverat visas fler AI-sökresultat nedanför.`
- `202655` `in all topics and posts with AI` → `i alla ämnen och inlägg med AI`
- `202657` `Expand view` → `Expandera vyn`
- `202659` `Exit Fullscreen (ESC or Back button)` → `Avsluta helskärmsläge (Esc eller bakåtknappen)`
- `202661` `Run Artifact` → `Kör artefakt`
- `202667` `AI chatbot messages are monitored regularly by moderators.` → `Moderatorer granskar regelbundet meddelanden i konversationer med AI-chattbotar.`
- `202669` `Stop reply` → `Stoppa svaret`
- `202671` `[Untitled AI bot PM]` → `[Namnlöst privat meddelande med AI-chattbot]`
- `202673` `Start a PM with an AI bot` → `Starta ett privat meddelande med en AI-chattbot`
- `202675` `Copy AI conversation` → `Kopiera AI-konversation`
- `202677` `Conversation copied` → `Konversationen har kopierats`
- `202679` `Embed copied to clipboard` → `Inbäddningskod har kopierats till urklipp`
- `202681` `View raw AI request and response` → `Visa AI-begäran och svar i råformat`
- `202683` `Bot conversation history will appear here.` → `AI-chattbotens konversationshistorik visas här.`
- `202685` `View AI interaction` → `Visa AI-interaktion`
- `202687` `Copy request` → `Kopiera begäran`

Aktuell käll- och översättningssnapshot, ID-lista, granskad PO, TM/termbanksresultat, QA, API-kvitton/återläsning, godkännandestatus, progress och valideringsresultat finns i samma katalog.
