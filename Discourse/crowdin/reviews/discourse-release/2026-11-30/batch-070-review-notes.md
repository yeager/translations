# Discourse Core `release` — batch 070

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Före översättningen hämtades 30 aktuella källsträngar och deras svenska måltexter via API. Alla var fortfarande oöversatta. En sträng har två pluralformer, så batchen omfattar 31 former. `swedish-tm` gav inga exakta källträffar; inga maskinella förslag användes.

## Resultat

- 30 MCP-felmeddelanden för gruppmedlemskap, grupp- och temauppdateringar, användarkonton, moderering, rapporter och källkodsläsning översattes.
- Samtliga 31 former lästes tillbaka från Crowdin och verifierades, inklusive `one` och `other` för `group_update_existing_users_required`.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 236 → 13 266 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 79 145 → 79 481 av 145 569. QA: 612 → 617 misslyckade kontroller; 12 643 → 12 668 passerade.

## Terminologi och validering

Konsistenta Core-termer behölls, däribland `grupp`, `tema`, `användarkonto`, `inlägg`, `moderering`, `kodbas` och `godkännande`. Tekniska argument, namn och värden behölls exakt där de utgör API-identifierare: `before_post_id`, `before`, `update_existing_users`, `author_username`, `confirm`, `true`, `duration_days`, `start_date`, `end_date`, `child_theme_id`, `component:true`, shortcode-exemplen samt kataloger och storleksgränser. Alla `%{...}`-platshållare och pluralindex bevarades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, Hunspell och egna format-/platshållar-/literal-/trippelbokstavskontroller kördes. Inga fel från formattering, glossary, skrivregler, anglicismer eller egna kontroller. Hunspell och Crowdin QA flaggar avsiktligt bevarade API-token och tekniska uttryck (`before`, `confirm`, `true`, `component:true`, `.skills/`, `KiB`, `MiB`, `Markdown-format`) som rimliga undantag. Crowdins efterkontroll rapporterar även 31 likalydande översättningsförslag; dessa granskningsvarningar är inte godkännanden. Inga befintliga översättningar behövde rättas.

## Underlag

Källsnapshot, granskad PO/POT, svensk text, diff, TM-träffar, valideringsutdata, QA-resultat, API-kvitton och efterkontroller finns i den här katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-070.json`.
