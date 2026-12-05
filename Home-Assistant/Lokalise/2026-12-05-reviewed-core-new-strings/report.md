# Home Assistant Core: nya svenska strängar

Radgranskning mot Core `c59afd2716e0e0db8f0239afd2b58efa0409a811` den 5 december 2026.

- 70 tomma aktiva svenska mål sparades i Lokalise och lästes tillbaka via API. Alla markeras verifierade med `is_unverified=false`; granskningsflaggan `is_reviewed=true` kunde inte sättas med aktuell API-roll.
- Platshållare bevarade: 70/70. `svlang` skrivregler och svengelska: inga fynd. Hunspell-sv flaggade endast sammansättningar och tekniska namn, som verifierades mot aktuell terminologi.
- TMX uppdaterad och XML-/TUID-kontrollerad: 70 nya enheter; inga befintliga behövde skrivas över.

Källinventeringen innehåller 68,824 strängar och 78,168 Lokalise-nycklar. Tomma mål bland aktiva nycklar som matchar aktuell källa efter batchen: 0. Lokalise saknar fortfarande 203 källnycklar, och tre källtexter avviker från engelskan i Lokalise. De listas i `inventory.json`.

## Granskade översättningar

- `component::aladdin_connect::exceptions::oauth_token_missing::message` — The stored credentials are no longer supported, reauthentication is required → **De sparade autentiseringsuppgifterna stöds inte längre. Du måste autentisera dig igen.**
- `component::bambu_lab::entity::button::pause_print::name` — Pause print → **Pausa utskriften**
- `component::bambu_lab::entity::button::resume_print::name` — Resume print → **Återuppta utskriften**
- `component::bambu_lab::entity::button::stop_print::name` — Stop print → **Stoppa utskriften**
- `component::collection_image::options::error::failed_browse` — Failed to browse media: {error} → **Det gick inte att bläddra bland mediefilerna: {error}**
- `component::collection_image::options::error::invalid_selection` — Invalid media selected: {error} → **Ogiltigt valt medium: {error}**
- `component::collection_image::options::error::selected_media_no_images` — The selected media has no images. Please select a media directory with images. → **Det valda mediet innehåller inga bilder. Välj en mediekatalog som innehåller bilder.**
- `component::collection_image::options::step::init::data::media` — Media → **Media**
- `component::collection_image::options::step::init::data_description::media` — The media where images will be retrieved from. → **Mediet som bilderna hämtas från.**
- `component::collection_image::options::step::init::description` — Updates the source media used for the collection. → **Uppdaterar den mediekälla som används för samlingen.**
- `component::hue::services::hue_activate_scene::fields::transition::description` — Transition duration it takes to bring devices to the state defined in the scene. → **Övergångstiden för att enheterna ska nå det tillstånd som scenen anger.**
- `component::hue::services::hue_activate_scene::fields::transition::name` — Transition → **Övergång**
- `component::knx::config_panel::entities::create::cover::knx::open_tilt_position::description` — Tilt position in Home Assistant at which the slats are open. Use 50% for venetian blinds that are open in the middle; the slats are then closed at 0% and 100%. Without 'Invert angle', 100% in Home Assistant is 0% in KNX. → **Lutningsposition i Home Assistant när lamellerna är öppna. Använd 50 % för persienner där lamellerna är öppna i mittenläget; vid 0 % och 100 % är de stängda. Utan ”Invertera vinkel” motsvarar 100 % i Home Assistant 0 % i KNX.**
- `component::knx::config_panel::entities::create::cover::knx::open_tilt_position::label` — Open tilt position → **Öppet lutningsläge**
- `component::matter::entity::binary_sensor::door::name` — Door → **Dörr**
- `component::monoprice::config::abort::reconfigure_unload_failed` — The existing configuration could not be unloaded. Restart Home Assistant and try again. → **Den befintliga konfigurationen kunde inte läsas in. Starta om Home Assistant och försök igen.**
- `component::monoprice::config::step::reconfigure::data::port` — Port → **Port**
- `component::sony_infrared::entity::button::audio::name` — Audio → **Ljud**
- `component::sony_infrared::entity::button::blue::name` — Blue → **Blå**
- `component::sony_infrared::entity::button::display::name` — Display → **Display**
- `component::sony_infrared::entity::button::down::name` — Down → **Ned**
- `component::sony_infrared::entity::button::eject::name` — Eject → **Mata ut**
- `component::sony_infrared::entity::button::fast_forward::name` — Fast forward → **Spola framåt**
- `component::sony_infrared::entity::button::green::name` — Green → **Grön**
- `component::sony_infrared::entity::button::home::name` — Home → **Hem**
- `component::sony_infrared::entity::button::left::name` — Left → **Vänster**
- `component::sony_infrared::entity::button::ok::name` — OK → **OK**
- `component::sony_infrared::entity::button::options::name` — Options → **Alternativ**
- `component::sony_infrared::entity::button::pop_up_menu::name` — Pop-up/Menu → **Popupmeny**
- `component::sony_infrared::entity::button::power::name` — Power → **Av/på**
- `component::sony_infrared::entity::button::red::name` — Red → **Röd**
- `component::sony_infrared::entity::button::return::name` — Return → **Retur**
- `component::sony_infrared::entity::button::rewind::name` — Rewind → **Spola tillbaka**
- `component::sony_infrared::entity::button::right::name` — Right → **Höger**
- `component::sony_infrared::entity::button::subtitle::name` — Subtitle → **Undertext**
- `component::sony_infrared::entity::button::top_menu::name` — Top menu → **Huvudmeny**
- `component::sony_infrared::entity::button::up::name` — Up → **Upp**
- `component::sony_infrared::entity::button::yellow::name` — Yellow → **Gul**
- `component::sony_infrared::selector::device_type::options::bluray` — Blu-ray → **Blu-ray**
- `component::tplink::entity::button::ptz_preset::name` — Go to preset {preset_name} → **Gå till förinställningen {preset_name}**
- `component::trafikverket_ferry::config::step::reauth_confirm::data_description::api_key` — The API key from your Trafikverket open data account → **API-nyckeln från ditt Trafikverket-konto för öppna data**
- `component::trafikverket_ferry::config::step::user::data_description::api_key` — The API key from your Trafikverket open data account → **API-nyckeln från ditt Trafikverket-konto för öppna data**
- `component::trafikverket_ferry::config::step::user::data_description::from` — The name of the harbor the ferry leaves from, for example Ekerö → **Namnet på hamnen som färjan avgår från, till exempel Ekerö.**
- `component::trafikverket_ferry::config::step::user::data_description::time` — Only show departures from this time of day. Leave empty to show the next departures → **Visa endast avgångar från den här tiden på dagen. Lämna tomt för att visa nästa avgångar.**
- `component::trafikverket_ferry::config::step::user::data_description::to` — The name of the harbor the ferry goes to. Leave empty to show departures to any harbor → **Namnet på hamnen som färjan går till. Lämna tomt för att visa avgångar till alla hamnar.**
- `component::trafikverket_ferry::config::step::user::data_description::weekday` — The days of the week to look for departures at the time above. Only used when a time is set → **Veckodagarna då avgångar ska visas vid den angivna tiden. Används bara om en tid har angetts.**
- `component::wyoming::entity::timer_list::timers::name` — Timers → **Tidtagare**
- `component::xbox::entity::event::achievement_unlocked::name` — Achievement unlocked → **Prestation upplåst**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::description::name` — Description → **Beskrivning**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::event_type::state::achievement_unlocked` — Achievement unlocked → **Prestation upplåst**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::game::name` — Game → **Spel**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::gamerscore::name` — Gamerscore → **Spelarpoäng**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::image::name` — Image → **Bild**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::name::name` — Name → **Namn**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::rarity::name` — Rarity → **Sällsynthet**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::rarity::state::common` — Common → **Vanlig**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::rarity::state::rare` — Rare → **Sällsynt**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::rarity::state::unset` — Unset → **Inte angivet**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::rarity_percentage::name` — Rarity percentage → **Sällsynthet i procent**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::time_unlocked::name` — Time unlocked → **Upplåsningstid**
- `component::xbox::entity::event::achievement_unlocked::state_attributes::title_id::name` — Title ID → **Spel-ID**
- `component::zwave_js::exceptions::addon_install_in_progress::message` — The Z-Wave JS app is being installed. Home Assistant will set up the integration once the app is running. → **Z-Wave JS-appen installeras. Home Assistant konfigurerar integrationen när appen har startat.**
- `component::zwave_js::exceptions::addon_invalid_server_version::message` — Z-Wave JS Server version {server_version} in the Z-Wave JS app is not compatible with this version of Home Assistant. Home Assistant will update the app if an update is available, and set up the integration once the update has finished. → **Z-Wave JS Server version {server_version} i Z-Wave JS-appen är inte kompatibel med den här versionen av Home Assistant. Home Assistant uppdaterar appen om det finns en uppdatering och konfigurerar sedan integrationen.**
- `component::zwave_js::exceptions::addon_not_installed::message` — The Z-Wave JS app is not installed. Home Assistant is installing and starting the app, and will set up the integration once the app is running. → **Z-Wave JS-appen är inte installerad. Home Assistant installerar och startar appen och konfigurerar integrationen när appen har startat.**
- `component::zwave_js::exceptions::addon_not_running::message` — The Z-Wave JS app is not running. Home Assistant is starting the app, and will set up the integration once the app is running. → **Z-Wave JS-appen körs inte. Home Assistant startar appen och konfigurerar integrationen när appen har startat.**
- `component::zwave_js::exceptions::addon_task_in_progress::message` — The Z-Wave JS app is being installed, updated or started. Home Assistant will set up the integration once this has finished. → **Z-Wave JS-appen installeras, uppdateras eller startas. Home Assistant konfigurerar integrationen när detta är klart.**
- `component::zwave_js::exceptions::addon_update_in_progress::message` — The Z-Wave JS app is being updated. Home Assistant will set up the integration once the update has finished. → **Z-Wave JS-appen uppdateras. Home Assistant konfigurerar integrationen när uppdateringen är klar.**
- `component::zwave_js::exceptions::server_version_too_new::message` — Z-Wave JS Server version {server_version} is too new for this version of Home Assistant. Update Home Assistant to fix this. → **Z-Wave JS Server version {server_version} är för ny för den här versionen av Home Assistant. Uppdatera Home Assistant för att lösa problemet.**
- `component::zwave_js::issues::server_version_too_new::description` — The Z-Wave JS Server version you are currently running ({server_version}) is too new for this version of Home Assistant. Please update Home Assistant to the latest version to fix this issue. If no update is available yet, go back to the previous version of the Z-Wave JS Server, or restore a backup of the Z-Wave JS app from before its update if you use the app. → **Den Z-Wave JS Server-version du kör ({server_version}) är för ny för den här versionen av Home Assistant. Uppdatera Home Assistant till den senaste versionen för att lösa problemet. Om det ännu inte finns någon uppdatering kan du återgå till föregående version av Z-Wave JS Server eller återställa en säkerhetskopia av Z-Wave JS-appen från före uppdateringen, om du använder appen.**
- `component::zwave_js::issues::server_version_too_new::title` — Newer version of Home Assistant needed → **En nyare version av Home Assistant krävs**

## Underlag

`readback.json`, `inventory.json`, `qa.json` och `tmx-manifest.json`.
