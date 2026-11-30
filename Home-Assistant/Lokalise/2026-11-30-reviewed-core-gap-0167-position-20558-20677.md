# Home Assistant Core – radgranskning position 20558–20677

Batch 167: 120 poster mot HA Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Resultat

- 94 aktuella källmatchningar och 24 referensanvändningar granskades; alla 24 referenskanter matchar sina mål.
- 2 nycklar saknar direkt aktuell Core-källväg; båda fanns redan i tidigare rapporter och dokumenteras för uppföljning.
- 33 ändringar sparade i Lokalise och verifierade med API-återläsning.
- Aktiva tomma mål: 0; platshållarmismatchar: 0; pluralformer: 0.
- `svlang` skrivregler: inga fynd. Hunspell: 20/20 tester passerade; Lutron-, YoLink-, Life360-, Roborock-, SpeakerHub- och containertermer lades till.
- TMX uppdateras med alla 118 aktuella käll- och referensposter; svenska mål skrivs över med de verifierade Lokalise-värdena.

- `is_reviewed`-flaggan är inte satt via API; behörighetsfelet HTTP 403 kvarstår.

## Ändringsförslag per fullständig nyckel

| Lokalise-position | Fullständig nyckel | English | Befintlig svenska | Förslag | Motivering |
|---:|---|---|---|---|---|
| 20559 | `component::ecovacs::exceptions::vacuum_send_command_params_dict::message` | Params must be a dictionary and not a list | Params måste vara en dictionary istället för lista | Parametrarna måste anges som en ordlista, inte som en lista. | Översätter dictionary och rättar den felaktiga konstruktionen istället för lista. |
| 20562 | `component::flexit_bacnet::entity::sensor::electric_heater_power::name` | Electric heater power | Effekt från elektrisk värmare | Den elektriska värmarens effekt | Gör sensorbenämningen idiomatisk. |
| 20567 | `component::flexit_bacnet::entity::sensor::fireplace_ventilation_remaining_duration::name` | Fireplace ventilation remaining duration | Eldstadsventilation återstående varaktighet | Återstående ventilationstid för eldstaden | Rättar den engelskpåverkade ordföljden. |
| 20568 | `component::flexit_bacnet::entity::sensor::heat_exchanger_efficiency::name` | Heat exchanger efficiency | Värmeväxlarens effektivitet | Värmeväxlarens verkningsgrad | Använder etablerad term för heat exchanger efficiency. |
| 20570 | `component::flexit_bacnet::entity::sensor::outside_air_temperature::name` | Outside air temperature | Utetemperatur | Uteluftstemperatur | Skiljer outside air från frånluft och avluft. |
| 20571 | `component::flexit_bacnet::entity::sensor::rapid_ventilation_remaining_duration::name` | Rapid ventilation remaining duration | Snabb ventilation återstående varaktighet | Återstående tid för snabbventilation | Rättar den engelskpåverkade ordföljden. |
| 20576 | `component::flexit_bacnet::entity::binary_sensor::air_filter_polluted::name` | Air filter polluted | Luftfilter förorenat | Luftfiltret är smutsigt | Gör statusetiketten fullständig och naturlig. |
| 20580 | `component::wled::entity::number::segment_intensity::name` | Segment {segment} intensity | Segment {segment} intensitet | Intensitet för segment {segment} | Gör den dynamiska etiketten naturlig och bevarar platshållaren. |
| 20581 | `component::wled::entity::number::segment_speed::name` | Segment {segment} speed | Segment {segment} hastighet | Hastighet för segment {segment} | Gör den dynamiska etiketten naturlig och bevarar platshållaren. |
| 20584 | `component::wled::entity::select::segment_color_palette::name` | Segment {segment} color palette | Segment {segment} färgpalett | Färgpalett för segment {segment} | Gör den dynamiska etiketten naturlig och bevarar platshållaren. |
| 20585 | `component::wled::entity::switch::reverse::name` | Reverse | Omvänt | Omvänd riktning | Förtydligar switchens funktion. |
| 20586 | `component::wled::entity::switch::segment_reverse::name` | Segment {segment} reverse | Segment {segment} omvänt | Omvänd riktning för segment {segment} | Förtydligar switchens funktion och bevarar platshållaren. |
| 20598 | `component::tplink::config::step::user_auth_confirm::description` | The device requires authentication, please input your TP-Link credentials below. Note that both email and password are case-sensitive. | Enheten kräver autentisering, ange dina TP-Link-uppgifter nedan. Observera att både e-post och lösenord är skiftlägeskänsliga. | Enheten kräver autentisering. Ange dina inloggningsuppgifter för TP-Link nedan. Både e-postadress och lösenord skiljer mellan stora och små bokstäver. | Gör texten tydligare och förklarar skiftlägeskänslighet utan fackjargong. |
| 20606 | `component::bthome::entity::event::dimmer::state_attributes::event_type::state::rotate_left` | Rotate left | Rotera vänster | Rotera åt vänster | Gör riktningsinstruktionen idiomatisk. |
| 20607 | `component::bthome::entity::event::dimmer::state_attributes::event_type::state::rotate_right` | Rotate right | Rotera höger | Rotera åt höger | Gör riktningsinstruktionen idiomatisk. |
| 20609 | `component::technove::config::step::zeroconf_confirm::description` | Do you want to add the TechnoVE Station named `{name}` to Home Assistant? | Vill du lägga till TechnoVE Station med namnet `{name}` till Home Assistant? | Vill du lägga till laddstationen TechnoVE Station med namnet `{name}` i Home Assistant? | Korrigerar ordföljden och använder produktens namn. |
| 20611 | `component::group::issues::device_classes_not_matching::description` | Device classes `{device_classes}` on source entities `{source_entities}` need to be identical for sensor group `{entity_id}`.<br><br>Please correct the device classes on the source entities and reload the group sensor to fix this issue. | Enhetsklasser `{device_classes}` på källentiteterna `{source_entities}` måste vara identiska för sensorgruppen `{entity_id}`.<br><br>Korrigera enhetsklasserna på källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Enhetsklasserna `{device_classes}` för källentiteterna `{source_entities}` måste vara desamma i sensorgruppen `{entity_id}`.<br><br>Korrigera enhetsklasserna för källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Rättar meningsbyggnaden och gör tydligt vilka klasser som måste stämma överens. |
| 20612 | `component::group::issues::device_classes_not_matching::title` | Device classes are not correct | Enhetsklasserna är inte korrekta | Enhetsklasserna stämmer inte överens | Gör rubriken naturlig och specifik. |
| 20613 | `component::group::issues::state_classes_not_matching::description` | State classes `{state_classes}` on source entities `{source_entities}` need to be identical for sensor group `{entity_id}`.<br><br>Please correct the state classes on the source entities and reload the group sensor to fix this issue. | Tillståndsklasserna `{state_classes}` på källentiteterna `{source_entities}` måste vara identiska för sensorgruppen `{entity_id}`. <br> <br>Korrigera tillståndsklasserna på källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Tillståndsklasserna `{state_classes}` för källentiteterna `{source_entities}` måste vara desamma i sensorgruppen `{entity_id}`.<br><br>Korrigera tillståndsklasserna för källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Rättar meningsbyggnaden och gör tydligt vilka klasser som måste stämma överens. |
| 20614 | `component::group::issues::state_classes_not_matching::title` | State classes are not correct | Tillståndsklasser är inte korrekta | Tillståndsklasserna stämmer inte överens | Gör rubriken naturlig och specifik. |
| 20615 | `component::group::issues::uoms_not_matching_device_class::description` | Units of measurement `{uoms}` of input sensors `{source_entities}` are not compatible and can't be converted with the device class `{device_class}` of sensor group `{entity_id}`.<br><br>Please correct the unit of measurement on the source entities and reload the group sensor to fix this issue. | Måttenheten `{uoms}` för ingångssensorerna `{source_entities}` är inte kompatibla och kan inte konverteras med enhetsklassen `{device_class}` för sensorgruppen `{entity_id}`.<br><br>Korrigera måttenheten på källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Måttenheterna `{uoms}` för källsensorerna `{source_entities}` är inkompatibla och kan inte konverteras med enhetsklassen `{device_class}` för sensorgruppen `{entity_id}`.<br><br>Korrigera måttenheterna för källentiteterna och ladda om gruppsensorn för att åtgärda problemet. | Rättar kongruensen och tydliggör att måttenheterna inte kan konverteras inom gruppens enhetsklass. |
| 20616 | `component::group::issues::uoms_not_matching_device_class::title` | Units of measurement are not correct | Måttenheterna är inte korrekta | Måttenheterna stämmer inte överens | Gör rubriken idiomatisk. |
| 20617 | `component::group::issues::uoms_not_matching_no_device_class::description` | Units of measurement `{uoms}` of input sensors `{source_entities}` are not compatible when not using a device class on sensor group `{entity_id}`.<br><br>Please correct the unit of measurement on the source entities or set a proper device class on the sensor group and reload the group sensor to fix this issue. | Måttenheterna `{uoms}` för ingångssensorerna `{source_entities}` är inte kompatibla om man inte använder en enhetsklass på sensorgruppen `{entity_id}`.<br><br>Korrigera måttenheten på källentiteterna eller ställ in en korrekt enhetsklass på sensorgruppen och ladda om gruppsensorn för att åtgärda problemet. | Måttenheterna `{uoms}` för källsensorerna `{source_entities}` är inte kompatibla när sensorgruppen `{entity_id}` saknar enhetsklass.<br><br>Korrigera måttenheterna för källentiteterna eller ange en lämplig enhetsklass för sensorgruppen och ladda sedan om gruppsensorn. | Rättar ordföljden och förtydligar villkoret som gör enheterna inkompatibla. |
| 20618 | `component::group::issues::uoms_not_matching_no_device_class::title` | Units of measurement are not correct | Måttenheterna är inte korrekta | Måttenheterna stämmer inte överens | Gör rubriken idiomatisk. |
| 20623 | `component::justnimbus::entity::sensor::water_saved::name` | Total saved | Totalt sparat | Totalt sparad vattenmängd | Preciserar vad som har sparats enligt sensorns vattenvärde. |
| 20624 | `component::justnimbus::entity::sensor::water_used::name` | Total use | Totalt använt | Total vattenförbrukning | Preciserar vad som har förbrukats enligt sensorns vattenvärde. |
| 20626 | `component::proximity::entity::sensor::dir_of_travel::name` | {tracked_entity} direction of travel | {tracked_entity} färdriktning | Färdriktning för {tracked_entity} | Rättar ordföljden och bevarar platshållaren. |
| 20627 | `component::proximity::entity::sensor::dir_of_travel::state::arrived` | Arrived | Anlände | Framme | Använder en kort svensk statusform. |
| 20628 | `component::proximity::entity::sensor::dir_of_travel::state::away_from` | Away from | Bort från | På väg bort från | Gör riktningsstatusen fullständig. |
| 20629 | `component::proximity::entity::sensor::dir_of_travel::state::stationary` | Stationary | Stilla | Stillastående | Använder en naturlig statusetikett. |
| 20633 | `component::time_date::config::error::timezone_not_exist` | Timezone is not set in Home Assistant configuration | Tidszon är inte inställd i Home Assistant-konfigurationen | En tidszon har inte angetts i Home Assistant-konfigurationen. | Rättar den engelskpåverkade passiva formuleringen. |
| 20654 | `component::zha::entity::number::presence_detection_timeout::name` | Presence detection timeout | Timeout för närvarodetektering | Tidsgräns för närvarodetektering | Använder svensk term i stället för det engelska "timeout". |
| 20560 | `component::ecovacs::exceptions::vacuum_send_command_params_required::message` | Params are required for the command: {command} | Params krävs för kommandot: {command} | Parametrar krävs för kommandot: {command} | Översätter params och bevarar kommandoplatshållaren. |

## Samtliga kontrollerade poster

| Position | Fullständig nyckel | Källkontroll | Status |
|---:|---|---|---|
| 20558 | `component::ecovacs::entity::vacuum::vacuum::state_attributes::rooms::name` | aktuell källtext matchar | oförändrad |
| 20559 | `component::ecovacs::exceptions::vacuum_send_command_params_dict::message` | aktuell källtext matchar | ändrad |
| 20560 | `component::ecovacs::exceptions::vacuum_send_command_params_required::message` | aktuell källtext matchar | ändrad |
| 20561 | `component::flexit_bacnet::entity::sensor::air_filter_operating_time::name` | aktuell källtext matchar | oförändrad |
| 20562 | `component::flexit_bacnet::entity::sensor::electric_heater_power::name` | aktuell källtext matchar | ändrad |
| 20563 | `component::flexit_bacnet::entity::sensor::exhaust_air_fan_control_signal::name` | aktuell källtext matchar | oförändrad |
| 20564 | `component::flexit_bacnet::entity::sensor::exhaust_air_fan_rpm::name` | aktuell källtext matchar | oförändrad |
| 20565 | `component::flexit_bacnet::entity::sensor::exhaust_air_temperature::name` | aktuell källtext matchar | oförändrad |
| 20566 | `component::flexit_bacnet::entity::sensor::extract_air_temperature::name` | aktuell källtext matchar | oförändrad |
| 20567 | `component::flexit_bacnet::entity::sensor::fireplace_ventilation_remaining_duration::name` | aktuell källtext matchar | ändrad |
| 20568 | `component::flexit_bacnet::entity::sensor::heat_exchanger_efficiency::name` | aktuell källtext matchar | ändrad |
| 20569 | `component::flexit_bacnet::entity::sensor::heat_exchanger_speed::name` | aktuell källtext matchar | oförändrad |
| 20570 | `component::flexit_bacnet::entity::sensor::outside_air_temperature::name` | aktuell källtext matchar | ändrad |
| 20571 | `component::flexit_bacnet::entity::sensor::rapid_ventilation_remaining_duration::name` | aktuell källtext matchar | ändrad |
| 20572 | `component::flexit_bacnet::entity::sensor::room_temperature::name` | aktuell källtext matchar | oförändrad |
| 20573 | `component::flexit_bacnet::entity::sensor::supply_air_fan_control_signal::name` | aktuell källtext matchar | oförändrad |
| 20574 | `component::flexit_bacnet::entity::sensor::supply_air_fan_rpm::name` | aktuell källtext matchar | oförändrad |
| 20575 | `component::flexit_bacnet::entity::sensor::supply_air_temperature::name` | aktuell källtext matchar | oförändrad |
| 20576 | `component::flexit_bacnet::entity::binary_sensor::air_filter_polluted::name` | aktuell källtext matchar | ändrad |
| 20577 | `component::wled::entity::binary_sensor::firmware::name` | aktuell källtext matchar | oförändrad |
| 20578 | `component::wled::entity::light::segment::name` | aktuell källtext matchar | oförändrad |
| 20579 | `component::wled::entity::number::intensity::name` | aktuell källtext matchar | oförändrad |
| 20580 | `component::wled::entity::number::segment_intensity::name` | aktuell källtext matchar | ändrad |
| 20581 | `component::wled::entity::number::segment_speed::name` | aktuell källtext matchar | ändrad |
| 20582 | `component::wled::entity::number::speed::name` | aktuell källtext matchar | oförändrad |
| 20583 | `component::wled::entity::select::color_palette::name` | aktuell källtext matchar | oförändrad |
| 20584 | `component::wled::entity::select::segment_color_palette::name` | aktuell källtext matchar | ändrad |
| 20585 | `component::wled::entity::switch::reverse::name` | aktuell källtext matchar | ändrad |
| 20586 | `component::wled::entity::switch::segment_reverse::name` | aktuell källtext matchar | ändrad |
| 20587 | `component::tplink::config::abort::reauth_successful` | saknar källväg; tidigare rapporterad | oförändrad |
| 20588 | `component::tplink::config::step::discovery_auth_confirm::data::password` | referensmål verifierat | oförändrad |
| 20589 | `component::tplink::config::step::discovery_auth_confirm::data::username` | referensmål verifierat | oförändrad |
| 20590 | `component::tplink::config::step::discovery_auth_confirm::description` | referensmål verifierat | oförändrad |
| 20591 | `component::tplink::config::step::discovery_auth_confirm::title` | aktuell källtext matchar | oförändrad |
| 20592 | `component::tplink::config::step::reauth_confirm::data::password` | referensmål verifierat | oförändrad |
| 20593 | `component::tplink::config::step::reauth_confirm::data::username` | referensmål verifierat | oförändrad |
| 20594 | `component::tplink::config::step::reauth_confirm::description` | referensmål verifierat | oförändrad |
| 20595 | `component::tplink::config::step::reauth_confirm::title` | referensmål verifierat | oförändrad |
| 20596 | `component::tplink::config::step::user_auth_confirm::data::password` | referensmål verifierat | oförändrad |
| 20597 | `component::tplink::config::step::user_auth_confirm::data::username` | referensmål verifierat | oförändrad |
| 20598 | `component::tplink::config::step::user_auth_confirm::description` | aktuell källtext matchar | ändrad |
| 20599 | `component::tplink::config::step::user_auth_confirm::title` | aktuell källtext matchar | oförändrad |
| 20600 | `component::bthome::entity::event::button::state_attributes::event_type::state::double_press` | aktuell källtext matchar | oförändrad |
| 20601 | `component::bthome::entity::event::button::state_attributes::event_type::state::long_double_press` | aktuell källtext matchar | oförändrad |
| 20602 | `component::bthome::entity::event::button::state_attributes::event_type::state::long_press` | aktuell källtext matchar | oförändrad |
| 20603 | `component::bthome::entity::event::button::state_attributes::event_type::state::long_triple_press` | aktuell källtext matchar | oförändrad |
| 20604 | `component::bthome::entity::event::button::state_attributes::event_type::state::press` | aktuell källtext matchar | oförändrad |
| 20605 | `component::bthome::entity::event::button::state_attributes::event_type::state::triple_press` | aktuell källtext matchar | oförändrad |
| 20606 | `component::bthome::entity::event::dimmer::state_attributes::event_type::state::rotate_left` | aktuell källtext matchar | ändrad |
| 20607 | `component::bthome::entity::event::dimmer::state_attributes::event_type::state::rotate_right` | aktuell källtext matchar | ändrad |
| 20608 | `component::tessie::entity::sensor::charge_state_minutes_to_full_charge::name` | aktuell källtext matchar | oförändrad |
| 20609 | `component::technove::config::step::zeroconf_confirm::description` | aktuell källtext matchar | ändrad |
| 20610 | `component::technove::config::step::zeroconf_confirm::title` | aktuell källtext matchar | oförändrad |
| 20611 | `component::group::issues::device_classes_not_matching::description` | aktuell källtext matchar | ändrad |
| 20612 | `component::group::issues::device_classes_not_matching::title` | aktuell källtext matchar | ändrad |
| 20613 | `component::group::issues::state_classes_not_matching::description` | aktuell källtext matchar | ändrad |
| 20614 | `component::group::issues::state_classes_not_matching::title` | aktuell källtext matchar | ändrad |
| 20615 | `component::group::issues::uoms_not_matching_device_class::description` | aktuell källtext matchar | ändrad |
| 20616 | `component::group::issues::uoms_not_matching_device_class::title` | aktuell källtext matchar | ändrad |
| 20617 | `component::group::issues::uoms_not_matching_no_device_class::description` | aktuell källtext matchar | ändrad |
| 20618 | `component::group::issues::uoms_not_matching_no_device_class::title` | aktuell källtext matchar | ändrad |
| 20619 | `component::justnimbus::config::abort::reauth_successful` | saknar källväg; tidigare rapporterad | oförändrad |
| 20620 | `component::justnimbus::config::step::user::data::zip_code` | aktuell källtext matchar | oförändrad |
| 20621 | `component::justnimbus::entity::sensor::pump_type::name` | aktuell källtext matchar | oförändrad |
| 20622 | `component::justnimbus::entity::sensor::reservoir_capacity::name` | aktuell källtext matchar | oförändrad |
| 20623 | `component::justnimbus::entity::sensor::water_saved::name` | aktuell källtext matchar | ändrad |
| 20624 | `component::justnimbus::entity::sensor::water_used::name` | aktuell källtext matchar | ändrad |
| 20625 | `component::analytics_insights::config::step::user::data::tracked_integrations` | aktuell källtext matchar | oförändrad |
| 20626 | `component::proximity::entity::sensor::dir_of_travel::name` | aktuell källtext matchar | ändrad |
| 20627 | `component::proximity::entity::sensor::dir_of_travel::state::arrived` | aktuell källtext matchar | ändrad |
| 20628 | `component::proximity::entity::sensor::dir_of_travel::state::away_from` | aktuell källtext matchar | ändrad |
| 20629 | `component::proximity::entity::sensor::dir_of_travel::state::stationary` | aktuell källtext matchar | ändrad |
| 20630 | `component::proximity::entity::sensor::dir_of_travel::state::towards` | aktuell källtext matchar | oförändrad |
| 20631 | `component::proximity::entity::sensor::nearest::name` | aktuell källtext matchar | oförändrad |
| 20632 | `component::time_date::config::abort::already_configured` | aktuell källtext matchar | oförändrad |
| 20633 | `component::time_date::config::error::timezone_not_exist` | aktuell källtext matchar | ändrad |
| 20634 | `component::time_date::config::step::user::data::display_options` | aktuell källtext matchar | oförändrad |
| 20635 | `component::time_date::config::step::user::description` | aktuell källtext matchar | oförändrad |
| 20636 | `component::time_date::entity::sensor::beat::name` | referensmål verifierat | oförändrad |
| 20637 | `component::time_date::entity::sensor::date::name` | referensmål verifierat | oförändrad |
| 20638 | `component::time_date::entity::sensor::date_time::name` | referensmål verifierat | oförändrad |
| 20639 | `component::time_date::entity::sensor::date_time_iso::name` | referensmål verifierat | oförändrad |
| 20640 | `component::time_date::entity::sensor::date_time_utc::name` | referensmål verifierat | oförändrad |
| 20641 | `component::time_date::entity::sensor::time::name` | referensmål verifierat | oförändrad |
| 20642 | `component::time_date::entity::sensor::time_date::name` | referensmål verifierat | oförändrad |
| 20643 | `component::time_date::entity::sensor::time_utc::name` | referensmål verifierat | oförändrad |
| 20644 | `component::time_date::options::step::init::data::display_options` | referensmål verifierat | oförändrad |
| 20645 | `component::time_date::selector::display_options::options::beat` | aktuell källtext matchar | oförändrad |
| 20646 | `component::time_date::selector::display_options::options::date` | aktuell källtext matchar | oförändrad |
| 20647 | `component::time_date::selector::display_options::options::date_time` | aktuell källtext matchar | oförändrad |
| 20648 | `component::time_date::selector::display_options::options::date_time_iso` | aktuell källtext matchar | oförändrad |
| 20649 | `component::time_date::selector::display_options::options::date_time_utc` | aktuell källtext matchar | oförändrad |
| 20650 | `component::time_date::selector::display_options::options::time` | aktuell källtext matchar | oförändrad |
| 20651 | `component::time_date::selector::display_options::options::time_date` | aktuell källtext matchar | oförändrad |
| 20652 | `component::time_date::selector::display_options::options::time_utc` | aktuell källtext matchar | oförändrad |
| 20653 | `component::time_date::title` | aktuell källtext matchar | oförändrad |
| 20654 | `component::zha::entity::number::presence_detection_timeout::name` | aktuell källtext matchar | ändrad |
| 20655 | `component::zha::entity::select::detection_sensitivity::name` | aktuell källtext matchar | oförändrad |
| 20656 | `component::zha::entity::sensor::last_illumination_state::name` | aktuell källtext matchar | oförändrad |
| 20657 | `component::airtouch5::config::abort::already_configured` | referensmål verifierat | oförändrad |
| 20658 | `component::airtouch5::config::error::cannot_connect` | referensmål verifierat | oförändrad |
| 20659 | `component::airtouch5::config::error::unknown` | referensmål verifierat | oförändrad |
| 20660 | `component::airtouch5::config::step::user::data::host` | referensmål verifierat | oförändrad |
| 20661 | `component::airtouch5::entity::climate::airtouch5::state_attributes::fan_mode::state::intelligent_auto` | aktuell källtext matchar | oförändrad |
| 20662 | `component::airtouch5::entity::climate::airtouch5::state_attributes::fan_mode::state::turbo` | aktuell källtext matchar | oförändrad |
| 20663 | `component::honeywell::entity::climate::honeywell::state_attributes::preset_mode::state::away` | referensmål verifierat | oförändrad |
| 20664 | `component::honeywell::entity::climate::honeywell::state_attributes::preset_mode::state::hold` | aktuell källtext matchar | oförändrad |
| 20665 | `component::honeywell::entity::climate::honeywell::state_attributes::preset_mode::state::none` | referensmål verifierat | oförändrad |
| 20666 | `component::ecovacs::entity::sensor::error::name` | aktuell källtext matchar | oförändrad |
| 20667 | `component::ecovacs::entity::sensor::error::state_attributes::description::name` | aktuell källtext matchar | oförändrad |
| 20668 | `component::ecovacs::entity::sensor::lifespan_brush::name` | aktuell källtext matchar | oförändrad |
| 20669 | `component::ecovacs::entity::sensor::lifespan_filter::name` | aktuell källtext matchar | oförändrad |
| 20670 | `component::ecovacs::entity::sensor::lifespan_side_brush::name` | aktuell källtext matchar | oförändrad |
| 20671 | `component::ecovacs::entity::sensor::network_ip::name` | aktuell källtext matchar | oförändrad |
| 20672 | `component::ecovacs::entity::sensor::network_rssi::name` | aktuell källtext matchar | oförändrad |
| 20673 | `component::ecovacs::entity::sensor::network_ssid::name` | aktuell källtext matchar | oförändrad |
| 20674 | `component::ecovacs::entity::sensor::stats_area::name` | aktuell källtext matchar | oförändrad |
| 20675 | `component::ecovacs::entity::sensor::stats_time::name` | aktuell källtext matchar | oförändrad |
| 20676 | `component::ecovacs::entity::sensor::total_stats_area::name` | aktuell källtext matchar | oförändrad |
| 20677 | `component::ecovacs::entity::sensor::total_stats_cleanings::name` | aktuell källtext matchar | oförändrad |

## Källvägsuppföljning

| Position | Fullständig nyckel | English |
|---:|---|---|
| 20587 | `component::tplink::config::abort::reauth_successful` | Re-authentication was successful |
| 20619 | `component::justnimbus::config::abort::reauth_successful` | Re-authentication was successful |

Nästa granskning: position 20678. Core-omfattningen är fortsatt pågående.
