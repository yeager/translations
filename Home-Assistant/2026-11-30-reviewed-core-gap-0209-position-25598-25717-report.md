# Home Assistant Core, batch 209

Granskad omfattning: Lokalise-position 25,598–25,717 (120/77,854). Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.

Alla 120 nycklar finns i review.json med beslut. 16 nya direktsträngar sparades via Lokalise API och lästes tillbaka. 22 nycklar i det här intervallet synkroniserades retroaktivt tillsammans med ägarnycklar och referenser (37 översättningar totalt). Granskningsflaggor lämnades orörda eftersom kontot saknar review-behörighet.

## Granskning och verifiering

- 40 direkta källmatchningar; 34 nya, tidigare orapporterade strängar radgranskades.
- 61 referenser verifierades mot live-mål; engelska och svenska matchar (46 mål).
- 19 historiska källvägar; 3 har motsvarande live-verifierade nycklar (15 översättningspar). Övriga 16 är spårbara uppföljningar utan ändring.
- 27 nycklar fanns i tidigare rapporter och upprepades inte som nytt arbete.
- 0 tomma mål, 0 pluralnycklar, 0 platshållarmissar. `svlang skrivregler`: inga fel. Hunspell-flaggor är produktnamn/identifierare som bedömdes manuellt.

## Nya förslag och sparade ändringar

| Position | Fullständig nyckel | Befintlig svenska | Föreslagen/sparad svenska | Motivering |
|---:|---|---|---|---|
| 25626 | `component::technove::exceptions::set_charging_enabled_on_auto_charge::message` | Det går inte att aktivera eller inaktivera laddning när automatisk laddning är aktiverad. Försök att avaktivera automatisk laddning först. | Du kan inte ändra laddningsläget när automatisk laddning är aktiverad. Inaktivera automatisk laddning först. | Kortare, tydligare felmeddelande utan upprepning av ”laddning”. |
| 25629 | `component::nest::entity::event::chime::name` | Klämta | Ringklocka | Namnet gäller Nest-dörrklockans händelse när någon trycker på knappen; ”Klämta” är en verbform. |
| 25638 | `component::sonos::exceptions::announce_media_error::message` | Tillkännagivning av klipp {media_id} Misslyckades {response} | Det gick inte att spela upp meddelandeklippet {media_id}: {response} | Korrigerar felaktig versal och uttrycker felet idiomatiskt. Platshållarna bevaras. |
| 25647 | `component::kitchen_sink::options::step::options_1::sections::section_1::data::bool` | Valfri boolean | Valfritt booleskt värde | Ersätter engelska ordet boolean med korrekt svensk fackterm. |
| 25649 | `component::kitchen_sink::options::step::options_1::sections::section_1::description` | Detta avsnitt tillåter inmatning av några extra data | I det här avsnittet kan du ange ytterligare data. | Ersätter den onaturliga konstruktionen ”tillåter inmatning av några extra data”. |
| 25650 | `component::kitchen_sink::options::step::options_1::sections::section_1::name` | Hopfällbar sektion | Utfällbart avsnitt | UI-avsnittet kan fällas ut och ihop; ”sektion” byts mot Home Assistant-termen avsnitt. |
| 25652 | `component::reolink::exceptions::service_not_chime::message` | Reolink play_chime-fel: {device_name} är inte en Reolink Chime | Reolink play_chime-fel: {device_name} är inte en Reolink Chime-enhet. | Tydliggör att det gäller enhetstypen och bevarar kodidentifieraren. |
| 25663 | `component::reolink::services::play_chime::description` | Spela upp en ringsignal på en Reolink Chime. | Spelar upp en ringsignal på en Reolink Chime. | Korrigerar imperativ till beskrivande presens. |
| 25665 | `component::reolink::services::play_chime::fields::device_id::name` | Målenhet | Reolink Chime-enhet | Anger vilken typ av enhet som ska väljas; ”Målenhet” är för ospecifikt. |
| 25666 | `component::reolink::services::play_chime::fields::ringtone::description` | Ringsignal att spela upp. | Ringsignal som ska spelas upp. | Naturlig fältbeskrivning. |
| 25668 | `component::reolink::services::play_chime::name` | Spela upp på Reolink Chime | Spela upp ringsignal på Reolink Chime | Förtydligar vad åtgärden gör. |
| 25671 | `component::yolink::entity::sensor::power_consumption::name` | Elförbrukning | Energiförbrukning | Källan använder energienheten kWh och totalvärde, inte momentan effekt. |
| 25676 | `component::touchline_sl::config::flow_title` | Touchline SL inställningsflöde | Konfiguration av Touchline SL | Ersätter tekniskt ordagranna ”inställningsflöde” med naturlig svensk UI-text. |
| 25679 | `component::touchline_sl::config::step::user::description` | Dina inloggningsuppgifter för Roth Touchline SL mobilapp/webbtjänst | Ange inloggningsuppgifterna för Roth Touchline SL-mobilappen/webbtjänsten. | Korrigerar sammansättningar och gör beskrivningen till en tydlig instruktion. |
| 25699 | `component::homeassistant_yellow::options::step::main_menu::menu_options::firmware_settings` | Växla mellan Zigbee eller Thread firmware. | Växla mellan Zigbee- och Thread-firmware. | Korrigerar svensk samordning: mellan X och Y. |
| 25712 | `component::kitchen_sink::services::test_service_1::description` | Fejkad åtgärd för testning {meep_2} | Teståtgärd {meep_2} | Kort och naturlig UI-text för utvecklarens teståtgärd; platshållaren bevaras. |

## Retroaktiv synkronisering

Alla relaterade Z-Wave-fält i 7 tjänster (6 ägare, 36 källreferenser) sekä 6 `invoke_cc_api`-fält kontrollerades. Den gemensamma ändringslistan med varje fullständig nyckel finns i `2026-11-30-reviewed-core-zwave-reference-sync.md`. Alla ändringar sparades och lästes tillbaka.

## Historiska uppföljningar

Källvägsborttagna nycklar och kontrollerade aktuella motsvarigheter finns fullständigt i historic-equivalents.json. De 16 nycklar utan live-motsvarighet behöll befintlig svensk text och ändrades inte.
