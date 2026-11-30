# Discourse Core release — batch 106: AI-krediter och cache (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Fyra hade redan ett svenskt förslag och lämnades orörda; 28 saknade översättning och fick nya förslag. Crowdin QA flaggade därefter att två kostnadssträngar saknade siffran `1` från `1M`. De rättades till `per 1 miljon token`, skickades som nya förslag och återlästes. Sifferkontrollen för de två rättade förslagen är borta.

- Före: 14 307/21 503 fraser, 88 615/145 569 ord; 6 339 godkända; QA 794 misslyckade.
- Efter: 14 335/21 503 fraser, 88 809/145 569 ord; 6 339 godkända; QA 800 misslyckade och 13 549 passerade.
- Alla 30 uppladdade förslag (28 nya och 2 korrigerade alternativ) återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 170 fraser (Core release 7 168, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav inga exakta träffar för de saknade strängarna. Swedish FOSS terminology kontrollerades för bland annat `message` och `translation`. `privat meddelande`, `översättning`, `kredit`, `token` och `cache` används konsekvent. `promptcache` och `indatatoken` är tekniska sammansättningar; `AWS Bedrock` och dess ARN-identifierare behålls. Procenttecknet i platsvariablerna skrevs enligt svensk typografi med mellanrum (`%{percentage} %`).

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell samt egna format- och platshållarkontroller kördes. Alla passerade. De ursprungliga nummerkontrollerna för 1M har försvunnit efter rättelsen. Crowdin QA och Hunspell flaggar produktnamnet `AI-chattbot`, `Bedrock-rollens` och de tekniska formerna `Begärandetoken`, `indatatoken` och `promptcache`; dessa finns dokumenterade som rimliga undantag. Inga målsträngar innehåller `plugin`, `Top P` eller tre identiska bokstäver i följd.

## Förslag

- `213775` `Optional custom message to send to the author` → `Valfritt meddelande till författaren`
- `213901` `Fix the following errors in your configuration first:` → `Åtgärda följande fel i konfigurationen först:`
- `213975` `Translate post` → `Översätt inlägg`
- `213977` `Translates this post to all supported languages` → `Översätter det här inlägget till alla språk som stöds`
- `213979` `This will update any existing translations on this post. Are you sure?` → `Det här uppdaterar alla befintliga översättningar av inlägget. Vill du fortsätta?`
- `213997` `Post has been sent for translation` → `Inlägget har skickats för översättning`
- `214311` `Backfilling is disabled, only new posts will be translated.` → `Översättning av äldre inlägg är inaktiverad. Bara nya inlägg översätts.`
- `214315` `Translation Progress` → `Översättningsförlopp`
- `214325` `Allow System Posts` → `Tillåt systeminlägg`
- `214327` `Allow tagging of posts created by the system user.` → `Tillåt taggning av inlägg som skapats av systemanvändaren.`
- `214379` `Credit allocations` → `Kreditfördelning`
- `214381` `%{remaining} of %{total} credits remaining (%{percentage}%)` → `%{remaining} av %{total} krediter kvar (%{percentage} %)`
- `214385` `You have run out of AI credits for this model. AI features using this model will be unavailable until %{reset_date}` → `Du har förbrukat alla AI-krediter för den här modellen. AI-funktioner som använder modellen är otillgängliga fram till %{reset_date}`
- `214387` `Credits reset on %{time}` → `Krediterna återställs %{time}`
- `214389` `AI credit limit reached` → `AI-kreditgränsen har nåtts`
- `214491` `%{done} out of %{total} non-%{language} posts translated` → `%{done} av %{total} inlägg på andra språk än %{language} har översatts`
- `214503` `AI bot` → `AI-chattbot`
- `214931` `PM content` → `Innehåll i privat meddelande`
- `215339` `AWS Bedrock Role ARN` → `AWS Bedrock-rollens ARN`
- `215451` `Post illustrator` → `Inläggsillustratör`
- `215483` `This model has %{percentage}% of AI credits remaining today` → `Den här modellen har %{percentage} % av sina AI-krediter kvar i dag`
- `215587` `Cache read tokens` → `Token lästa från cache`
- `215589` `Cache write tokens` → `Token skrivna till cache`
- `215591` `Previously processed request tokens that the LLM reuses from cache to optimize performance and cost` → `Begärandetoken som språkmodellen återanvänder från cache för att spara tid och pengar`
- `215593` `Request tokens that were written to cache for potential future reuse` → `Begärandetoken som sparades i cache för framtida återanvändning`
- `215595` `Cache write cost` → `Kostnad för att skriva till cache`
- `215597` `The cached input cost per 1M tokens for this model (when reading from prompt cache)` → `Kostnad för indatatoken från promptcache per 1 miljon token (vid läsning)` (QA-rättad från varianten utan `1`)
- `215599` `The cache write cost per 1M tokens for this model (when writing to prompt cache)` → `Kostnad per 1 miljon token (vid skrivning till promptcache)` (QA-rättad från varianten utan `1`)

Källsnapshot, ID-lista, granskad PO, TM-/termbanksunderlag, QA och sifferkontroller, kvitton, återläsning, approvals och progress finns i samma katalog.
