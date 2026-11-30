# Home Assistant Core, batch 127: position 15878–15997

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 106 direkta källmatchningar, 11 referenser och 3 historiska nycklar utan aktiv källväg. Samtliga 3 var redan rapporterade; de 117 aktiva posterna omfattar 101 nygranskade poster och 16 tidigare rapporterade. Alla 11 referenser matchar sina 11 ägare. Platshållare 120/120, tomma mål 0 och pluralposter 0. 26 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::zwave_js::services::set_config_parameter::fields::bitmask::description`
- Engelska: Target a specific bitmask (see the documentation for more information). Cannot be combined with 'Value size' or 'Value format'.
- Före: Använd en specifik bitmask (se dokumentationen för mer information). Kan inte kombineras med 'Value size' eller 'Value format'.
- Efter: Använd en specifik bitmask (se dokumentationen för mer information). Kan inte kombineras med inställningarna för värdets storlek eller format.
- Motivering: Översätter fältnamnen och tar bort kvarlämnad engelska.

### `component::zwave_js::services::set_config_parameter::fields::parameter::description`
- Engelska: The name (or ID) of the configuration parameter you want to configure.
- Före: Namnet (eller ID) på den konfigurationsparameter som du vill konfigurera.
- Efter: Namnet eller ID:t på konfigurationsparametern som du vill ändra.
- Motivering: Rättar prepositionen och gör beskrivningen mer direkt.

### `component::zwave_js::services::set_config_parameter::fields::value::description`
- Engelska: The new value to set for this configuration parameter.
- Före: Det nya värdet som ska ställas in för denna konfigurationsparameter.
- Efter: Nytt värde för konfigurationsparametern.
- Motivering: Tar bort en omständlig konstruktion.

### `component::zwave_js::services::set_config_parameter::name`
- Engelska: Set device configuration parameter
- Före: Ställ in konfigurationsparameter för enhet
- Efter: Ange enhetens konfigurationsparameter
- Motivering: Gör tjänstenamnet idiomatiskt.

### `component::zwave_js::services::set_lock_usercode::fields::code_slot::description`
- Engelska: Code slot to set the code.
- Före: Kodplats att ställa in koden på.
- Efter: Kodplats där koden ska anges.
- Motivering: Rättar den oidiomatiska konstruktionen.

### `component::zwave_js::services::set_lock_usercode::fields::usercode::description`
- Engelska: Lock code to set.
- Före: Låskod att ställa in.
- Efter: Låskod som ska anges.
- Motivering: Gör fältbeskrivningen kort och naturlig.

### `component::zwave_js::services::set_lock_usercode::name`
- Engelska: Set lock user code
- Före: Ställ in användarkod för lås
- Efter: Ange låsets användarkod
- Motivering: Rättar ordföljden och lägger till bestämd form.

### `component::zwave_js::services::set_value::description`
- Engelska: Changes any value that Z-Wave recognizes on a Z-Wave device. This action has minimal validation so only use this action if you know what you are doing.
- Före: Ändrar alla värden som Z-Wave känner igen på en Z-Wave-enhet. Denna tjänst har minimal validering så använd endast denna tjänst om du vet vad du gör.
- Efter: Ändrar ett värde som Z-Wave känner igen på en enhet. Åtgärden har begränsad validering. Använd den bara om du vet vad du gör.
- Motivering: Rättar övergeneraliseringen ”alla värden” och gör varningen mindre tung.

### `component::zwave_js::services::set_value::fields::command_class::description`
- Engelska: The ID of the command class for the value.
- Före: ID för värdets Command Class.
- Efter: ID för kommandoklassen som värdet tillhör.
- Motivering: Översätter Command Class enligt termlistan.

### `component::zwave_js::services::set_value::fields::options::description`
- Engelska: Set value options map. Refer to the Z-Wave documentation for more information on what options can be set.
- Före: Ange alternativens värde i en map. Se dokumentationen för Z-Wave för mer information om vilka alternativ som kan ställas in.
- Efter: Mappning med inställningsalternativ. Se dokumentationen för Z-Wave för information om vilka alternativ som kan anges.
- Motivering: Rättar felöversättningen ”map” och gör instruktionen naturlig.

### `component::zwave_js::services::set_value::fields::property::description`
- Engelska: The ID of the property for the value.
- Före: ID för egenskapen för värdet.
- Efter: ID för egenskapen som värdet avser.
- Motivering: Rättar upprepningen ”egenskapen för värdet”.

### `component::zwave_js::services::set_value::fields::property_key::description`
- Engelska: The ID of the property key for the value.
- Före: ID för egenskapsnyckeln för värdet.
- Efter: ID för egenskapsnyckeln som värdet avser.
- Motivering: Gör sambandet mellan egenskap och värde tydligare.

### `component::zwave_js::services::set_value::fields::wait_for_result::description`
- Engelska: Whether to wait for a response from the node. If not included in the payload, the integration will decide whether to wait or not. If enabled, the action can take a while if setting a value on an asleep battery device.
- Före: Anger om ett svar från noden ska inväntas. Om fältet inte ingår i nyttolasten avgör integrationen om den ska vänta. Om den är aktiverad kan åtgärden ta en stund när ett värde ställs in på en batterienhet som sover.
- Efter: Anger om ett svar från noden ska inväntas. Om fältet saknas i nyttolasten avgör integrationen om svaret ska inväntas. Om alternativet är aktiverat kan åtgärden ta en stund när ett värde ställs in på en batteridriven enhet som är i viloläge.
- Motivering: Rättar pronomenet ”den”, tydliggör standardbeteendet och ersätter den felaktiga formuleringen ”batterienhet som sover”.

### `component::sonos::entity::number::sub_gain::name`
- Engelska: Sub gain
- Före: Sub förstärkning
- Efter: Subwooferförstärkning
- Motivering: Gör etiketten begriplig och rättar särskrivningen.

### `component::sonos::entity::sensor::audio_input_format::name`
- Engelska: Audio input format
- Före: Format för ljudinmatning
- Efter: Ljudingångsformat
- Motivering: Gör den tekniska sammansättningen idiomatisk.

### `component::sonos::entity::switch::buttons_enabled::name`
- Engelska: Touch controls
- Före: Touch-kontroller
- Efter: Pekkontroller
- Motivering: Översätter den engelska termen i Sonos-integrationen.

### `component::sonos::entity::switch::dialog_level::name`
- Engelska: Speech enhancement
- Före: Förbättring av tal
- Efter: Talförbättring
- Motivering: Gör Sonos-funktionen begriplig på svenska.

### `component::sonos::entity::switch::loudness::name`
- Engelska: Loudness
- Före: Ljudstyrka
- Efter: Loudness-korrigering
- Motivering: Undviker den felaktiga betydelsen ”ljudstyrka”; Sonos anger att Loudness förstärker vissa frekvenser vid låg lyssningsvolym.

### `component::sonos::entity::switch::sub_enabled::name`
- Engelska: Subwoofer enabled
- Före: Bashögtalare aktiverad
- Efter: Subwoofer på
- Motivering: Gör tillståndsetiketten kort och begriplig.

### `component::sonos::entity::switch::surround_enabled::name`
- Engelska: Surround enabled
- Före: Surround aktiverad
- Efter: Surroundljud aktiverat
- Motivering: Rättar den oidiomatiska konstruktionen ”Surround aktiverad”.

### `component::sonos::entity::switch::surround_mode::name`
- Engelska: Surround music full volume
- Före: Surroundmusik full volym
- Efter: Surroundljud med full volym
- Motivering: Rättar ordföljden.

### `component::airvisual_pro::entity::sensor::outdoor_air_quality_index::name`
- Engelska: Outdoor air quality index
- Före: Index för luftkvalitet utomhus
- Efter: Luftkvalitetsindex utomhus
- Motivering: Gör sammansättningen mer naturlig.

### `component::twentemilieu::entity::sensor::non_recyclable_waste_pickup::name`
- Engelska: Non-recyclable waste pickup
- Före: Hämtning av avfall som inte kan återvinnas
- Efter: Hämtning av restavfall
- Motivering: Använder svensk avfallsterminologi för icke återvinningsbart avfall.

### `component::zeversolar::entity::sensor::energy_today::name`
- Engelska: Energy today
- Före: El i dag
- Efter: Energiproduktion i dag
- Motivering: Precisera sensorvärdet i solväxelriktarintegrationen.

### `component::yolink::entity::sensor::power_failure_alarm_mute::name`
- Engelska: Power failure alarm mute
- Före: Strömavbrottslarm tyst
- Efter: Ljudstatus för strömavbrottslarm
- Motivering: Gör enhetens ljudstatus tydlig; målstatusarna anger om ljudet är av eller på.

### `component::yolink::entity::sensor::power_failure_alarm_volume::name`
- Engelska: Power failure alarm volume
- Före: Strömavbrottslarm volym
- Efter: Ljudvolym för strömavbrottslarm
- Motivering: Gör det tydligt att värdet anger larmljudets volym.

## Granskade nycklar utan ändring

- `component::zwave_js::services::set_config_parameter::fields::bitmask::name` — `Bitmask` → `Bitmask`
- `component::zwave_js::services::set_config_parameter::fields::endpoint::description` — `The configuration parameter's endpoint.` → `Konfigurationsparameterns slutpunkt.`
- `component::zwave_js::services::set_config_parameter::fields::endpoint::name` — `Endpoint` → `Slutpunkt`
- `component::zwave_js::services::set_config_parameter::fields::parameter::name` — `Parameter` → `Parameter`
- `component::zwave_js::services::set_config_parameter::fields::value::name` — `Value` → `Värde`
- `component::zwave_js::services::set_lock_usercode::description` — `Sets a user code on a lock.` → `Ställer in en användarkod på ett lås.`
- `component::zwave_js::services::set_lock_usercode::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zwave_js::services::set_lock_usercode::fields::usercode::name` — `Code` → `Kod`
- `component::zwave_js::services::set_value::fields::command_class::name` — `Command class` → `Kommandoklass`
- `component::zwave_js::services::set_value::fields::endpoint::description` — `The endpoint for the value.` → `Slutpunkten för värdet.`
- `component::zwave_js::services::set_value::fields::endpoint::name` — `Endpoint` → `Slutpunkt`
- `component::zwave_js::services::set_value::fields::options::name` — `Options` → `Alternativ`
- `component::zwave_js::services::set_value::fields::property::name` — `Property` → `Egenskap`
- `component::zwave_js::services::set_value::fields::property_key::name` — `Property key` → `Egenskapsnyckel`
- `component::zwave_js::services::set_value::fields::value::description` — `The new value to set.` → `Det nya värdet som ska anges.`
- `component::zwave_js::services::set_value::fields::value::name` — `Value` → `Värde`
- `component::zwave_js::services::set_value::fields::wait_for_result::name` — `Wait for result` → `Vänta på resultat`
- `component::zwave_js::services::set_value::name` — `Set a value` → `Ställ in ett värde`
- `component::ezviz::entity::image::last_motion_image::name` — `Last motion image` → `Senaste rörelsebilden`
- `component::imap::options::step::init::data::enable_push` — `Enable Push-IMAP if the server supports it. Turn off if Push-IMAP updates are unreliable.` → `Aktivera Push-IMAP om servern stöder det. Inaktivera detta om Push-IMAP-uppdateringar inte är tillförlitliga.`
- `component::sonos::entity::binary_sensor::microphone::name` — `Microphone` → `Mikrofon`
- `component::sonos::entity::number::audio_delay::name` — `Audio delay` → `Ljudfördröjning`
- `component::sonos::entity::number::balance::name` — `Balance` → `Balans`
- `component::sonos::entity::number::bass::name` — `Bass` → `Bas`
- `component::sonos::entity::number::music_surround_level::name` — `Music surround level` → `Surroundnivå för musik`
- `component::sonos::entity::number::surround_level::name` — `Surround level` → `Surroundnivå`
- `component::sonos::entity::number::treble::name` — `Treble` → `Diskant`
- `component::sonos::entity::switch::cross_fade::name` — `Crossfade` → `Övertoning`
- `component::sonos::entity::switch::night_mode::name` — `Night sound` → `Nattljud`
- `component::sonos::entity::switch::status_light::name` — `Status light` → `Statuslampa`
- `component::google_assistant::entity::button::sync_devices::name` — `Synchronize devices` → `Synkronisera enheter`
- `component::tractive::entity::sensor::minutes_day_sleep::name` — `Day sleep` → `Sömn under dagen`
- `component::tractive::entity::sensor::minutes_night_sleep::name` — `Night sleep` → `Sömn under natten`
- `component::gardena_bluetooth::entity::sensor::activation_reason::name` — `Activation reason` → `Orsak till aktivering`
- `component::gardena_bluetooth::entity::sensor::remaining_open_timestamp::name` — `Valve closing` → `Ventilstängning`
- `component::esphome::entity::climate::climate::state_attributes::fan_mode::state::quiet` — `Quiet` → `Tyst`
- `component::mutesync::entity::binary_sensor::in_meeting::name` — `In meeting` → `I möte`
- `component::mutesync::entity::binary_sensor::muted::name` — `Muted` → `Ljud av`
- `component::philips_js::entity::light::ambilight::name` — `Ambilight` → `Ambilight`
- `component::philips_js::entity::remote::remote::name` — `Remote` → `Fjärrkontroll`
- `component::philips_js::entity::switch::ambilight_hue::name` — `Ambilight + Hue` → `Ambilight + Hue`
- `component::philips_js::entity::switch::screen_state::name` — `Screen state` → `Skärmens tillstånd`
- `component::radiotherm::entity::switch::hold::name` — `Hold` → `Håll`
- `component::motioneye::entity::sensor::actions::name` — `Actions` → `Åtgärder`
- `component::motioneye::entity::switch::motion_detection::name` — `Motion detection` → `Rörelsedetektering`
- `component::motioneye::entity::switch::movies::name` — `Movies` → `Filmer`
- `component::motioneye::entity::switch::still_images::name` — `Still images` → `Stillbilder`
- `component::motioneye::entity::switch::text_overlay::name` — `Text overlay` → `Textöverlägg`
- `component::motioneye::entity::switch::upload_enabled::name` — `Upload enabled` → `Uppladdning aktiverad`
- `component::motioneye::entity::switch::video_streaming::name` — `Video streaming` → `Videoströmning`
- `component::twentemilieu::entity::sensor::christmas_tree_pickup::name` — `Christmas tree pickup` → `Upphämtning av julgran`
- `component::twentemilieu::entity::sensor::organic_waste_pickup::name` — `Organic waste pickup` → `Hämtning av organiskt avfall`
- `component::twentemilieu::entity::sensor::packages_waste_pickup::name` — `Packages waste pickup` → `Hämtning av förpackningsavfall`
- `component::twentemilieu::entity::sensor::paper_waste_pickup::name` — `Paper waste pickup` → `Hämtning av pappersavfall`
- `component::vesync::entity::sensor::air_quality::name` — `Air quality` → `Luftkvalitet`
- `component::vesync::entity::sensor::current_power::name` — `Current power` → `Aktuell effekt`
- `component::vesync::entity::sensor::current_voltage::name` — `Current voltage` → `Aktuell spänning`
- `component::vesync::entity::sensor::energy_month::name` — `Energy use monthly` → `Elförbrukning månadsvis`
- `component::vesync::entity::sensor::energy_today::name` — `Energy use today` → `Elförbrukning i dag`
- `component::vesync::entity::sensor::energy_week::name` — `Energy use weekly` → `Elförbrukning veckovis`
- `component::vesync::entity::sensor::energy_year::name` — `Energy use yearly` → `Elförbrukning årsvis`
- `component::vesync::entity::sensor::filter_life::name` — `Filter lifetime` → `Filtrets livslängd`
- `component::gardena_bluetooth::entity::binary_sensor::valve_connected_state::name` — `Valve connection` → `Ventilanslutning`
- `component::transmission::entity::sensor::active_torrents::name` — `Active torrents` → `Aktiva torrenter`
- `component::transmission::entity::sensor::completed_torrents::name` — `Completed torrents` → `Slutförda torrents`
- `component::transmission::entity::sensor::download_speed::name` — `Download speed` → `Nedladdningshastighet`
- `component::transmission::entity::sensor::paused_torrents::name` — `Paused torrents` → `Pausade torrents`
- `component::transmission::entity::sensor::started_torrents::name` — `Started torrents` → `Startade torrents`
- `component::transmission::entity::sensor::total_torrents::name` — `Total torrents` → `Totalt antal torrents`
- `component::transmission::entity::sensor::transmission_status::name` — `Status` → `Status`
- `component::transmission::entity::sensor::upload_speed::name` — `Upload speed` → `Uppladdningshastighet`
- `component::version::title` — `Version` → `Version`
- `component::yalexs_ble::entity::sensor::battery_voltage::name` — `Battery voltage` → `Batterispänning`
- `component::wilight::entity::switch::pause::name` — `Pause` → `Paus`
- `component::wilight::entity::switch::watering::name` — `Watering` → `Bevattning`
- `component::whirlpool::entity::sensor::end_time::name` — `End time` → `Sluttid`
- `component::whirlpool::entity::sensor::whirlpool_tank::name` — `Detergent level` → `Tvättmedelsnivå`
- `component::yolink::entity::sensor::power_failure_alarm::name` — `Power failure alarm` → `Strömavbrottslarm`
- `component::yolink::entity::sensor::power_failure_alarm::state::alert` — `Alert` → `Varning`
- `component::yolink::entity::sensor::power_failure_alarm::state::normal` — `Normal` → `Normal`
- `component::yolink::entity::sensor::power_failure_alarm::state::off` — `Off` → `Av`
- `component::yolink::entity::sensor::power_failure_alarm_beep::name` — `Power failure alarm beep` → `Larmsignal för strömavbrott`
- `component::yolink::entity::sensor::power_failure_alarm_beep::state::disabled` — `Disabled` → `Inaktiverad`
- `component::yolink::entity::sensor::power_failure_alarm_beep::state::enabled` — `Enabled` → `Aktiverad`
- `component::yolink::entity::sensor::power_failure_alarm_mute::state::muted` — `Muted` → `Ljud av`
- `component::yolink::entity::sensor::power_failure_alarm_mute::state::unmuted` — `Unmuted` → `Ljud på`
- `component::yolink::entity::sensor::power_failure_alarm_volume::state::high` — `High` → `Hög`
- `component::yolink::entity::sensor::power_failure_alarm_volume::state::low` — `Low` → `Låg`
- `component::yolink::entity::sensor::power_failure_alarm_volume::state::medium` — `Medium` → `Medel`
- `component::yolink::entity::switch::plug_1::name` — `Plug 1` → `Kontakt 1`
- `component::yolink::entity::switch::plug_2::name` — `Plug 2` → `Kontakt 2`

## Historiska rader utan aktiv Core-källväg

- `component::forecast_solar::config::step::user::data::modules_power` — `Total Watt peak power of your solar modules` → `Total maxeffekt (Watt) på dina solpaneler` (redan rapporterad historisk Lokalise-rad)
- `component::tractive::entity::sensor::calories::name` — `Calories burned` → `Förbrända kalorier` (redan rapporterad historisk Lokalise-rad)
- `component::whirlpool::entity::sensor::whirlpool_machine::name` — `State` → `Tillstånd` (redan rapporterad historisk Lokalise-rad)

## Verktyg och uppföljning

`svlang skrivregler` rapporterade inga fel; de ändrade texterna fick i genomsnitt 10,0/10 i naturlighetskontrollen. Hunspell-SV kompletterades med `Loudness-korrigering` och `Pekkontroller` (commit `d53efa5`). Regressionsordlistan är ren i båda lexikonen (0 saknade ord); kvarvarande stavningsflaggor är identifierarna `WD`, `docs` och `value`, inte svenska ord.

### Källkontroll för Sonos-termer

Sonos dokumenterar Loudness som kompensation som förstärker vissa frekvenser vid låg lyssningsvolym, inte som ljudnivån: [Sonos support om EQ och Loudness](https://support.sonos.com/en-gb/article/adjusting-eq-bass-treble-balance-and-loudness). Night Sound och Speech Enhancement är också funktionsnamn i Sonos gränssnitt; se [Sonos support](https://support.sonos.com/en/article/list-of-voice-requests-for-sonos-voice-control).

## TMX och fortsättning

TMX-validering godkändes med 55 682 poster (+118 nya, 2 ersatta/återverifierade). Kanonisk TMX före batchen: 55 564 poster, SHA-256 `60269bece1b25eac8feeb17d53efdcb84c58e66c0f6ea8a48099ddaf7067a3cf`. Nästa position: **15998**. `is_reviewed` går inte att sätta via Lokalise-API:t (HTTP 403 i tidigare försök); textvärdena är ändå sparade och GET-lästa tillbaka. Granskningen fortsätter.
