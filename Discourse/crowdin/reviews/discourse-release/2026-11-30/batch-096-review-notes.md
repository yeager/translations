# Discourse Core release — batch 096: skräpposttest och användningsstatistik (2026-11-30)

## Omfattning och Crowdin-status

32 oöversatta strängar i Core `release`, fil 2371, granskades rad för rad. Gruppen omfattar skräpposttestets resultat och varningar samt AI-användningens statistik, tabellrubriker, filter och hjälptexter. Källtext, kontext och aktuell översättningsstatus hämtades på nytt från Crowdin API före arbetet; samtliga 32 saknade då svensk översättning.

- Före: 14 007/21 503 fraser, 87 068/145 569 ord; 6 339 godkända; QA 742 misslyckade.
- Efter: 14 039/21 503 fraser, 87 212/145 569 ord; 6 339 godkända; QA 747 misslyckade och 13 306 passerade.
- 32 unika strängar skickades in och samtliga 32 återlästes från Crowdin API. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.

## Terminologi och TM

Translation Memory `swedish-tm/sv-discourse.tmx` gav fem exakta träffar: `Run test` → `Kör test`, `Not spam` → `Ej skräppost`, `Usage` → `Användning`, `Feature` → `Funktion` och `Model` → `Modell`. Alla jämfördes med strängens faktiska UI-sammanhang. Swedish FOSS terminology kontrollerades för funktioner, språk och skräppost; inga träffar godtogs maskinellt.

Genomgående terminologi: `spam` → `skräppost`, `feature` → `funktion`, `request tokens` → `indatatoken`, `response tokens` → `svarstoken`, `cached` → `cachelagrade`. `LLM` behölls som teknisk förkortning. Produktnamnet `Discourse` lämnades oförändrat. `Usage count` blev `Antal anrop`, eftersom kolumnen räknar LLM-anrop.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell-sv, Crowdin QA och egna jämförelser kördes. Formatkontroller, lint och svlang passerade. Inga platshållare, markup, acceleratorer, formateringsargument, URL:er eller tal fanns i batchens strängar. Ingen svensk text innehåller `plugin` eller tre likadana bokstäver i följd.

Crowdin QA visar fem stavningsflaggor: `Indatatoken` (ID 201879), `Svarstoken` (201881), `indatatoken` (201883 och 201887) samt `Discourse` (201899). Tokenformerna är avsiktliga AI-/LLM-facktermer; `Discourse` är ett produktnamn. Hunspell flaggar även `LLM`, `LLM:er` och `Nettoindatatoken`, vilka dokumenteras som tekniska förkortningar och sammansättningar.

## Strängar

- `201831` `Result` → `Resultat`
- `201833` `Scan log` → `Skanningslogg`
- `201835` `Run test` → `Kör test`
- `201839` `Not spam` → `Ej skräppost`
- `201841` `Items that the AI bot flagged as spam where moderators disagreed` → `Inlägg som AI-boten flaggade som skräppost trots att moderatorerna bedömde dem som godkända`
- `201843` `Items flagged by the community as spam that were not detected by the AI bot, which moderators agreed with` → `Inlägg som gemenskapen flaggat som skräppost, som AI-boten missat och som moderatorerna sedan bekräftat som skräppost`
- `201845` `Warning: spam scanning will not work correctly because the spam scan account is not an admin` → `Varning: skräppostskanningen fungerar inte korrekt eftersom kontot för skräppostskanning inte är administratör`
- `201847` `Fix` → `Åtgärda`
- `201849` `The error has been resolved!` → `Felet har åtgärdats!`
- `201851` `Usage` → `Användning`
- `201855` `Total tokens` → `Totalt antal token`
- `201857` `Tokens over time` → `Token över tid`
- `201859` `Usage per feature` → `Användning per funktion`
- `201861` `Feature` → `Funktion`
- `201863` `Usage count` → `Antal anrop`
- `201865` `Model` → `Modell`
- `201867` `Usage per model` → `Användning per modell`
- `201869` `Usage per user` → `Användning per användare`
- `201871` `All features` → `Alla funktioner`
- `201873` `All models` → `Alla modeller`
- `201879` `Request tokens` → `Indatatoken`
- `201881` `Response tokens` → `Svarstoken`
- `201883` `Net request tokens` → `Nettoantal indatatoken`
- `201885` `Cached tokens` → `Cachelagrade token`
- `201887` `Cached request tokens` → `Cachelagrade indatatoken`
- `201889` `Estimated cost` → `Uppskattad kostnad`
- `201891` `No user usage data found` → `Ingen användningsdata för användare hittades`
- `201893` `No model usage data found` → `Ingen användningsdata för modeller hittades`
- `201895` `No feature usage data found` → `Ingen användningsdata för funktioner hittades`
- `201897` `Tokens are the basic units that LLMs use to understand and generate text, usage data may affect costs` → `LLM:er använder token som grundenheter när de förstår och genererar text. Användningsdata kan påverka kostnaderna`
- `201899` `All requests made to LLMs through Discourse` → `Alla anrop till LLM:er via Discourse`
- `201901` `All the tokens used when prompting an LLM` → `Alla token som används i instruktioner till en LLM`

Färska källor/översättningar, ID-lista, granskad PO, TM-träffar, Hunspell-flaggor, API-kvitton och återläsning, QA, godkännandestatus och progress finns i samma katalog.
