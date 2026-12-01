# Home Assistant Core – granskning 0267 (position 32 558–32 677)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster jämförda rad för rad mot live-Lokalise, aktuella Core-strängar (`45570187c1096169efe67aad1dcf0890aef6f935`), historik och svensk måltext. 77 direkta källmatchningar, 11 referenser, 32 nycklar utan motsvarande aktiv källväg.
- De 11 referenserna matchar sina sex kanoniska ägare på engelska och svenska.
- Alla poster fanns i tidigare rapporter. 26 mål avvek från historiska snapshots och granskades mot aktuell text; nya textändringar: 0.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 88 aktiva poster markerades verifierade (`is_unverified=false`) och text/status lästes tillbaka från API. 32 nycklar utan aktuell källväg lämnades omarkerade och utanför TM.
- Hunspell flaggade `AUX`, `Fördränering`, `Koaxial`, `Mediauppspelning`, `Phono` och `Skrynkelreducering`; godtagbara produkt-/tekniktermer eller svensk sammansättning efter manuell bedömning. svlang: uppföljning av fem representativa UI-texter; maskinresultat betraktas som rådgivande.
- TMX parsades som XML: 64284 enheter, 0 duplicerade ID:n, SHA-256 `e425256ec26ba7abf5c041b6dea9c982882813a41516b6feeeff131f46278ba4`. Till `swedish-tm` sparas endast TMX. Rapport, status och full evidens ligger i `translations`.

## Ändringar i Lokalise

Inga textändringar behövdes i spannet. 88 aktiva texter markerades verifierade och API-lästes tillbaka.

## 11 referenser kontrollerade mot ägare

| Fullständig referensnyckel | Ägarnyckel | Svenskt mål | Resultat |
|---|---|---|---|
| `component::smartthings::entity::sensor::dryer_job_state::name` | `component::smartthings::entity::sensor::dishwasher_job_state::name` | Programstatus | Match |
| `component::smartthings::entity::sensor::dryer_machine_state::name` | `component::smartthings::entity::sensor::dishwasher_machine_state::name` | Maskinstatus | Match |
| `component::smartthings::entity::sensor::oven_job_state::name` | `component::smartthings::entity::sensor::dishwasher_job_state::name` | Programstatus | Match |
| `component::smartthings::entity::sensor::oven_machine_state::name` | `component::smartthings::entity::sensor::dishwasher_machine_state::name` | Maskinstatus | Match |
| `component::smartthings::entity::sensor::refrigeration_setpoint::name` | `component::smartthings::entity::sensor::oven_setpoint::name` | Börvärde | Match |
| `component::smartthings::entity::sensor::thermostat_setpoint::name` | `component::smartthings::entity::sensor::oven_setpoint::name` | Börvärde | Match |
| `component::smartthings::entity::sensor::washer_job_state::name` | `component::smartthings::entity::sensor::dishwasher_job_state::name` | Programstatus | Match |
| `component::smartthings::entity::sensor::washer_machine_state::name` | `component::smartthings::entity::sensor::dishwasher_machine_state::name` | Maskinstatus | Match |
| `component::smartthings::entity::sensor::dishwasher_machine_state::state::pause` | `common::state::paused` | Pausad | Match |
| `component::smartthings::entity::sensor::dishwasher_machine_state::state::stop` | `common::state::stopped` | Stoppad | Match |
| `component::smartthings::entity::sensor::alarm::state::off` | `common::state::off` | Av | Match |

## 26 mål som ändrats sedan tidigare snapshots

| Fullständig nyckel | Historiska måltexter | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::smartthings::entity::sensor::body_mass_index::name` | BMI / Body mass index | BMI | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::completion_time::name` | Sluttid / Tid för färdigställande | Sluttid | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::name` | Jobbstatus / Programstatus | Programstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_machine_state::name` | Maskinens tillstånd / Maskinstatus | Maskinstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dryer_job_state::name` | Jobbstatus / Programstatus | Programstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dryer_machine_state::name` | Maskinens tillstånd / Maskinstatus | Maskinstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::equivalent_carbon_dioxide::name` | Koldioxidekvivalent / Motsvarande koldioxid | Koldioxidekvivalent | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::gas_meter_calorific::name` | Gasens värmevärde / Värmevärde för gasmätare | Gasens värmevärde | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::gas_meter_time::name` | Tid för gasmätare / Tidpunkt för gasmätningen | Tidpunkt för gasmätningen | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_job_state::name` | Jobbstatus / Programstatus | Programstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_machine_state::name` | Maskinens tillstånd / Maskinstatus | Maskinstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::washer_job_state::name` | Jobbstatus / Programstatus | Programstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::washer_machine_state::name` | Maskinens tillstånd / Maskinstatus | Maskinstatus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::carbon_monoxide_detector::state::clear` | Ingen kolmonoxid upptäckt / Klar | Ingen kolmonoxid upptäckt | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::cooling` | Kyler / Nedkylning | Nedkylning | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::drying` | Torkar / Torkning | Torkning | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::finish` | Klart / Slutför | Klart | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::pre_drain` | Fördränering / Före dränering | Fördränering | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::rinse` | Skölj / Sköljning | Sköljning | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::spin` | Centrifugering / Snurra | Centrifugering | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::wash` | Tvätt / Tvätta | Tvätt | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::alarm::state::both` | Blinkande och siren / Blinkljus och siren | Blinkljus och siren | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::alarm::state::strobe` | Blinkljus / Strobe | Blinkljus | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_mode::state::microwave` | Mikrovågor / Mikrovågsfunktion | Mikrovågsfunktion | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_mode::state::microwave_plus_grill` | Mikrovågor med grill / Mikrovågsfunktion med grill | Mikrovågsfunktion med grill | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |
| `component::smartthings::entity::sensor::oven_mode::state::microwave_plus_hot_blast` | Mikrovågor med varmluft / Mikrovågsfunktion med varmluft | Mikrovågsfunktion med varmluft | Jämförd med aktuell källtext och produktkontext; nuvarande lydelse behålls. |

## 32 äldre nycklar utan aktiv källväg

| Fullständig nyckel | Engelska i Lokalise | Befintlig svenska | Bedömning |
|---|---|---|---|
| `component::smartthings::entity::sensor::dust_level::name` | Dust level | Dammnivå | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::fine_dust_level::name` | Fine dust level | Nivå för fint damm | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::name` | Media input source | Källa för medieinmatning | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_playback_repeat::name` | Media playback repeat | Mediauppspelning upprepas | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_playback_shuffle::name` | Media playback shuffle | Mediauppspelning blandas | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_playback_status::name` | Media playback status | Status för uppspelning av media | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::dishwasher_job_state::state::airwash` | Airwash | Lufttvätt | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::am` | AM | AM | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::analog1` | Analog 1 | Analog 1 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::analog2` | Analog 2 | Analog 2 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::analog3` | Analog 3 | Analog 3 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::aux` | AUX | AUX | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::bluetooth` | Bluetooth | Bluetooth | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::cd` | CD | CD | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::coaxial` | Coaxial | Koaxial | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::digital` | Digital | Digitalt | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::digitaltv` | Digital TV | Digital-TV | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::fm` | FM | FM | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi` | HDMI | HDMI | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi1` | HDMI 1 | HDMI 1 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi2` | HDMI 2 | HDMI 2 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi3` | HDMI 3 | HDMI 3 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi4` | HDMI 4 | HDMI 4 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi5` | HDMI 5 | HDMI 5 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::hdmi6` | HDMI 6 | HDMI 6 | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::melon` | Melon | Melon | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::network` | Network | Nätverk | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::optical` | Optical | Optisk | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::phono` | Phono | Phono | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::usb` | USB | USB | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::wifi` | Wi-Fi | Wi-Fi | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |
| `component::smartthings::entity::sensor::media_input_source::state::youtube` | YouTube | YouTube | Ingen aktiv källväg i Core-revisionen. Historisk post lämnas omarkerad och utanför verifierad TM. |

## Fortsättning

Nästa råposition: **32 678**. Total omfattning och uppföljningar kontrolleras vidare; granskningen är inte färdig.
