# Home Assistant Core – radgranskning position 21398–21517

Datum: 2026-11-30
Core-källrevision: [e43044911650f7fb5e25d9b1a54a701264b8f14f](https://github.com/home-assistant/core/commit/e43044911650f7fb5e25d9b1a54a701264b8f14f)

## Resultat

- 120 Lokalise-rader granskades: 108 direkta källmatchningar, 8 referensrader och 4 historiska källvägsärenden.
- 30 översättningar sparades i Lokalise och verifierades genom API-återläsning; 78 direkta översättningar behölls efter granskning. Åtta referenser matchar sina mål.
- Tomma aktiva mål 0; platshållarmismatchar 0; pluralrader 0; källtextavvikelser 0. Alla fyra rader utan aktuell källväg fanns i tidigare rapporter och ingår inte i TMX.
- `svlang skrivregler`: inga fynd. Hunspell: inga okända ord efter placeholder-rensning; `Elmax` och `KD101` lades till, testsviten 21/21.
- Alla 116 aktuella poster (108 källsträngar och 8 referenser) uppdateras i HA-TM med aktuell källrevision och verifierade Lokalise-mål.
- `is_reviewed`-flaggan är fortsatt blockerad av Lokalise-behörigheten (HTTP 403); textändringarna har ändå sparats och återlästs.

## Ändringsförslag per fullständig nyckel

| Position | Fullständig nyckel | English | Befintlig svenska | Sparad svenska | Motivering |
|---:|---|---|---|---|---|
| 21398 | `component::ping::entity::sensor::round_trip_time_min::name` | Round-trip time minimum | Minsta tur- och returtid | Kortaste tur- och returtid | ”Tur- och returtid” är etablerad svensk datakommunikationsterm för round-trip time; ”kortaste” uttrycker minimum idiomatiskt. |
| 21405 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::alarm_delayed_tamper` | Alarm delayed tamper | Sabotagelarm fördröjt | Fördröjt larm + sabotage | Återger RFXtrx-statusen Alarm Delayed + Tamper tydligt och konsekvent. |
| 21407 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_group_off` | All/group off | Alla/grupp av | Stäng av alla eller gruppen | RFXtrx-kommandot avser antingen alla enheter eller en grupp; den nuvarande snedstrecksöversättningen blir otydlig. |
| 21408 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_group_on` | All/group on | Alla/grupp på | Slå på alla eller gruppen | RFXtrx-kommandot avser antingen alla enheter eller en grupp; den nuvarande snedstrecksöversättningen blir otydlig. |
| 21409 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_off` | All off | Alla av | Stäng av alla | Gör det uttryckliga kommandot All off idiomatiskt. |
| 21410 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_on` | All on | Alla på | Slå på alla | Gör det uttryckliga kommandot All on idiomatiskt. |
| 21416 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::bright` | Bright | Ljus | Öka ljusstyrkan | Bright är ett belysningskommando som ökar ljusstyrkan; ”Ljus” tappar kommandots innebörd. |
| 21417 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::chime` | Chime | Klämta | Dörrsignal | Chime är en ljudsignal från larmsensor/dörrfunktion, inte verbet ”klämta”. |
| 21418 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::dark_detected` | Dark detected | Mörker upptäckt | Mörker har upptäckts | Gör statusfrasen naturlig på svenska. |
| 21419 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::dim` | Dim | Dimma | Minska ljusstyrkan | Dim är ett belysningskommando som sänker ljusstyrkan; ”Dimma” betyder normalt mist/fog på svenska. |
| 21421 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::disarm` | Disarm | Avlarma | Larma av | Etablerad och tydlig svensk term för att avaktivera ett larm. |
| 21425 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::group_off` | Group off | Grupp av | Stäng av gruppen | Återger kommandot som en naturlig svensk uppmaning. |
| 21426 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::group_on` | Group on | Grupp på | Slå på gruppen | Återger kommandot som en naturlig svensk uppmaning. |
| 21438 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_1_off` | Light 1 off | Ljus 1 av | Släck lampa 1 | Återger belysningskommandot naturligt och konsekvent. |
| 21439 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_1_on` | Light 1 on | Ljus 1 på | Tänd lampa 1 | Återger belysningskommandot naturligt och konsekvent. |
| 21440 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_2_off` | Light 2 off | Ljus 2 av | Släck lampa 2 | Återger belysningskommandot naturligt och konsekvent. |
| 21441 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_2_on` | Light 2 on | Ljus 2 på | Tänd lampa 2 | Återger belysningskommandot naturligt och konsekvent. |
| 21442 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_detected` | Light detected | Ljus detekterat | Ljus har upptäckts | Gör statusfrasen naturlig på svenska. |
| 21444 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::motion_tamper` | Motion tamper | Rörelse sabotage | Rörelse + sabotage | Återger RFXtrx-statusen Motion + Tamper och skiljer mellan händelse och sabotage. |
| 21446 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::no_motion_tamper` | No motion tamper | Inget rörelsesabotage | Ingen rörelse + sabotage | Återger RFXtrx-statusen No Motion + Tamper utan det oidiomatiska ”rörelsesabotage”. |
| 21448 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_delayed` | Normal delayed | Normal fördröjd | Fördröjt normaltillstånd | Gör den fördröjda Normal-statusen begriplig. |
| 21449 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_delayed_tamper` | Normal delayed tamper | Normal fördröjd sabotage | Fördröjt normaltillstånd + sabotage | Återger RFXtrx-statusen Normal Delayed + Tamper tydligt. |
| 21450 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_tamper` | Normal tamper | Normal sabotage | Normaltillstånd + sabotage | Återger RFXtrx-statusen Normal + Tamper utan den oidiomatiska ordkombinationen. |
| 21453 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::pairing_kd101` | Pairing KD101 | Para ihop KD101 | Parkoppla KD101 | Enhetens KD101-kommando startar parkoppling; använder etablerat svenskt verb. |
| 21480 | `component::reolink::entity::number::ai_package_delay::name` | AI package delay | AI paket fördröjning | Fördröjning vid AI-detektering av paket | Följer redan granskade Reolink-översättningar för AI-detektering och ersätter den svårtolkade särskrivningen. |
| 21485 | `component::system_bridge::issues::unsupported_version::description` | Your version of System Bridge for host {host} is not supported.<br><br>Please upgrade to the latest version. | Din version av System Bridge för värd {host} stöds inte. <br> <br> Uppgradera till den senaste versionen. | Din version av System Bridge för värden {host} stöds inte.<br><br>Uppgradera till den senaste versionen. | Tar bort felaktiga blanksteg i styckesbrytningen och gör formuleringen idiomatisk; platshållaren {host} behålls. |
| 21488 | `component::elmax::config::step::choose_mode::description` | Please choose the connection mode to Elmax panels. | Välj anslutningsläge till Elmax-paneler. | Välj anslutningssätt för Elmax-panelerna. | Gör formuleringen naturlig och tydlig för valet mellan moln- och direktanslutning. |
| 21490 | `component::elmax::config::step::choose_mode::menu_options::direct` | Connect to Elmax panel via local/direct IP | Anslut till Elmax-panelen via lokal/direkt IP | Anslut direkt till Elmax-panelen via dess lokala IP-adress. | Återger innebörden av local/direct IP idiomatiskt i stället för den svårtolkade konstruktionen ”lokal/direkt IP”. |
| 21495 | `component::elmax::config::step::direct::data::panel_api_port` | Panel API port | Panel API-port | Port för panelens API | Gör det sammansatta engelska etikettuttrycket naturligt på svenska. |
| 21503 | `component::elmax::config::step::zeroconf_setup::description` | Configure discovered local Elmax panel | Konfigurera upptäckt lokal Elmax-panel | Konfigurera den upptäckta lokala Elmax-panelen. | Rättar den telegramliknande och grammatiskt ofullständiga formuleringen. |

## Samtliga rader granskade

| Position | Fullständig nyckel | Engelska | Svenska efter granskning | Bedömning |
|---:|---|---|---|---|
| 21398 | `component::ping::entity::sensor::round_trip_time_min::name` | Round-trip time minimum | Kortaste tur- och returtid | Ändrad och API-återläst |
| 21399 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::0_5_seconds_down` | 0.5 seconds down | 0,5 sekunder ner | Granskad, befintlig översättning behållen |
| 21400 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::0_5_seconds_up` | 0.5 seconds up | 0,5 sekunder upp | Granskad, befintlig översättning behållen |
| 21401 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::2_seconds_down` | 2 seconds down | 2 sekunder ner | Granskad, befintlig översättning behållen |
| 21402 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::2_seconds_up` | 2 seconds up | 2 sekunder upp | Granskad, befintlig översättning behållen |
| 21403 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::alarm` | Alarm | Larm | Granskad, befintlig översättning behållen |
| 21404 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::alarm_delayed` | Alarm delayed | Fördröjt larm | Granskad, befintlig översättning behållen |
| 21405 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::alarm_delayed_tamper` | Alarm delayed tamper | Fördröjt larm + sabotage | Ändrad och API-återläst |
| 21406 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::alarm_tamper` | Alarm tamper | Sabotagelarm | Granskad, befintlig översättning behållen |
| 21407 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_group_off` | All/group off | Stäng av alla eller gruppen | Ändrad och API-återläst |
| 21408 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_group_on` | All/group on | Slå på alla eller gruppen | Ändrad och API-återläst |
| 21409 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_off` | All off | Stäng av alla | Ändrad och API-återläst |
| 21410 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::all_on` | All on | Slå på alla | Ändrad och API-återläst |
| 21411 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::arm_away` | Arm away | Larma på i bortaläge | Granskad, befintlig översättning behållen |
| 21412 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::arm_away_delayed` | Arm away delayed | Larma på i bortaläge med fördröjning | Granskad, befintlig översättning behållen |
| 21413 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::arm_home` | Arm home | Larma på i hemmaläge | Granskad, befintlig översättning behållen |
| 21414 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::arm_home_delayed` | Arm home delayed | Larma på i hemmaläge med fördröjning | Granskad, befintlig översättning behållen |
| 21415 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::battery_low` | Battery low | Låg batterinivå | Granskad, befintlig översättning behållen |
| 21416 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::bright` | Bright | Öka ljusstyrkan | Ändrad och API-återläst |
| 21417 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::chime` | Chime | Dörrsignal | Ändrad och API-återläst |
| 21418 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::dark_detected` | Dark detected | Mörker har upptäckts | Ändrad och API-återläst |
| 21419 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::dim` | Dim | Minska ljusstyrkan | Ändrad och API-återläst |
| 21420 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::disable_sun_automation` | Disable sun automation | Inaktivera solautomatisering | Granskad, befintlig översättning behållen |
| 21421 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::disarm` | Disarm | Larma av | Ändrad och API-återläst |
| 21422 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::down` | Down | Ner | Granskad, befintlig översättning behållen |
| 21423 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::enable_sun_automation` | Enable sun automation | Aktivera solautomatisering | Granskad, befintlig översättning behållen |
| 21424 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::end_panic` | End panic | Avsluta panikläge | Granskad, befintlig översättning behållen |
| 21425 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::group_off` | Group off | Stäng av gruppen | Ändrad och API-återläst |
| 21426 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::group_on` | Group on | Slå på gruppen | Ändrad och API-återläst |
| 21427 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::illegal_command` | Illegal command | Ogiltigt kommando | Granskad, befintlig översättning behållen |
| 21428 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::ir` | IR | IR | Granskad, befintlig översättning behållen |
| 21429 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_1` | Level 1 | Nivå 1 | Granskad, befintlig översättning behållen |
| 21430 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_2` | Level 2 | Nivå 2 | Granskad, befintlig översättning behållen |
| 21431 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_3` | Level 3 | Nivå 3 | Granskad, befintlig översättning behållen |
| 21432 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_4` | Level 4 | Nivå 4 | Granskad, befintlig översättning behållen |
| 21433 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_5` | Level 5 | Nivå 5 | Granskad, befintlig översättning behållen |
| 21434 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_6` | Level 6 | Nivå 6 | Granskad, befintlig översättning behållen |
| 21435 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_7` | Level 7 | Nivå 7 | Granskad, befintlig översättning behållen |
| 21436 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_8` | Level 8 | Nivå 8 | Granskad, befintlig översättning behållen |
| 21437 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::level_9` | Level 9 | Nivå 9 | Granskad, befintlig översättning behållen |
| 21438 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_1_off` | Light 1 off | Släck lampa 1 | Ändrad och API-återläst |
| 21439 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_1_on` | Light 1 on | Tänd lampa 1 | Ändrad och API-återläst |
| 21440 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_2_off` | Light 2 off | Släck lampa 2 | Ändrad och API-återläst |
| 21441 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_2_on` | Light 2 on | Tänd lampa 2 | Ändrad och API-återläst |
| 21442 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::light_detected` | Light detected | Ljus har upptäckts | Ändrad och API-återläst |
| 21443 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::motion` | Motion | Rörelse | Granskad, befintlig översättning behållen |
| 21444 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::motion_tamper` | Motion tamper | Rörelse + sabotage | Ändrad och API-återläst |
| 21445 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::no_motion` | No motion | Ingen rörelse | Granskad, befintlig översättning behållen |
| 21446 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::no_motion_tamper` | No motion tamper | Ingen rörelse + sabotage | Ändrad och API-återläst |
| 21447 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal` | Normal | Normal | Referens och ägarmål verifierade live |
| 21448 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_delayed` | Normal delayed | Fördröjt normaltillstånd | Ändrad och API-återläst |
| 21449 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_delayed_tamper` | Normal delayed tamper | Fördröjt normaltillstånd + sabotage | Ändrad och API-återläst |
| 21450 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal_tamper` | Normal tamper | Normaltillstånd + sabotage | Ändrad och API-återläst |
| 21451 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::off` | Off | Av | Referens och ägarmål verifierade live |
| 21452 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::on` | On | På | Referens och ägarmål verifierade live |
| 21453 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::pairing_kd101` | Pairing KD101 | Parkoppla KD101 | Ändrad och API-återläst |
| 21454 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::panic` | Panic | Panik | Granskad, befintlig översättning behållen |
| 21455 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::program` | Program | Program | Granskad, befintlig översättning behållen |
| 21456 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::scene` | Scene | Scen | Granskad, befintlig översättning behållen |
| 21457 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::set_group_level` | Set group level | Ställ in gruppnivå | Granskad, befintlig översättning behållen |
| 21458 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::set_level` | Set level | Ställ in nivå | Granskad, befintlig översättning behållen |
| 21459 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_0` | Sound 0 | Ljud 0 | Granskad, befintlig översättning behållen |
| 21460 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_1` | Sound 1 | Ljud 1 | Granskad, befintlig översättning behållen |
| 21461 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_10` | Sound 10 | Ljud 10 | Granskad, befintlig översättning behållen |
| 21462 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_11` | Sound 11 | Ljud 11 | Granskad, befintlig översättning behållen |
| 21463 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_12` | Sound 12 | Ljud 12 | Granskad, befintlig översättning behållen |
| 21464 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_13` | Sound 13 | Ljud 13 | Granskad, befintlig översättning behållen |
| 21465 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_14` | Sound 14 | Ljud 14 | Granskad, befintlig översättning behållen |
| 21466 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_15` | Sound 15 | Ljud 15 | Granskad, befintlig översättning behållen |
| 21467 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_2` | Sound 2 | Ljud 2 | Granskad, befintlig översättning behållen |
| 21468 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_3` | Sound 3 | Ljud 3 | Granskad, befintlig översättning behållen |
| 21469 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_4` | Sound 4 | Ljud 4 | Granskad, befintlig översättning behållen |
| 21470 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_5` | Sound 5 | Ljud 5 | Granskad, befintlig översättning behållen |
| 21471 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_6` | Sound 6 | Ljud 6 | Granskad, befintlig översättning behållen |
| 21472 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_7` | Sound 7 | Ljud 7 | Granskad, befintlig översättning behållen |
| 21473 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_8` | Sound 8 | Ljud 8 | Granskad, befintlig översättning behållen |
| 21474 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::sound_9` | Sound 9 | Ljud 9 | Granskad, befintlig översättning behållen |
| 21475 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::stop` | Stop | Stopp | Granskad, befintlig översättning behållen |
| 21476 | `component::rfxtrx::entity::event::command::state_attributes::event_type::state::up` | Up | Upp | Granskad, befintlig översättning behållen |
| 21477 | `component::reolink::entity::binary_sensor::package::name` | Package | Paket | Granskad, befintlig översättning behållen |
| 21478 | `component::reolink::entity::binary_sensor::package_lens_0::name` | Package lens 0 | Paket lins 0 | Källväg saknas; tidigare dokumenterad, utanför TMX |
| 21479 | `component::reolink::entity::binary_sensor::package_lens_1::name` | Package lens 1 | Paket lins 1 | Källväg saknas; tidigare dokumenterad, utanför TMX |
| 21480 | `component::reolink::entity::number::ai_package_delay::name` | AI package delay | Fördröjning vid AI-detektering av paket | Ändrad och API-återläst |
| 21481 | `component::reolink::entity::switch::ptz_patrol::name` | PTZ patrol | PTZ-patrullering | Granskad, befintlig översättning behållen |
| 21482 | `component::system_bridge::config::abort::unsupported_version` | Your version of System Bridge is not supported. Please upgrade to the latest version. | Din version av System Bridge stöds inte. Uppgradera till den senaste versionen. | Källväg saknas; tidigare dokumenterad, utanför TMX |
| 21483 | `component::system_bridge::config::step::authenticate::data::token` | Key or pairing code | Nyckel eller parkopplingskod | Referens och ägarmål verifierade live |
| 21484 | `component::system_bridge::config::step::user::data::token` | Key or pairing code | Nyckel eller parkopplingskod | Granskad, befintlig översättning behållen |
| 21485 | `component::system_bridge::issues::unsupported_version::description` | Your version of System Bridge for host {host} is not supported.<br><br>Please upgrade to the latest version. | Din version av System Bridge för värden {host} stöds inte.<br><br>Uppgradera till den senaste versionen. | Ändrad och API-återläst |
| 21486 | `component::system_bridge::issues::unsupported_version::title` | System Bridge upgrade required | System Bridge-uppgradering krävs | Granskad, befintlig översättning behållen |
| 21487 | `component::elmax::config::error::invalid_mode` | Invalid or unsupported mode | Ogiltigt läge eller läge som inte stöds | Granskad, befintlig översättning behållen |
| 21488 | `component::elmax::config::step::choose_mode::description` | Please choose the connection mode to Elmax panels. | Välj anslutningssätt för Elmax-panelerna. | Ändrad och API-återläst |
| 21489 | `component::elmax::config::step::choose_mode::menu_options::cloud` | Connect to Elmax panel via Elmax Cloud APIs | Anslut till Elmax-panelen via Elmax Cloud API:er | Granskad, befintlig översättning behållen |
| 21490 | `component::elmax::config::step::choose_mode::menu_options::direct` | Connect to Elmax panel via local/direct IP | Anslut direkt till Elmax-panelen via dess lokala IP-adress. | Ändrad och API-återläst |
| 21491 | `component::elmax::config::step::cloud::data::password` | Password | Lösenord | Referens och ägarmål verifierade live |
| 21492 | `component::elmax::config::step::cloud::data::username` | Username | Användarnamn | Referens och ägarmål verifierade live |
| 21493 | `component::elmax::config::step::cloud::description` | Please log in to the Elmax cloud using your credentials | Logga in på Elmax-molnet med dina inloggningsuppgifter | Granskad, befintlig översättning behållen |
| 21494 | `component::elmax::config::step::direct::data::panel_api_host` | Panel API hostname or IP | Värdnamn eller IP-adress för panelens API | Granskad, befintlig översättning behållen |
| 21495 | `component::elmax::config::step::direct::data::panel_api_port` | Panel API port | Port för panelens API | Ändrad och API-återläst |
| 21496 | `component::elmax::config::step::direct::data::panel_pin` | Panel PIN code | Panelens PIN-kod | Granskad, befintlig översättning behållen |
| 21497 | `component::elmax::config::step::direct::data::use_ssl` | Use SSL | Använd SSL | Granskad, befintlig översättning behållen |
| 21498 | `component::elmax::config::step::direct::data_description::use_ssl` | Whether or not using strict SSL checks. Disable if the panel does not expose a valid SSL certificate or if SSL communication is unsupported by the panel you are connecting to. | Om strikta SSL-kontroller ska användas eller inte. Inaktivera om panelen inte visar ett giltigt SSL-certifikat eller om SSL-kommunikation inte stöds av den panel du ansluter till. | Granskad, befintlig översättning behållen |
| 21499 | `component::elmax::config::step::direct::description` | Specify the Elmax panel connection parameters below. | Ange parametrarna för anslutning av Elmax-panelen nedan. | Granskad, befintlig översättning behållen |
| 21500 | `component::elmax::config::step::zeroconf_setup::data::panel_pin` | Panel PIN code | Panelens PIN-kod | Granskad, befintlig översättning behållen |
| 21501 | `component::elmax::config::step::zeroconf_setup::data::use_ssl` | Use SSL | Använd SSL | Granskad, befintlig översättning behållen |
| 21502 | `component::elmax::config::step::zeroconf_setup::data_description::use_ssl` | Whether or not using strict SSL checks. Disable if the panel does not expose a valid SSL certificate or if SSL communication is unsupported by the panel you are connecting to. | Om strikta SSL-kontroller ska användas eller inte. Inaktivera om panelen inte visar ett giltigt SSL-certifikat eller om SSL-kommunikation inte stöds av den panel du ansluter till. | Granskad, befintlig översättning behållen |
| 21503 | `component::elmax::config::step::zeroconf_setup::description` | Configure discovered local Elmax panel | Konfigurera den upptäckta lokala Elmax-panelen. | Ändrad och API-återläst |
| 21504 | `component::hyperion::entity::sensor::visible_priority::name` | Visible priority | Synlig prioritet | Granskad, befintlig översättning behållen |
| 21505 | `component::aseko_pool_live::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Källväg saknas; tidigare dokumenterad, utanför TMX |
| 21506 | `component::aseko_pool_live::config::step::reauth_confirm::data::email` | Email | E-post | Referens och ägarmål verifierade live |
| 21507 | `component::aseko_pool_live::config::step::reauth_confirm::data::password` | Password | Lösenord | Referens och ägarmål verifierade live |
| 21508 | `component::teslemetry::entity::sensor::battery_power::name` | Battery power | Batterieffekt | Granskad, befintlig översättning behållen |
| 21509 | `component::teslemetry::entity::sensor::charge_state_battery_range::name` | Battery range | Batteriräckvidd | Granskad, befintlig översättning behållen |
| 21510 | `component::teslemetry::entity::sensor::charge_state_charge_energy_added::name` | Charge energy added | Tillförd laddningsenergi | Granskad, befintlig översättning behållen |
| 21511 | `component::teslemetry::entity::sensor::charge_state_charge_rate::name` | Charge rate | Laddningshastighet | Granskad, befintlig översättning behållen |
| 21512 | `component::teslemetry::entity::sensor::charge_state_charger_actual_current::name` | Charger current | Laddarens ström | Granskad, befintlig översättning behållen |
| 21513 | `component::teslemetry::entity::sensor::charge_state_charger_power::name` | Charger power | Laddarens effekt | Granskad, befintlig översättning behållen |
| 21514 | `component::teslemetry::entity::sensor::charge_state_charger_voltage::name` | Charger voltage | Laddarens spänning | Granskad, befintlig översättning behållen |
| 21515 | `component::teslemetry::entity::sensor::charge_state_minutes_to_full_charge::name` | Time to full charge | Tid till full laddning | Granskad, befintlig översättning behållen |
| 21516 | `component::teslemetry::entity::sensor::charge_state_usable_battery_level::name` | Usable battery level | Användbar batterinivå | Granskad, befintlig översättning behållen |
| 21517 | `component::teslemetry::entity::sensor::climate_state_driver_temp_setting::name` | Driver temperature setting | Förarsidans temperaturinställning | Granskad, befintlig översättning behållen |

## Referenser verifierade

| Referensrad | Mål | English hos ägare/mål | Svenska hos ägare/mål |
|---|---|---|---|
| `component::rfxtrx::entity::event::command::state_attributes::event_type::state::normal` | `common::state::normal` | Normal / Normal | Normal / Normal |
| `component::rfxtrx::entity::event::command::state_attributes::event_type::state::off` | `common::state::off` | Off / Off | Av / Av |
| `component::rfxtrx::entity::event::command::state_attributes::event_type::state::on` | `common::state::on` | On / On | På / På |
| `component::system_bridge::config::step::authenticate::data::token` | `component::system_bridge::config::step::user::data::token` | Key or pairing code / Key or pairing code | Nyckel eller parkopplingskod / Nyckel eller parkopplingskod |
| `component::elmax::config::step::cloud::data::password` | `common::config_flow::data::password` | Password / Password | Lösenord / Lösenord |
| `component::elmax::config::step::cloud::data::username` | `common::config_flow::data::username` | Username / Username | Användarnamn / Användarnamn |
| `component::aseko_pool_live::config::step::reauth_confirm::data::email` | `common::config_flow::data::email` | Email / Email | E-post / E-post |
| `component::aseko_pool_live::config::step::reauth_confirm::data::password` | `common::config_flow::data::password` | Password / Password | Lösenord / Lösenord |

## Källvägsuppföljning

| Position | Fullständig nyckel | Tidigare svenska | Status i aktuell Core-källa |
|---:|---|---|---|
| 21478 | `component::reolink::entity::binary_sensor::package_lens_0::name` | Paket lins 0 | Saknas på exakt nyckelväg i `e43044911650f7fb5e25d9b1a54a701264b8f14f`; fanns i tidigare rapport och lämnas orörd. |
| 21479 | `component::reolink::entity::binary_sensor::package_lens_1::name` | Paket lins 1 | Saknas på exakt nyckelväg i `e43044911650f7fb5e25d9b1a54a701264b8f14f`; fanns i tidigare rapport och lämnas orörd. |
| 21482 | `component::system_bridge::config::abort::unsupported_version` | Din version av System Bridge stöds inte. Uppgradera till den senaste versionen. | Saknas på exakt nyckelväg i `e43044911650f7fb5e25d9b1a54a701264b8f14f`; fanns i tidigare rapport och lämnas orörd. |
| 21505 | `component::aseko_pool_live::config::abort::reauth_successful` | Återautentisering lyckades | Saknas på exakt nyckelväg i `e43044911650f7fb5e25d9b1a54a701264b8f14f`; fanns i tidigare rapport och lämnas orörd. |

Reolink `package_lens_0/1` förekommer inte i aktuella strängresurser. Källkoden definierar en basöversättning för paketdetektorn och skapar separata barnenheter per objektiv utan dessa två strängnycklar. System Bridge-raden gäller en äldre config-flow-abort; dess aktuella issue-beskrivning granskades och korrigerades. Aseko-raden saknar aktuell källa.

Nästa granskning: Lokalise-position 21 518. Core-granskningen fortsätter.
