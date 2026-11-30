# Home Assistant Core – granskning batch 206

**Lokalise-positioner:** 25 238–25 357 (120 poster).  
**Core-källrevision:** `45570187c1096169efe67aad1dcf0890aef6f935`.  
**Ändringar:** 18 poster i intervallet samt 2 retroaktiva referensägare sparade och API-återlästa. 11 berörda referensvärden kontrollerade. Review-flaggor orörda eftersom kontot saknar review-behörighet.  
**Omfattning:** 76 direkta källmatchningar, 23 referensposter (23/23 live-matchade mot 18 ägare) och 21 historiska nyckelvägar utan aktuell källväg.  
**QA:** tomma mål 0; pluralposter 0; platshållaravvikelser 0; 70 poster kontrollerade mot tidigare rapporter. `svlang` passerade; Hunspell flaggade endast tekniska termer.  
**TMX:** 63968 poster; SHA-256 `fdb37e46483c0ce6191b121f10b1c37ac247804a8201a18cb52245cbbf923d31`.  

## Ändrade översättningar

| Position | Fullständig nyckel | Före | Efter | Motivering |
|---:|---|---|---|---|
| 25297 | `component::qbittorrent::entity::sensor::current_status::state::seeding` | Seedar | **Delar** | Redan granskad fackterminologi i Transmission och Deluge; ersätter engelskt lånverb med svensk statusetikett. |
| 25298 | `component::qbittorrent::entity::sensor::current_status::state::up_down` | Upp/ner | **Laddar upp och ner** | Gör båda samtidiga överföringsriktningarna tydliga. |
| 25299 | `component::apsystems::entity::switch::inverter_status::name` | Status för växelriktare | **Växelriktarstatus** | Svensk sammansättning är kortare och naturligare. |
| 25306 | `component::simplefin::entity::sensor::age::name` | Ålder på data | **Dataålder** | Korrigerar ordföljden i en diagnostisk tidsstämpel. |
| 25307 | `component::homeworks::config::error::credentials_needed` | Kontrollern behöver autentiseringsuppgifter. | **Kontrollern kräver inloggningsuppgifter.** | Använder den etablerade termen för kontouppgifter som krävs vid inloggning. |
| 25308 | `component::homeworks::config::error::invalid_credentials` | De angivna inloggningsuppgifterna är inte giltiga. | **Inloggningsuppgifterna är ogiltiga.** | Kortare, idiomatisk feltext. |
| 25309 | `component::homeworks::config::error::need_username_with_password` | Uppgifterna måste vara antingen ett användarnamn och ett lösenord eller bara ett användarnamn. | **Ange antingen både användarnamn och lösenord eller endast användarnamn.** | Rättar den vaga termen ”uppgifterna” och ger ett direkt begripligt felmeddelande. |
| 25312 | `component::homeworks::config::step::reconfigure::data_description::password` | Valfritt lösenord, lämna tomt om ditt system inte behöver inloggningsuppgifter eller bara behöver en enda inloggningsuppgift | **Valfritt lösenord. Lämna fältet tomt om systemet inte kräver inloggningsuppgifter eller bara kräver ett användarnamn.** | Tydliggör fältets villkor och att den enda uppgiften i detta fall är användarnamnet. |
| 25313 | `component::homeworks::config::step::reconfigure::data_description::username` | Valfritt användarnamn, lämna tomt om ditt system inte behöver inloggningsuppgifter | **Valfritt användarnamn. Lämna fältet tomt om systemet inte kräver inloggningsuppgifter.** | Delar upp fältetikett och instruktion för tydlighet. |
| 25318 | `component::ecovacs::entity::number::cut_direction::name` | Klippriktning | **Klippningsriktning** | Minskar tvetydigheten i inställningen av robotens klippvinkel. |
| 25319 | `component::v2c::entity::number::max_intensity::name` | Max intensitet | **Maximal strömstyrka** | V2C Trydan-inställningen gäller laddström, inte generell intensitet. |
| 25320 | `component::v2c::entity::number::min_intensity::name` | Minsta intensitet | **Minimal strömstyrka** | V2C Trydan-inställningen gäller laddström, inte generell intensitet. |
| 25322 | `component::v2c::entity::sensor::signal_status::name` | Signalstatus | **Kommunikationsstatus** | Värdet beskriver kommunikations-/mätarstatus och omfattar fel, inte radiosignalstyrka. |
| 25332 | `component::vicare::entity::fan::ventilation::state_attributes::preset_mode::state::sensor_override` | Schema med sensoröverstyrning | **Schema med sensorstyrning** | Kort och naturlig svensk benämning för schema där sensorn påverkar styrningen; följs upp mot produktmanual. |
| 25334 | `component::reolink::entity::select::motion_tone::name` | Ringsignal för rörelse | **Ljudsignal vid rörelsedetektering** | Konfigurationen väljer ljudton som klockan spelar när rörelse upptäcks. |
| 25334 | `component::reolink::entity::select::motion_tone::name` | Ringsignal för rörelse | **Ljudsignal vid rörelsedetektering** | Retroaktiv referensägaruppdatering; referensvärdena i detta block ska fortsätta matcha ägartexten. |
| 25346 | `component::reolink::entity::select::people_tone::name` | Ringsignal för person | **Ljudsignal vid persondetektering** | Konfigurationen väljer ljudton som klockan spelar vid persondetektering. |
| 25346 | `component::reolink::entity::select::people_tone::name` | Ringsignal för person | **Ljudsignal vid persondetektering** | Retroaktiv referensägaruppdatering; referensvärdena i detta block ska fortsätta matcha ägartexten. |

## Retroaktiva ändringar i referensägare

Reolink-ägarnycklarna `motion_tone::name` och `people_tone::name` uppdaterades för att beskriva ljudsignalerna som väljs för detektorns händelse. Alla 11 återanvända valvärden live-verifierades efter ändringen.

## Historiska källvägar

Tre av 21 historiska poster har en exakt aktuell engelsk och svensk motsvarighet: IronOS uptime, V2C installationsspänning samt Here Travel Time omkonfigureringsbekräftelse. Arton saknar exakt aktuell motsvarighet, däribland borttagna äldre Zigbee Flasher-poster. Dessa är kvar som spårbara uppföljningar. Underlaget finns i `historic-equivalents.json` och `source-absent.json`.

## Oförändrade strängar

60 direkta källmatchningar lämnades oförändrade. Samtliga 23 referensnycklar kontrollerades mot ägarvärdena; 11 valvärden återkontrollerades efter retroaktiv ägaruppdatering. Se `review.json`, `manifest.json`, `reviewed-no-change.json`, `resolved-refs.json` och `qa.json` för radfördelning.

Nästa position: 25 358 av 77 854; 52 497 poster återstår.
