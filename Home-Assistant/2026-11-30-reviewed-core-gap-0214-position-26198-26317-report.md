# Home Assistant Core – granskning 26 198–26 317

Granskningen gjordes 2026-11-30 mot Home Assistant Core-revision `45570187c1096169efe67aad1dcf0890aef6f935`, Lokalise-projekt `130246255a974bd3b5e8a1.51616605` och indexversionen med 77 854 nycklar. Tidigare rapporter kontrollerades före beslut.

## Resultat

- 120 positioner granskade: 89 direkta källmatchningar, 15 referensnycklar och 16 historiska nycklar utan aktuell källväg.
- 87 direkta rader saknade tidigare granskningsspår; de två övriga direkta raderna fanns redan dokumenterade.
- 36 direkta översättningar korrigerades och lästes tillbaka från Lokalise API; 51 nya direkta rader granskades utan ändring.
- Alla 15 referenser kontrollerades live mot 14 målägare; engelska och svenska måltexter matchar.
- 16 historiska rader fanns redan i tidigare rapporter. Tre grupper har 12 live-verifierade exakta engelsk/svenska motsvarighetspar. 13 av de 16 saknar verifierad aktuell motsvarighet och kräver uppföljning.
- Tomma svenska mål: 0. Pluralposter: 0. Platshållaravvikelser: 0. Källmismatchar: 0.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd. Hunspell flaggade endast `name` och `phase` ur platshållaren `{phase_name}`; inga översatta ord flaggades.
- Lokalise-kontots `review`-behörighet är 0 enligt den redan verifierade kontostatusen; strängtexter sparas, men Reviewed-flaggan kan inte sättas med den behörigheten.

## Ändringar

| Position | Fullständig nyckel | Befintlig text | Sparad svensk text | Skäl |
|---:|---|---|---|---|
| 26198 | `component::xiaomi_miio::entity::sensor::filter_left_time::name` | Återstående filterlivslängd | Återstående filtertid | Skiljer den tidsbaserade återstående filtertiden från det separata måttet för filterlivslängd. |
| 26201 | `component::xiaomi_miio::entity::sensor::last_clean_end::name` | Senaste slut för städning | Senaste städningens sluttid | Gör det tydligt att sensorn visar sluttid. |
| 26202 | `component::xiaomi_miio::entity::sensor::last_clean_start::name` | Senaste start för städning | Senaste städningens starttid | Gör det tydligt att sensorn visar starttid. |
| 26207 | `component::xiaomi_miio::entity::sensor::purify_volume::name` | Rengöringsvolym | Renad luftvolym | Sensorn avser volymen luft som luftrenaren har renat, inte rengöringsmedel eller rengöringsvolym. |
| 26208 | `component::xiaomi_miio::entity::sensor::sensor_dirty_left::name` | Sensorer smuts återstående | Tid kvar till sensorrengöring | Återger att måttet gäller återstående tid innan sensorer behöver rengöras. |
| 26210 | `component::xiaomi_miio::entity::sensor::total_area::name` | Städat område totalt | Total städyta | Idiomatisk svensk benämning på den sammanlagda yta som har städats. |
| 26211 | `component::xiaomi_miio::entity::sensor::total_duration::name` | Total varaktighet | Total städtid | Anpassar varaktigheten till robotdammsugarens sammanlagda städtid. |
| 26212 | `component::xiaomi_miio::entity::sensor::tvoc::name` | TVOC (kemikaliesensor) | TVOC | Tar bort en förklarande parentes som saknas i källan och inte hör till entitetsnamnet. |
| 26218 | `component::xiaomi_miio::entity::switch::auto_detect::name` | Auto-detektering | Automatisk detektering | Ersätter den onaturliga blandformen Auto-detektering. |
| 26231 | `component::enphase_envoy::entity::sensor::net_ct_current::name` | Nettoförbrukning CT-ström | Ström i strömtransformatorn för nettoförbrukning | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26232 | `component::enphase_envoy::entity::sensor::net_ct_current_phase::name` | Nettoförbrukning CT-ström {phase_name} | Ström i strömtransformatorn för nettoförbrukning {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26233 | `component::enphase_envoy::entity::sensor::net_ct_powerfactor::name` | Effektfaktor nettoförbrukning CT | Effektfaktor för strömtransformatorn för nettoförbrukning | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26234 | `component::enphase_envoy::entity::sensor::net_ct_powerfactor_phase::name` | Effektfaktor nettoförbrukning CT {phase_name} | Effektfaktor för strömtransformatorn för nettoförbrukning {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26235 | `component::enphase_envoy::entity::sensor::production_ct_current::name` | Produktion CT-ström | Ström i strömtransformatorn för produktion | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26236 | `component::enphase_envoy::entity::sensor::production_ct_current_phase::name` | Produktion CT-ström {phase_name} | Ström i strömtransformatorn för produktion {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26237 | `component::enphase_envoy::entity::sensor::production_ct_frequency::name` | Frekvens produktion CT | Frekvens för strömtransformatorn för produktion | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26238 | `component::enphase_envoy::entity::sensor::production_ct_frequency_phase::name` | Frekvens produktion CT {phase_name} | Frekvens för strömtransformatorn för produktion {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26239 | `component::enphase_envoy::entity::sensor::production_ct_powerfactor::name` | Effektfaktor produktion CT | Effektfaktor för strömtransformatorn för produktion | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26240 | `component::enphase_envoy::entity::sensor::production_ct_powerfactor_phase::name` | Effektfaktor produktion CT {phase_name} | Effektfaktor för strömtransformatorn för produktion {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26241 | `component::enphase_envoy::entity::sensor::production_ct_voltage::name` | Spänning produktion CT | Spänning i strömtransformatorn för produktion | Skriver ut CT som strömtransformator och rättar ordföljden. |
| 26242 | `component::enphase_envoy::entity::sensor::production_ct_voltage_phase::name` | Spänning produktion CT {phase_name} | Spänning i strömtransformatorn för produktion {phase_name} | Skriver ut CT som strömtransformator, rättar ordföljden och bevarar platshållaren. |
| 26243 | `component::enphase_envoy::entity::sensor::storage_ct_current::name` | Lagring CT-ström | Ström i strömtransformatorn för energilagring | Skriver ut CT som strömtransformator och klargör vad som lagras. |
| 26244 | `component::enphase_envoy::entity::sensor::storage_ct_current_phase::name` | Lagring CT-ström {phase_name} | Ström i strömtransformatorn för energilagring {phase_name} | Skriver ut CT som strömtransformator, klargör mätningen och bevarar platshållaren. |
| 26245 | `component::enphase_envoy::entity::sensor::storage_ct_frequency::name` | Frekvens lagring CT | Frekvens för strömtransformatorn för energilagring | Skriver ut CT som strömtransformator och klargör vad som lagras. |
| 26246 | `component::enphase_envoy::entity::sensor::storage_ct_frequency_phase::name` | Frekvens lagring CT {phase_name} | Frekvens för strömtransformatorn för energilagring {phase_name} | Skriver ut CT som strömtransformator, klargör mätningen och bevarar platshållaren. |
| 26247 | `component::enphase_envoy::entity::sensor::storage_ct_powerfactor::name` | Effektfaktor lagring CT | Effektfaktor för strömtransformatorn för energilagring | Skriver ut CT som strömtransformator och klargör vad som lagras. |
| 26248 | `component::enphase_envoy::entity::sensor::storage_ct_powerfactor_phase::name` | Effektfaktor lagring CT {phase_name} | Effektfaktor för strömtransformatorn för energilagring {phase_name} | Skriver ut CT som strömtransformator, klargör mätningen och bevarar platshållaren. |
| 26254 | `component::enphase_envoy::entity::sensor::balanced_net_consumption::name` | Balanserad nettoströmförbrukning | Balanserad nettoeffektförbrukning | Nettoeffektförbrukning är tydligare än den nuvarande sammansättningen med strömförbrukning. |
| 26255 | `component::enphase_envoy::entity::sensor::balanced_net_consumption_phase::name` | Balanserad nettoströmförbrukning {phase_name} | Balanserad nettoeffektförbrukning {phase_name} | Rättar den tekniska termen och bevarar fasplatshållaren. |
| 26256 | `component::enphase_envoy::entity::sensor::lifetime_balanced_net_consumption::name` | Livstid balanserad nettoenergiförbrukning | Total balanserad nettoenergiförbrukning | Återger lifetime som ett ackumulerat totalvärde och rättar ordföljden. |
| 26257 | `component::enphase_envoy::entity::sensor::lifetime_balanced_net_consumption_phase::name` | Livstidsbalanserad nettoenergiförbrukning {phase_name} | Total balanserad nettoenergiförbrukning {phase_name} | Återger lifetime som ett ackumulerat totalvärde, rättar ordföljden och bevarar fasplatshållaren. |
| 26264 | `component::elevenlabs::options::step::voice_settings::data::use_speaker_boost` | Högtalarförstärkning | Ökad röstlikhet | Återger inställningen på idiomatisk svenska utan att antyda att högtalarvolymen förstärks. |
| 26269 | `component::elevenlabs::options::step::voice_settings::data_description::use_speaker_boost` | Använd högtalarförstärkning för att öka likheten mellan det genererade ljudet och den ursprungliga rösten. | Aktivera för att öka likheten mellan det genererade ljudet och ursprungsrösten. | Beskriver den faktiska effekten och undviker den missvisande betydelsen högtalarförstärkning. |
| 26289 | `component::vallox::services::set_profile::fields::duration::description` | Aktiveringens varaktighet, om den utelämnade enheten använder lagrad varaktighet. En varaktighet på 65535 aktiverar profilen utan timeout. Varaktigheten gäller endast för profilerna Boost, Eldstad och Extra. | Aktiveringens varaktighet. Om värdet utelämnas använder enheten den sparade varaktigheten. Värdet 65535 aktiverar profilen utan tidsgräns. Varaktigheten gäller bara profilerna Boost, Eldstad och Extra. | Rättar villkorsmeningen, ersätter engelska timeout med tidsgräns och tydliggör att 65535 är värdet. |
| 26312 | `component::ring::entity::event::intercom_unlock::name` | Intercom lås upp | Porttelefon upplåst | Återger händelsen idiomatiskt och ersätter engelska Intercom. |
| 26315 | `component::roomba::entity::sensor::last_mission::name` | Senaste rengöringens starttid | Senaste uppdragets starttid | Källan avser uppdragets starttid och inte uttryckligen en städning. |

## Referenser

- `component::sensor::entity_component::illuminance::name` → `component::xiaomi_miio::entity::sensor::illuminance::name`: EN/SV överensstämmer live via API.
- `component::xiaomi_miio::entity::number::motor_speed::name` → `component::xiaomi_miio::entity::sensor::motor_speed::name`: EN/SV överensstämmer live via API.
- `component::xiaomi_miio::entity::switch::ionizer::name` → `component::xiaomi_miio::entity::switch::anion::name`: EN/SV överensstämmer live via API.
- `common::config_flow::data::device` → `component::lamarzocco::config::step::bluetooth_selection::data::mac`: EN/SV överensstämmer live via API.
- `component::econet::issues::migrate_aux_heat::title` → `component::econet::issues::migrate_aux_heat::fix_flow::step::confirm::title`: EN/SV överensstämmer live via API.
- `common::state::not_home` → `component::vallox::selector::profile::options::away`: EN/SV överensstämmer live via API.
- `component::vallox::entity::fan::ventilation::state_attributes::preset_mode::state::boost` → `component::vallox::selector::profile::options::boost`: EN/SV överensstämmer live via API.
- `component::vallox::entity::fan::ventilation::state_attributes::preset_mode::state::extra` → `component::vallox::selector::profile::options::extra`: EN/SV överensstämmer live via API.
- `component::vallox::entity::fan::ventilation::state_attributes::preset_mode::state::fireplace` → `component::vallox::selector::profile::options::fireplace`: EN/SV överensstämmer live via API.
- `common::state::home` → `component::vallox::selector::profile::options::home`: EN/SV överensstämmer live via API.
- `common::config_flow::abort::already_configured_device` → `component::mold_indicator::config::abort::already_configured`: EN/SV överensstämmer live via API.
- `common::config_flow::data::name` → `component::mold_indicator::config::step::user::data::name`: EN/SV överensstämmer live via API.
- `common::config_flow::abort::already_configured_device` → `component::mold_indicator::options::abort::already_configured`: EN/SV överensstämmer live via API.
- `component::mold_indicator::config::step::user::data::calibration_factor` → `component::mold_indicator::options::step::init::data::calibration_factor`: EN/SV överensstämmer live via API.
- `component::mold_indicator::config::step::user::data_description::calibration_factor` → `component::mold_indicator::options::step::init::data_description::calibration_factor`: EN/SV överensstämmer live via API.

## Historiska nycklar utan aktuell källväg

- `component::renault::entity::sensor::plug_state::state::plugged_waiting_for_charge`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::lamarzocco::config::abort::reconfigure_successful`: exakt live-motsvarighet(er): `common::config_flow::abort::reconfigure_successful`.
- `component::elevenlabs::options::step::voice_settings::data::optimize_streaming_latency`: exakt live-motsvarighet(er): `component::snapcast::services::set_latency::fields::latency::name`.
- `component::elevenlabs::options::step::voice_settings::data_description::optimize_streaming_latency`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::devolo_home_network::entity::sensor::last_restart::name`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::elkm1::issues::migrate_aux_heat::fix_flow::step::confirm::description`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::elkm1::issues::migrate_aux_heat::fix_flow::step::confirm::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::elkm1::issues::migrate_aux_heat::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::nexia::issues::migrate_aux_heat::fix_flow::step::confirm::description`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::nexia::issues::migrate_aux_heat::fix_flow::step::confirm::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::nexia::issues::migrate_aux_heat::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::opentherm_gw::issues::deprecated_import_from_configuration_yaml::description`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::opentherm_gw::issues::deprecated_import_from_configuration_yaml::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::ring::entity::binary_sensor::motion::name`: exakt live-motsvarighet(er): `component::event::entity_component::motion::name`, `component::doorbird::entity::event::motion::state_attributes::event_type::state::motion`, `component::unifiprotect::entity::event::motion_detection::state_attributes::event_type::state::motion`, `component::ezviz::entity::event::motion::state_attributes::event_type::state::motion`, `component::simplisafe::entity::event::motion::name`, `component::august::entity::event::motion::state_attributes::event_type::state::motion`, `component::rfxtrx::entity::event::command::state_attributes::event_type::state::motion`, `component::binary_sensor::entity_component::motion::name`, `component::motion::title`, `component::yale::entity::event::motion::state_attributes::event_type::state::motion`.
- `component::ring::issues::deprecated_entity::description`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.
- `component::ring::issues::deprecated_entity::title`: kvar för uppföljning; ingen live-verifierad aktuell motsvarighet hittades.

## Osäkra fall och uppföljning

- De historiska nycklarna utan verifierad motsvarighet listas ovan; inga svenska texter har gissats eller ändrats för dem.
- ElevenLabs äldre fält för optimering av streaminglatens har en exakt generisk `Latency`-motsvarighet, men behöver kontrolleras mot aktuell inställningsmodell innan retroaktiv nyckelkoppling.
- Mögelindikatorns “critical point” beror på kalibreringsfaktorn och temperatur-/fuktighetsmodellen. Befintlig svenska behölls eftersom källkoden inte ger grund för en mer specifik term.

## TM och säkerhetskopia

- Manifestet `.ha-uncovered-0214-tmx-manifest.json` innehåller 36 Lokalise-API-lästa EN/SV-par från denna granskning. De ska läggas till eller ersätta felaktiga matchningar i Home Assistant-minnet.
- Fullständiga beslut och spårning finns i `.ha-uncovered-0214-review.json`; API-återläsning i `.ha-uncovered-0214-readback.json`; QA i `.ha-uncovered-0214-svlang.json` och `.ha-uncovered-0214-hunspell.txt`.

Position 26 317 av 77 854 är nu granskad. Nästa position: 26 318. Kvar enligt indexet: 51 537. Granskningen fortsätter.
