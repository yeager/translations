# Discourse Core release — batch 105: AI-automatisering och taggar (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API med svensk status före granskning. En befintlig svensk översättning (`Translations` → `Översättningar`) lämnades oförändrad. De övriga 31 fick nya förslag.

- Före: 14 276/21 503 fraser, 88 421/145 569 ord; 6 339 godkända; QA 790 misslyckade.
- Efter: 14 307/21 503 fraser, 88 615/145 569 ord; 6 339 godkända; QA 794 misslyckade och 13 527 passerade.
- Alla 31 förslag återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 198 fraser (Core release 7 196, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav inga exakta träffar för batchens saknade fraser. Swedish FOSS terminology kontrollerades för bland annat `conversation` (`konversation`) och `tag` (`tagg`). I inställningarna används `tagg` konsekvent, `privat meddelande` för PM, `token` som teknisk enhet och `konfidens` för modellens konfidensvärde. `Posts triage` återges som `Inläggsgranskning` utifrån den beskrivna modereringsfunktionen. Företagsnamnet Groq lämnas oförändrat.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna kontroller kördes. Alla språk-, format-, platshållar- och formateringskontroller passerade. Crowdin QA och Hunspell flaggar `Groq`, `tagglista`, `taggval` och `konfidens`; de dokumenteras som produktnamn, svenska sammansättningar respektive teknisk statistisk term. Inga andra QA-flaggor hör till batchen. Inga målsträngar innehåller `plugin`, `Top P` eller tre identiska bokstäver i följd.

## Förslag

- `202849` `AI-Flagged chat message` → `AI-flaggat chattmeddelande`
- `204027` `exit AI bot` → `Tillbaka till forumet`
- `204119` `There are no automations yet` → `Det finns inga automatiseringar än`
- `204121` `Automated reports` → `Automatiska rapporter`
- `204123` `Automatically creates concise overviews of activity, highlighting trends, key topics, and engagement` → `Skapar automatiskt korta översikter över aktiviteten och lyfter fram mönster, viktiga ämnen och engagemang`
- `204125` `Posts triage` → `Inläggsgranskning`
- `204127` `Automates moderation and management of posts by using configurable automation rules` → `Automatiserar moderering och hantering av inlägg med konfigurerbara regler`
- `204215` `Automatically translate all content on your forum to the user's preferred language` → `Översätt automatiskt allt innehåll i forumet till användarens valda språk`
- `213341` `Groq` → `Groq`
- `213673` `Use specific tag list (configured below)` → `Använd en angiven tagglista (konfigureras nedan)`
- `213675` `Let AI discover and use any site tags` → `Låt AI hitta och använda forumets taggar`
- `213681` `Tag Selection Mode` → `Läge för taggval`
- `213683` `Choose how the AI selects tags` → `Välj hur AI ska välja taggar`
- `213685` `Available Tags` → `Tillgängliga taggar`
- `213687` `Tags that the AI can choose from (only used in manual mode)` → `Taggar som AI får välja (används bara i manuellt läge)`
- `213689` `Confidence Threshold` → `Konfidensgräns`
- `213693` `Maximum Tags Per Post` → `Max antal taggar per inlägg`
- `213695` `Maximum number of tags that can be applied to a single post` → `Maximalt antal taggar som får läggas till på ett inlägg`
- `213697` `Maximum Post Tokens` → `Max antal token från inlägget`
- `213699` `Maximum number of tokens from the post content to analyze` → `Maximalt antal token från inläggets innehåll som ska analyseras`
- `213701` `Allow Restricted Tags` → `Tillåt begränsade taggar`
- `213703` `Allow AI to suggest and apply tags with restricted permissions or visibility.` → `Tillåt AI att föreslå och lägga till taggar med begränsad behörighet eller synlighet.`
- `213705` `Maximum Posts for Context` → `Max antal inlägg som kontext`
- `213707` `Maximum number of posts from the topic to include for analysis context (default: 5)` → `Maximalt antal inlägg från ämnet som ska ingå i analysunderlaget (standard: 5)`
- `213713` `Minimum confidence percentage (0-100) required to apply suggested tags` → `Lägsta konfidens i procent (0–100) för att föreslagna taggar ska läggas till`
- `213741` `Translation statistics` → `Översättningsstatistik`
- `213751` `%{percentage}%` → `%{percentage} %`
- `213765` `Notify author via PM` → `Meddela författaren via privat meddelande`
- `213767` `Send a personal message to the post author when their post is queued and deleted` → `Skicka ett privat meddelande till inläggets författare när inlägget läggs i kön och tas bort`
- `213769` `PM sender` → `Avsändare`
- `213771` `User who will send the PM (defaults to system)` → `Användare som skickar det privata meddelandet (standard: systemanvändaren)`

Källsnapshot, ID-lista, granskad PO, terminologi-/TM-underlag, QA-resultat, API-kvitton, återläsning, approvals och progress finns i samma katalog.
