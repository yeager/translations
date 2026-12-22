# Home Assistant Frontend: källkodsreferenser i svensk översättning

Datum: 2026-12-22  
Lokalise-projekt: Home Assistant - frontend  
Källkod: home-assistant/frontend @ 350fd0314c6be60e107b2ae619637e6184add4fd

## Ändring

Jämförde aktuell `src/translations/en.json` med föregående granskade källversion och Lokalise. Bland 173 nya eller ändrade källposter fanns 55 där källtexten nu är en referens till en annan nyckel. 37 av dessa hade redan en svensk text. I samtliga fall var den svenska texten exakt lika med den svenska ägarnyckelns värde.

Uppdaterade 36 Lokalise-översättningar till exakt den referens som den aktuella engelska källan anger. Varje ägarnyckel fanns och hade en svensk översättning. Den återstående kandidaten lämnades orörd eftersom ägarnyckeln saknar svensk översättning, i enlighet med instruktionen att hoppa över sådana nycklar.

Ändrade nycklar:

- `ui::dialogs::helper_settings::schedule::schedule`
- `ui::panel::config::automation::editor::actions::type::wait_template::branches_need_timeout`
- `ui::panel::config::automation::editor::actions::type::wait_template::on_complete`
- `ui::panel::config::automation::editor::actions::type::wait_template::on_timeout`
- `ui::panel::lovelace::editor::action-editor::add_action`
- `ui::panel::lovelace::editor::badge::entity::data_description::double_tap_action`
- `ui::panel::lovelace::editor::badge::entity::data_description::hold_action`
- `ui::panel::lovelace::editor::badge::entity::data_description::tap_action`
- `ui::panel::lovelace::editor::card::tile::data::double_tap_action`
- `ui::panel::lovelace::editor::card::tile::data::hold_action`
- `ui::panel::lovelace::editor::card::tile::data::tap_action`
- `ui::panel::lovelace::editor::card::tile::data_description::double_tap_action`
- `ui::panel::lovelace::editor::card::tile::data_description::hold_action`
- `ui::panel::lovelace::editor::card::tile::data_description::icon_double_tap_action`
- `ui::panel::lovelace::editor::card::tile::data_description::icon_hold_action`
- `ui::panel::lovelace::editor::card::tile::data_description::icon_tap_action`
- `ui::panel::lovelace::editor::card::tile::data_description::tap_action`
- `ui::panel::lovelace::editor::features::types::climate-fan-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::climate-fan-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::climate-hvac-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::climate-hvac-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::climate-preset-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::climate-preset-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::climate-swing-horizontal-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::climate-swing-horizontal-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::climate-swing-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::climate-swing-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::fan-preset-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::fan-preset-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::humidifier-modes::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::humidifier-modes::selector::style::options_description::icons`
- `ui::panel::lovelace::editor::features::types::select-options::selector::style::options_description::buttons`
- `ui::panel::lovelace::editor::features::types::select-options::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::timer-presets::selector::style::options_description::buttons`
- `ui::panel::lovelace::editor::features::types::timer-presets::selector::style::options_description::dropdown`
- `ui::panel::lovelace::editor::features::types::water-heater-operation-modes::selector::style::options_description::dropdown`

## Verifiering

- Lokalise direkt-API: alla 36 rader lästes tillbaka. Referenstexten matchar källan exakt, och upplöst svensk text matchar det tidigare värdet från ägarnyckeln.
- `l10n-lint`: 36 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: inga fel. `svlang svengelska`: inga träffar.
- Hunspell-sv: inga flaggade ord i de 36 upplösta svenska strängarna.
- Swedish TM: exakta källtextträffar kontrollerades. För `Schedule` innehåller TM flera alternativ, däribland den aktiva översättningen `Schema`; ingen konflikt med ägarnycklarnas aktuella svenska text hittades.
- Swedish FOSS Terminology: kontrollerade relevanta ord som `Schedule → Schema` och `Resize → Ändra storlek`; inga motstridiga termer.

Källor: [frontendens engelska översättningar](https://github.com/home-assistant/frontend/blob/350fd0314c6be60e107b2ae619637e6184add4fd/src/translations/en.json).
