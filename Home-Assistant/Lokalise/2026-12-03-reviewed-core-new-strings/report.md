# Home Assistant Core: nya svenska strängar

Radgranskning av nya och tomma svenska mål i Lokalise mot Home Assistant Core `7a027b34f5a5ece9cf1771ea0eebce83c91802c7` (3 december 2026).

- 60 tomma, aktiva mål granskades och sparades i Lokalise; samtliga 60 lästes tillbaka via API.
- Alla 60 är markerade som verifierade (`is_unverified=false`). Lokalise nekade `is_reviewed=true` med HTTP 403 för den aktuella rollen, så flaggan kunde inte sättas.
- Platshållare bevarade: 60/60. `svlang` skrivregler och svengelska: inga fynd. Hunspell-sv: inga fynd efter att nio belagda HA-termer och produktnamn lagts till i ordlistan.
- VVS-termen returluft kontrollerades mot Swegons svenska installationsunderlag. TMX uppdaterad i swedish-tm-rot: 60 nya poster; en termjustering sparades därefter i samma TMX-post; XML och unika TUID-koder validerade.

## Omfattning
Källan innehåller 68,839 strängar. 78,098 Lokalise-nycklar hämtades. Efter den här batchen återstår noll tomma svenska mål bland de aktiva nycklar som matchar aktuell Core-källa. 203 källnycklar saknar dock motsvarande Lokalise-nyckel och kunde därför inte sparas där; de redovisas i `inventory.json`. Tre strängar har käll-/engelsktextdrift i audit och lämnas till separat kontroll.

## Ändringar

- `component::electrasmart::entity::binary_sensor::filter_clean_required::name` — Filter cleaning required → **Filterrengöring krävs**
- `component::electrasmart::entity::binary_sensor::indoor_coil_sensor_fault::name` — Indoor coil sensor fault → **Fel på inomhusbatteriets givare**
- `component::electrasmart::entity::binary_sensor::return_air_sensor_fault::name` — Return air sensor fault → **Fel på returluftsgivaren**
- `component::nintendo_parental_controls::exceptions::invalid_auth::message` — Invalid authentication → **Ogiltig autentisering**
- `component::openhome::exceptions::communication_error::message` — An error occurred while communicating with the OpenHome device → **Ett fel uppstod vid kommunikation med OpenHome-enheten**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::alarm` — Alarm → **Larm**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::cherry_blossom` — Cherry Blossom → **Körsbärsblomning**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::christmas` — Christmas → **Jul**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::dream` — Dream → **Dröm**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::dynamic` — Dynamic → **Dynamisk**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::film` — Film → **Film**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::fireworks` — Fireworks → **Fyrverkerier**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::game` — Game → **Spel**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::halloween` — Halloween → **Halloween**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::heartthrob` — Heartthrob → **Hjärtklappning**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::lightning` — Lightning → **Blixt**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::meditation` — Meditation → **Meditation**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::mystery` — Mystery → **Mystik**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::new_year` — New Year → **Nyår**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::party` — Party → **Fest**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::rainbow` — Rainbow → **Regnbåge**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::rock` — Rock → **Rock**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::romance` — Romance → **Romantik**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::sleep` — Sleep → **Sömn**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::starlight` — Starlight → **Stjärnljus**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::starlit_sky` — Starlit Sky → **Stjärnklar himmel**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::sunrise` — Sunrise → **Soluppgång**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::sunset` — Sunset → **Solnedgång**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::valentine_day` — Valentine's Day → **Alla hjärtans dag**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::vitality` — Vitality → **Vitalitet**
- `component::switchbot_cloud::entity::light::light::state_attributes::effect::state::waves` — Waves → **Vågor**
- `component::switchbot_cloud::exceptions::invalid_effect::message` — Light effect {effect} is not supported. → **Ljuseffekten {effect} stöds inte.**
- `component::zendure::config::abort::already_configured` — Device is already configured → **Enheten är redan konfigurerad**
- `component::zendure::config::error::cannot_connect` — Failed to connect → **Det gick inte att ansluta**
- `component::zendure::config::error::invalid_host` — Invalid hostname or IP address → **Värdadressen är ogiltig.**
- `component::zendure::config::error::unknown` — Unexpected error → **Oväntat fel**
- `component::zendure::config::error::unsupported_device` — This Zendure model is not supported yet. → **Den här Zendure-modellen stöds inte ännu.**
- `component::zendure::config::step::user::data::host` — Host → **Värd**
- `component::zendure::config::step::user::data_description::host` — The hostname or IP address of your Zendure device on your home network. → **Värdnamnet eller IP-adressen till din Zendure-enhet i hemnätverket.**
- `component::zendure::config::step::user::description` — Set up your Zendure device to integrate with Home Assistant. → **Konfigurera Zendure-enheten för användning med Home Assistant.**
- `component::zendure::entity::sensor::battery_charge_power::name` — Battery charge power → **Laddningseffekt**
- `component::zendure::entity::sensor::battery_discharge_power::name` — Battery discharge power → **Urladdningseffekt**
- `component::zendure::entity::sensor::grid_input_power::name` — Grid input power → **Effekt från elnätet**
- `component::zendure::entity::sensor::grid_off_power::name` — Off-grid power → **Effekt vid ö-drift**
- `component::zendure::entity::sensor::max_charge_power::name` — Maximum charge power → **Maximal laddningseffekt**
- `component::zendure::entity::sensor::max_output_power::name` — Maximum output power → **Maximal uteffekt**
- `component::zendure::entity::sensor::output_home_power::name` — Output to home power → **Effekt till hemmet**
- `component::zendure::entity::sensor::pack_count::name` — Battery packs → **Batteripaket**
- `component::zendure::entity::sensor::pack_state::name` — Battery state → **Batteristatus**
- `component::zendure::entity::sensor::pack_state::state::charging` — Charging → **Laddar**
- `component::zendure::entity::sensor::pack_state::state::discharging` — Discharging → **Laddar ur**
- `component::zendure::entity::sensor::pack_state::state::standby` — Standby → **Viloläge**
- `component::zendure::entity::sensor::remaining_discharge_time::name` — Remaining discharge time → **Återstående urladdningstid**
- `component::zendure::entity::sensor::solar_input_power::name` — Solar input power → **Ingångseffekt från solceller**
- `component::zendure::entity::sensor::solar_power_1::name` — Solar power 1 → **Solcellseffekt 1**
- `component::zendure::entity::sensor::solar_power_2::name` — Solar power 2 → **Solcellseffekt 2**
- `component::zendure::entity::sensor::solar_power_3::name` — Solar power 3 → **Solcellseffekt 3**
- `component::zendure::entity::sensor::solar_power_4::name` — Solar power 4 → **Solcellseffekt 4**
- `component::zendure::exceptions::communication_error::message` — An error occurred while communicating with the Zendure device: {error} → **Ett fel uppstod vid kommunikation med Zendure-enheten: {error}**
- `component::zendure::exceptions::unknown_error::message` — An unknown error occurred with the Zendure device: {error} → **Ett okänt fel uppstod med Zendure-enheten: {error}.**

## Filer

- `readback.json`: samtliga översättningar och API-statusar.
- `inventory.json`: komplett jämförelse mellan Core och Lokalise, inklusive de saknade nycklarna.
- `qa.json`: kontroller och räknare.
- `tmx-manifest.json`: TMX-validering och SHA-256.
