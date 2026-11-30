# Discourse Core release — batch 111: AI-agentinställningar (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Sex befintliga svenska förslag bedömdes godtagbara och lämnades orörda. De övriga 26 fick nya förslag, med pluralformer för verktygsantal och svarsalternativ.

- Före: 14 449/21 503 fraser, 89 387/145 569 ord; 6 339 godkända; QA 807 misslyckade.
- Efter: 14 475/21 503 fraser, 89 538/145 569 ord; 6 339 godkända; QA 809 misslyckade och 13 680 passerade.
- Alla 29 textformer återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 030 fraser (Core release 7 028, Follow 1, Salesforce 1).

## Terminologi och TM

Discourse-TM gav inga exakta träffar för de saknade fraserna. Befintliga core-termer följdes: `privat viskning` för staff-only whisper, `AI-agent`, `AI-verktyg`, `språkmodell`, `Systeminstruktion` och `resonemang`. Den etablerade lokala termen `tagg` används i sammanhanget AI-taggar.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna platshållar-/sifferkontroller kördes. Alla passerade. Crowdin QA och Hunspell flaggar `botkonto` och `Standardspråkmodell`, som dokumenteras som svenska sammansättningar. Dimensionerna 256x256, 512x512 och 1024x1024, intervallet 20–99 och alla variabler är bevarade. De identiska `verktyg`-pluralformerna förekommer inte här; Crowdin-förslagen skiljer adjektivböjningen mellan singular och plural.

## Förslag

- `229371` `%{count} tool enabled` / `%{count} tools enabled` → `%{count} verktyg aktiverat` / `%{count} verktyg aktiverade`
- `229373` `All tools enabled` → `Alla verktyg är aktiverade`
- `229375` `%{count} of %{total} tool enabled` / `%{count} of %{total} tools enabled` → `%{count} av %{total} verktyg aktiverat` / `%{count} av %{total} verktyg aktiverade`
- `229377` `Choose tools` → `Välj verktyg`
- `229379` `Edit tools` → `Redigera verktyg`
- `229381` `Apply to all replies` → `Använd för alla svar`
- `229383` `Apply to first reply only` / `Apply to first %{count} replies` → `Använd endast för det första svaret` / `Använd för de första %{count} svaren`
- `229385` `Back to agents` → `Tillbaka till agenterna`
- `229395` `Conflict detected importing %{name}, would you like to update the existing agent?` → `En konflikt uppstod när %{name} importerades. Vill du uppdatera den befintliga agenten?`
- `229397` `Overwrite` → `Skriv över`
- `229401` `No language model selected` → `Ingen språkmodell vald`
- `229403` `Use agent's language model` → `Använd agentens språkmodell`
- `229423` `Percentage of context usage (20–99) at which automatic compression kicks in. Lower values trigger compression earlier, preserving more headroom.` → `Andel använt kontextutrymme (20–99) då automatisk komprimering startar. Lägre värden startar komprimeringen tidigare och lämnar mer utrymme.`
- `229431` `Low quality - cheapest (256x256)` → `Låg kvalitet – lägst kostnad (256x256)`
- `229433` `Medium quality (512x512)` → `Medelhög kvalitet (512x512)`
- `229435` `High quality - slowest (1024x1024)` → `Hög kvalitet – långsammast (1024x1024)`
- `229437` `Show thinking` → `Visa resonemang`
- `229439` `Will show end users the internal thinking and tool calls of the language model.` → `Visar slutanvändarna språkmodellens interna resonemang och verktygsanrop.`
- `229441` `Allow mentions` → `Tillåt omnämnanden`
- `229443` `If enabled, users in allowed groups can mention this user in posts, the AI will respond as this agent.` → `Om det här aktiveras kan användare i tillåtna grupper omnämna användaren i inlägg. AI svarar då som den här agenten.`
- `229447` `Create user` → `Skapa botkonto`
- `229449` `You can optionally attach a user to this agent. If you do, the AI will use this user to respond to requests.` → `Du kan koppla ett användarkonto till agenten. AI svarar då som den användaren.`
- `229451` `Default language model` → `Standardspråkmodell`
- `229455` `System prompt` → `Systeminstruktion`
- `229457` `Forced tool strategy` → `Strategi för tvingade verktyg`
- `229459` `Allow chat direct messages` → `Tillåt direktmeddelanden i chatten`

Källsnapshot, granskad PO, terminologi-/TM-underlag, validering, QA-/Hunspell-undantag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
