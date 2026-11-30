# Discourse Core release — batch 099: kvoter och LLM-katalog (2026-11-30)

## Omfattning och status i Crowdin

32 oöversatta strängar i Core `release`, fil 2371, granskades rad för rad. Gruppen innehåller kvoter, AI-funktioner som använder modeller, modellmallar, testmeddelanden och leverantörsnamn. Källtexter, sammanhang och svensk status hämtades på nytt från Crowdin API före uppladdningen; alla 32 saknade svensk översättning.

- Före: 14 103/21 503 fraser, 87 538/145 569 ord; 6 339 godkända; QA 757 misslyckade.
- Efter: 14 135/21 503 fraser, 87 785/145 569 ord; 6 339 godkända; QA 765 misslyckade och 13 384 passerade.
- De 32 unika strängarna omfattar 33 former eftersom ID `202303` har pluralformerna `one` och `other`. Alla 33 former skickades in och återlästes. Fil 2371 hade 0 godkännanden före och efter; inga godkännanden ändrades.
- Crowdin flaggade tal och parenteser i tre kostnads-/kvottexter. Tre korrigerade förslag skickades in och återlästes: de anger nu källans `1`, `4`, `3/4` och parenteser, samt `1 miljon`. Gamla förslag raderades inte; rättelserna står som nya alternativ.

## Terminologi och TM

`swedish-tm/sv-discourse.tmx` gav en exakt träff: `Run test` → `Kör test`; den granskades i knappsammanhanget och användes. `swedish-foss-terminology` granskades för bland annat kvot, uppräkningstyp, API-anrop och öppen källkod. `Enum` blev `Uppräkning` i fältetiketten och `Enum value` blev `Värde i uppräkningen`. Andra valda termer: `quota` → `kvot`, `context window` → `kontextfönster`, `tokenizer` → `tokeniserare`. Leverantörernas varumärken lämnades oförändrade. Inga TM-förslag godtogs utan granskning.

Pluralmeddelandets båda former behåller `%{settings}` oförändrad. Engelskspecifik tumregel om token förklaras som ungefärlig och gäller uttryckligen engelska. Teknik- och produktnamn som AWS Bedrock, Anthropic, vLLM, Hugging Face, Cohere och OpenAI bevaras.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell, Crowdin QA och egna jämförelser kördes. Lint, formatkontroll, skrivregler, svengelska, pluralformskontroll, platshållare och siffer-/parenteskontroller passerade. Ingen markup, accelerator, URL eller formateringsargument förekom. Ingen svensk text innehåller `plugin` eller tre likadana bokstäver i följd.

Efter rättelserna har Crowdin QA åtta stavningsrader: `LLM-mallar`, `API-anropet`, `Indatakostnaden`, `Bedrock`, `Anthropic`, `vLLM`, `Hugging`/`Face` och `Cohere`. De är tekniska sammansättningar eller produktnamn. Hunspell flaggar även tekniska platshållarord (`error`, `model`, `settings`); dessa finns bara i den oförändrade `%{...}`-platshållaren. Samtliga rimliga stavningsundantag är dokumenterade.

## Strängar

- `202263` `Are you sure you want to delete this quota?` → `Vill du verkligen ta bort den här kvoten?`
- `202265` `Add quota` → `Lägg till kvot`
- `202279` `Maximum number of tokens (words and characters) that each user in this group can use within the specified duration. Tokens are the units used by AI models to process text - roughly 1 token = 4 characters or 3/4 of a word.` → `Maximalt antal token (ord och tecken) som varje användare i gruppen får använda under den angivna tidsperioden. Token är enheter som AI-modeller använder för att bearbeta text – ungefär 1 token = 4 tecken eller 3/4 ord på engelska.`
- `202283` `Maximum number of times each user in this group can use the AI model within the specified duration. This quota is tracked per individual user, not shared across the group.` → `Maximalt antal gånger varje användare i gruppen får använda AI-modellen under den valda tidsperioden. Kvoten gäller varje användare för sig, inte gruppens sammanlagda användning.`
- `202287` `AI bot` → `AI-bot`
- `202297` `AI search` → `AI-sökning`
- `202303` `one`: `This model is currently used by %{settings}. If misconfigured, the feature won't work as expected.` → `Den här modellen används just nu av %{settings}. Om den är felkonfigurerad fungerar funktionen inte som förväntat.`
- `202303` `other`: `This model is currently used by the following: %{settings}. If misconfigured, features won't work as expected. ` → `Den här modellen används just nu av följande funktioner: %{settings}. Om den är felkonfigurerad fungerar funktionerna inte som förväntat. `
- `202305` `General settings that work for most language models` → `Allmänna inställningar som passar de flesta språkmodeller`
- `202347` `Pre-configured open-source model utilizing %{model}` → `Förkonfigurerad modell med öppen källkod som använder %{model}`
- `202349` `Configured LLMs` → `Konfigurerade LLM:er`
- `202351` `Select your LLM` → `Välj en LLM`
- `202353` `Select a template to get started` → `Välj en mall för att komma igång`
- `202355` `Unconfigured LLM templates` → `Ej konfigurerade LLM-mallar`
- `202357` `LLMs (Large Language Models) are AI tools optimized for tasks like summarizing content, generating reports, automating customer interactions, and facilitating forum moderation and insights` → `LLM:er (stora språkmodeller) är AI-verktyg som är särskilt anpassade för att sammanfatta innehåll, skapa rapporter, automatisera kundkontakter och hjälpa till med moderering och analys i forum`
- `202359` `Manual configuration` → `Manuell konfiguration`
- `202361` `Set up` → `Konfigurera`
- `202365` `Run test` → `Kör test`
- `202367` `Running test...` → `Testar...`
- `202371` `Trying to contact the model returned this error: %{error}` → `Ett försök att kontakta modellen gav följande fel: %{error}`
- `202373` `The maximum number of tokens the model can process in a single request` → `Det högsta antalet token som modellen kan hantera i en enskild begäran`
- `202375` `The maximum number of tokens the model can generate in a single request` → `Det högsta antalet token som modellen kan generera i en enskild begäran`
- `202377` `The name used to reference this model across your site's interface.` → `Namnet som används för att hänvisa till modellen i webbplatsens gränssnitt.`
- `202379` `We include this in the API call to specify which model we'll use` → `Det här skickas med API-anropet för att ange vilken modell vi ska använda`
- `202385` `The input cost per 1M tokens for this model` → `Indatakostnaden per 1 miljon token för den här modellen`
- `202389` `The output cost per 1M tokens for this model` → `Kostnaden för utdata per 1 miljon token för den här modellen`
- `202391` `$/1M tokens` → `$/1 miljon token`
- `202393` `AWS Bedrock` → `AWS Bedrock`
- `202395` `Anthropic` → `Anthropic`
- `202397` `vLLM` → `vLLM`
- `202399` `Hugging Face` → `Hugging Face`
- `202401` `Cohere` → `Cohere`
- `202403` `OpenAI` → `OpenAI`

Färska källor/översättningar, pluralsnapshot, ID-lista, granskad PO, TM/termbanksresultat, QA, ursprungliga och korrigerade API-kvitton, återläsning, godkännandestatus, progress och validering finns i samma katalog.
