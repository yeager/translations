# Discourse Core `release` — batch 071

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Nästa kandidater identifierades från den sparade källinventeringen; de 40 valda källtexterna, kontexterna och svenska måltexterna hämtades därefter på nytt direkt från Crowdin API. Alla var fortfarande oöversatta. `swedish-tm` gav inga exakta källträffar och inga osäkra TM-förslag användes.

## Resultat

- 40 MCP-felmeddelanden om tema- och temakod, tagggrupper och webhookar översattes.
- Samtliga 40 förslag lästes tillbaka från Crowdin och verifierades.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release`: 13 266 → 13 306 av 21 503 fraser översatta; 6 339 godkända före och efter. Ord: 79 481 → 79 978 av 145 569. QA: 617 → 636 misslyckade kontroller; 12 668 → 12 689 passerade.

## Terminologi och validering

`tema`, `komponent`, `tagg`, `Git-arkiv`, `migrering`, `webhook`, `händelse` och `ping` har använts konsekvent med Discourse-kontexten. För att följa projektets regel om högst två identiska bokstäver i följd används `gruppen med taggar` i stället för ett sammansatt ord med tre g. API-argument och värden, inklusive `css`, `javascript`, `discourse_get_theme`, `code_revision`, `target`, `common`, `name`, `scss`, `extra_js`, `.js`, `value`, `upload_id`, `parent_theme_id`, `component:true`, `allow_tag_creation=true` och `%{...}`-platshållare, bevarades.

`msgfmt --check --check-format`, `l10n-lint --glossary discourse-glossary.tsv`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och egna format-/platshållar-/literal-/trippelbokstavskontroller passerade. Crowdin/Hunspell flaggar produkt- och kodtermer som `css`, `javascript`, `target`, `common`, `name`, `scss`, `.js`, `value`, `component`, `true`, `Git-arkiv`, `base64`, `taggnamn`, `webhook`, `ping` och tekniska sammansättningar; dessa är avsiktliga och bibehålls. QA rapporterade 19 stavningsposter och 40 varningar om identiska översättningar i andra strängar. Dubblettvarningarna är inte godkännanden.

## Underlag

Candidate index, färska källor/översättningar, granskad PO/POT, svensk text, diff, TM-resultat, verktygsutdata, CrowdIn QA, API-kvitton och efterkontroller finns i den här katalogen. Progress finns även i `original/batches/discourse-release-current-20261130/progress-after-batch-071.json`.
