# Home Assistant Frontend: granskning av nya svenska strängar

Datum: 2026-12-22  
Lokalise-projekt: Home Assistant - frontend  
Källkod: home-assistant/frontend @ 350fd0314c6be60e107b2ae619637e6184add4fd

## Omfattning

Jämförde Lokalise med aktuell `src/translations/en.json`. Av de nyligen tillagda källsträngarna hade 91 redan en svensk översättning. Granskade dessa med källkontext, QA-verktygen och terminologikällorna. Tomma mål och två saknade Lokalise-nycklar lämnades orörda.

## Korrigeringar skickade till Lokalise

- `ui::components::calendar::event::calendar_rejected`: skrev `i stället` enligt svensk stavning.
- `ui::components::todo::item::list_rejected`: skrev `i stället` och bytte `objekt` mot den mer passande termen `poster` för att-göra-listor.
- `ui::components::data-table::scroll_left`, `scroll_right`: `Bläddra` → `Rulla` för tabellens horisontella rullning.
- `ui::dialogs::helper_settings::schedule::data_description`: förenklade det tunga `schemaläggningsentiteten` till `schemats entitet`.
- `ui::dialogs::helper_settings::schedule::error_data`: ändrade `siffror` till `tal`, eftersom YAML-värden kan vara numeriska värden snarare än enskilda siffror.
- `ui::dialogs::helper_settings::schedule::error_load`: `ladda` → `läsa in` i felmeddelandet.
- `ui::dialogs::helper_settings::schedule::error_overlap`: använde den etablerade UI-termen `tidsblock` i stället för `tidsperiod`.
- `ui::dialogs::helper_settings::schedule::readonly_yaml`: ersatte det onaturliga `upprättat` med `konfigurerat`.
- `ui::panel::lovelace::editor::features::types::select-options::style_list::buttons_description`: gjorde formuleringen om knappraden naturligare.
- `ui::panel::media-browser::collection::delete_confirm_title`: harmoniserade med åtgärdsknapparnas `Ta bort` och skrev `Ta bort samlingen?`.

Alla 11 ändringar lästes tillbaka från Lokalise via översättnings-ID efter uppdateringen.

## QA

- `l10n-lint`: 91 poster, 0 fel. En varning gäller bara att `Resize {name} column` slutar med platshållaren medan svenska slutar med `{name}`; platshållaren är bevarad.
- `svlang skrivregler`: inga fel.
- `svlang svengelska`: inga träffar.
- Hunspell-sv: inga flaggade svenska ord. Flaggarna gäller engelska platshållare eller tangentnamn (`{name}`, `Delete`, `Shift`, `true`, `false`).
- Swedish TM: ingen exakt källtextträff för de 11 ändrade strängarna.
- Swedish FOSS Terminology: kontrollerade relevanta termer, bland annat `Schedule → Schema`, `Resize → Ändra storlek`, `Scroll → Rulla` och `Delete → Ta bort`; inga motstridiga termval hittades.
