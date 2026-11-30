# Discourse Core release — batch 112: AI-agentåtkomst och verktygsbudget (2026-11-30)

## Omfattning och status i Crowdin

32 strängar i fil 2371 hämtades på nytt från Crowdin API. Två befintliga översättningar bedömdes godtagbara. De övriga 30 fick svenska förslag, inklusive pluralformer för verktygsantal.

- Före: 14 475/21 503 fraser, 89 538/145 569 ord; 6 339 godkända; QA 809 misslyckade.
- Efter: 14 505/21 503 fraser, 89 697/145 569 ord; 6 339 godkända; QA 812 misslyckade och 13 707 passerade.
- Alla 33 textformer återlästes via API. Godkännanden: 0 före och efter.
- Återstående enligt inventeringen: 7 000 fraser (Core release 6 998, Follow 1, Salesforce 1).

## Terminologi och TM

Swedish TM gav exakta träffar för `Select all` → `Markera alla` och `Clear all` → `Avmarkera alla`; de följdes. Övriga fraser hade inga exakta TM-träffar. Chat-dm och forumets privata meddelanden hålls isär som `direktmeddelanden i chatten` respektive `privata meddelanden`. `verktyg`, `token`, `MCP-server` och `AI-agent` följer Discourse-terminologin.

## Validering och QA

`msgfmt --check --check-format`, `l10n-lint --language sv --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna platshållar-/suffixkontroller kördes. Alla passerade. Crowdin QA/Hunspell flaggar `granskningskön`, `Tokenförbrukning` och `MCP-server`; de dokumenteras som svenska sammansättningar/teknisk terminologi. Två pluralformer använder samma substantiv `verktyg`, som inte böjs efter antal; det är korrekt svenska och validerades mot Crowdins pluralfält.

## Förslag

- `229461` `If enabled, users in allowed groups can send direct messages to this agent.` → `Om det aktiveras kan användare i tillåtna grupper skicka direktmeddelanden till agenten.`
- `229463` `Allow chat channel mentions` → `Tillåt omnämnanden i chattkanaler`
- `229465` `If enabled, users in allowed groups can mention this agent in chat channels.` → `Om det aktiveras kan användare i tillåtna grupper omnämna agenten i chattkanaler.`
- `229467` `Allow personal messages` → `Tillåt privata meddelanden`
- `229469` `If enabled, users in allowed groups can send personal messages to this agent.` → `Om det aktiveras kan användare i tillåtna grupper skicka privata meddelanden till agenten.`
- `229471` `Allow topic mentions` → `Tillåt omnämnanden i ämnen`
- `229473` `If enabled, users in allowed groups can mention this agent in topics.` → `Om det aktiveras kan användare i tillåtna grupper omnämna agenten i ämnen.`
- `229475` `Require approval for moderation tools` → `Kräv godkännande för modereringsverktyg`
- `229477` `When enabled, moderation actions (close, delete, edit, etc.) will be sent to the review queue for moderator approval before execution.` → `När det här är aktiverat skickas modereringsåtgärder (stänga, ta bort, redigera med mera) till granskningskön för godkännande innan de utförs.`
- `229479` `Always use default language model` → `Använd alltid standardmodellen`
- `229483` `Agent saved` → `AI-agenten har sparats`
- `229487` `Enabled tools` → `Aktiverade verktyg`
- `229489` `tokens` → `token`
- `229491` `Context Cost` → `Kontextkostnad`
- `229493` `Token Usage` → `Tokenförbrukning`
- `229495` `Tool Count` → `Antal verktyg`
- `229497` `%{count} tool` / `%{count} tools` → `%{count} verktyg` / `%{count} verktyg`
- `229499` `~%{tokens} Tokens` → `~%{tokens} token`
- `229501` `%{name} (MCP server)` → `%{name} (MCP-server)`
- `229503` `~%{tokens} tokens, %{count} tool` / `~%{tokens} tokens, %{count} tools` → `~%{tokens} token, %{count} verktyg` / `~%{tokens} token, %{count} verktyg`
- `229505` `~%{tokens} tokens` → `~%{tokens} token`
- `229507` `%{name} tools` → `%{name}-verktyg`
- `229509` `By default this agent can use every tool from this server. Select a smaller set to limit access and reduce prompt cost.` → `Som standard kan agenten använda alla verktyg från den här servern. Välj färre verktyg för att begränsa åtkomsten och minska antalet token i instruktionen.`
- `229511` `Filter tools` → `Filtrera verktyg`
- `229513` `Select all` → `Markera alla`
- `229515` `Clear all` → `Avmarkera alla`
- `229517` `%{count} of %{total} tool selected` / `%{count} of %{total} tools selected` → `%{count} av %{total} verktyg markerat` / `%{count} av %{total} verktyg markerade`
- `229519` `No tools match this filter.` → `Inga verktyg matchar filtret.`
- `229521` `Moderate capacity` → `Måttlig kontextförbrukning`
- `229523` `High capacity` → `Hög kontextförbrukning`

Källsnapshot, granskad PO, TM-/terminologiunderlag, lintervarning, QA-/Hunspell-undantag, API-kvitton, återläsning, approvals och progress finns i samma katalog.
