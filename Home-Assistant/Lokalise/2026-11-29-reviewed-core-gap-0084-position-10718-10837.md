# Home Assistant Core: granskningslucka 84

Datum: 2026-11-29
Lokalise-positioner: **10718–10837** (120 rader)
Core-källrevision: `7c74666feee00510df9b690fd6bcbdc5cc40e700`

## Omfattning och tidigare granskning

Samtliga 120 rader hämtades från Lokalise och granskades rad för rad. Alla hade tidigare rapporttäckning; rapporterna och nuvarande Core-källtext kontrollerades för varje sträng. 106 nycklar har aktiv direkt källtext, 10 är aktiva referenser och alla **10/10 referenser** matchar sina liveägare. Fyra äldre paths saknas i sin gamla struktur men mappas exakt till nuvarande gemensamma ägare: Zodiac `single_instance_allowed` och Opower `reauth_successful`, `password` och `username`. De är historiska Lokalise-alias, inte aktuella saknade Core-texter.

Referenskontrollen hittade dessutom en verklig lucka utanför köintervallet: LIFX-väljarens levande mål `component::lifx::entity::number::infrared_brightness::name` var tomt. Jag fyllde ägaren med den identiska svenska text som redan fanns i väljarraden och GET-läste tillbaka den. Nu matchar den aktiva referensen måltexten.

## Ändringar sparade i Lokalise

**29** texter i intervallet och **1** tom referensägare ändrades, PUT-sparades och GET-lästes tillbaka. Tabellen visar de 29 ändringarna i intervallet; ägarfixen redovisas separat.

| Position | Fullständig nyckel | Befintlig text | Sparad text | Motivering |
|---:|---|---|---|---|
| 10721 | `component::ibeacon::entity::sensor::power::name` | Sändareffekt | **Referenssignalstyrka vid 1 m** | Det här värdet är inte sändarens uteffekt: iBeacon-källan använder det som signalstyrka vid en meters avstånd för avståndsberäkningen. |
| 10735 | `component::kaleidescape::entity::sensor::screen_mask_bottom_mask_abs::name` | Absolut nedre dukmaskering | **Den nedre dukmaskens absoluta position** | Kaleidescapes dokumentation anger att värdet är maskens position mätt från skärmens nedre kant. |
| 10736 | `component::kaleidescape::entity::sensor::screen_mask_bottom_trim_rel::name` | Relativ nedre dukbeskärning | **Relativ justering av den nedre dukmasken** | Värdet är en relativ justering av maskens nedre kant, inte beskärning av själva duken. |
| 10737 | `component::kaleidescape::entity::sensor::screen_mask_conservative_ratio::name` | Konservativt förhållande för dukmaskering | **Försiktigt uppskattat bildförhållande för dukmaskering** | Källans ratio är en konservativ uppskattning av filmens bildförhållande som används av dukmaskeringen. |
| 10738 | `component::kaleidescape::entity::sensor::screen_mask_ratio::name` | Förhållande för dukmaskering | **Bildförhållande för dukmaskering** | Kaleidescape beskriver värdet som filmens bildförhållande för maskstyrningen; bildförhållande är den etablerade svenska termen. |
| 10739 | `component::kaleidescape::entity::sensor::screen_mask_top_mask_abs::name` | Absolut övre dukmaskering | **Den övre dukmaskens absoluta position** | Kaleidescapes dokumentation anger att värdet är maskens position mätt från skärmens övre kant. |
| 10740 | `component::kaleidescape::entity::sensor::screen_mask_top_trim_rel::name` | Relativ övre dukbeskärning | **Relativ justering av den övre dukmasken** | Värdet är en relativ justering av maskens övre kant, inte beskärning av själva duken. |
| 10763 | `component::melnor::entity::number::frequency_duration_minutes::name` | Schemalagd varaktighet | **Bevattningstid enligt schema** | Melnor-fältet styr hur länge den schemalagda bevattningen pågår. |
| 10764 | `component::melnor::entity::number::frequency_interval_hours::name` | Schemalagt intervall | **Bevattningsintervall** | Fältet anger hur ofta bevattning ska ske, i timmar. |
| 10765 | `component::melnor::entity::number::manual_minutes::name` | Varaktighet för manuellt läge | **Manuell bevattningstid** | Fältet anger antal minuter för manuell bevattning. |
| 10766 | `component::melnor::entity::sensor::manual_cycle_end::name` | Slut för manuell cykel | **Sluttid för manuell bevattning** | Sensorn innehåller en tidstämpel då den manuella bevattningen tar slut. |
| 10767 | `component::melnor::entity::sensor::next_cycle::name` | Nästa cykel | **Tid för nästa bevattning** | Sensorn innehåller starttiden för nästa bevattningscykel. |
| 10769 | `component::melnor::entity::switch::frequency::name` | Schema | **Bevattningsschema** | Brytaren aktiverar eller inaktiverar bevattningsschemat. |
| 10770 | `component::melnor::entity::time::frequency_start_time::name` | Schemalagd starttid | **Starttid för bevattningsschemat** | Anger när den schemalagda bevattningen ska starta. |
| 10792 | `component::notion::entity::binary_sensor::sliding_door_window::name` | Skjutdörr/fönster | **Skjutdörr eller skjutbart fönster** | Klargör att sensorn kan avse antingen en skjutdörr eller ett skjutbart fönster. |
| 10793 | `component::notion::entity::binary_sensor::smoke_carbon_monoxide_detector::name` | Rök-/kolmonoxiddetektor | **Detektor för rök och kolmonoxid** | Tydliggör båda detektorfunktionerna och undviker en avslutande bindestrecksform som felaktigt flaggas som ett separat ord. |
| 10795 | `component::openuv::entity::binary_sensor::protection_window::name` | Skyddsfönster | **Solskyddsperiod** | Sensorn anger om solskydd behövs utifrån UV-index; ”Skyddsfönster” kan misstolkas som ett fysiskt fönster. |
| 10813 | `component::p1_monitor::entity::sensor::energy_consumption_price_high::name` | Elförbrukningspris – hög tariff | **Pris för elförbrukning – hög tariff** | Gör sambandet mellan pris, elförbrukning och hög tariff tydligare. |
| 10814 | `component::p1_monitor::entity::sensor::energy_consumption_price_low::name` | Elförbrukningspris – låg tariff | **Pris för elförbrukning – låg tariff** | Gör sambandet mellan pris, elförbrukning och låg tariff tydligare. |
| 10817 | `component::p1_monitor::entity::sensor::energy_production_price_high::name` | Elproduktionspris – hög tariff | **Pris för elproduktion – hög tariff** | Gör sambandet mellan pris, elproduktion och hög tariff tydligare. |
| 10818 | `component::p1_monitor::entity::sensor::energy_production_price_low::name` | Elproduktionspris – låg tariff | **Pris för elproduktion – låg tariff** | Gör sambandet mellan pris, elproduktion och låg tariff tydligare. |
| 10822 | `component::p1_monitor::entity::sensor::power_consumed_phase_l1::name` | Effektförbrukning fas L1 | **Effektförbrukning i fas L1** | Rättar den stela ordföljden och tydliggör att effektförbrukningen gäller fasen. |
| 10823 | `component::p1_monitor::entity::sensor::power_consumed_phase_l2::name` | Effektförbrukning fas L2 | **Effektförbrukning i fas L2** | Rättar den stela ordföljden och tydliggör att effektförbrukningen gäller fasen. |
| 10824 | `component::p1_monitor::entity::sensor::power_consumed_phase_l3::name` | Effektförbrukning fas L3 | **Effektförbrukning i fas L3** | Rättar den stela ordföljden och tydliggör att effektförbrukningen gäller fasen. |
| 10826 | `component::p1_monitor::entity::sensor::power_produced_phase_l1::name` | Effektproduktion fas L1 | **Effektproduktion i fas L1** | Rättar den stela ordföljden och tydliggör att effektproduktionen gäller fasen. |
| 10827 | `component::p1_monitor::entity::sensor::power_produced_phase_l2::name` | Effektproduktion fas L2 | **Effektproduktion i fas L2** | Rättar den stela ordföljden och tydliggör att effektproduktionen gäller fasen. |
| 10828 | `component::p1_monitor::entity::sensor::power_produced_phase_l3::name` | Effektproduktion fas L3 | **Effektproduktion i fas L3** | Rättar den stela ordföljden och tydliggör att effektproduktionen gäller fasen. |
| 10793 | `component::notion::entity::binary_sensor::smoke_carbon_monoxide_detector::name` | Rök-/kolmonoxiddetektor | **Detektor för rök och kolmonoxid** | Tydliggör båda detektorfunktionerna och undviker en avslutande bindestrecksform som felaktigt flaggas som ett separat ord. |
| 10743 | `component::kaleidescape::entity::sensor::video_color_sampling::name` | Videofärgsampling | **Färgundersampling för video** | Kaleidescape beskriver värdet som chroma sampling; Home Assistant-terminologin och termbanken använder undersampling för chroma subsampling. |


Ägarfix: `component::lifx::entity::number::infrared_brightness::name` — tom text → **Infraröd ljusstyrka**. Den matchar den redan översatta LIFX-referensraden.

## Kontexter och källstöd

- Kaleidescape-källan definierar bildförhållande, maskens relativa justering och absoluta position. Jag granskade etiketterna mot [Kaleidescapes aktuella HA-beskrivning](https://www.home-assistant.io/integrations/kaleidescape/) och [protokollreferensen](https://www.kaleidescape.com/support/article/Kaleidescape-Control-Commands); termbanken stöder **bildförhållande**.
- Melnor-värdena styr schemalagd/manuell bevattning; granskningen kontrollerades mot [Home Assistant-dokumentationen](https://www.home-assistant.io/integrations/melnor/) och [Melnors Bluetooth-vattentimer](https://www.melnor.com/products/bluetooth-water-timer).
- OpenUV-sensorn anger om solskydd behövs utifrån UV-index, inte om ett fysiskt fönster är skyddat; se [Home Assistant OpenUV-dokumentationen](https://www.home-assistant.io/integrations/openuv/).
- iBeacon-värdet `Power` är referenssignalstyrkan vid en meters avstånd för avståndsberäkning; se [Home Assistant iBeacon-dokumentationen](https://www.home-assistant.io/integrations/ibeacon).
- P1 Monitor-sensorerna är separerade efter energi/effekt, fas, produktion/förbrukning och hög/låg tariff i aktuell Core-kod.

## Validering

- Svenska värden: 120/120 ifyllda; pluralnycklar: 0; platshållare korrekta: 120/120.
- `svlang skrivregler --enable-interpunktion`: inga fynd. `svlang svengelska`: inga fynd.
- Hunspell-SV: inga flaggade svenska ord efter uppdatering av ordlistan; `name` ignoreras som platshållare. Regressionstester: **20/20**. Hunspell-grenen `codex/ha-core-terms-20261129`, commit `2f48934`; ingen release skapades.
- TMX skiljer på redan befintliga, liveverifierade värden och ändringar som sparats i Lokalise. Den innehåller nu 51091 unika enheter; 121 nya och 0 befintliga uppdaterade. XML, samtliga batchvärden och LIFX-ägaren validerades. SHA-256: `073e227706cdfcf13f54c2038149b9c1634b22a9d706fb813d26106a05abbc7f`.
- Lokalise `is_reviewed` är fortfarande `false`; den tillgängliga API-token gav HTTP 403 vid tidigare försök att sätta flaggan. Textvärdena har däremot sparats och API-lästs tillbaka.

Nästa Lokalise-position: **10718**. Core-granskningen fortsätter.
