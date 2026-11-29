# Uppföljning: nio äldre/aktuella målskillnader

Datum: 2026-11-29

Alla nio rekommendationer nedan sparades med Lokalise API efter kontroll av nyckel, källtext och tidigare mål. Varje mål lästes därefter tillbaka via nyckel-GET. Därmed visar den fulla avstämningen av 63 par 63/63 rekommendationer live; 50 mål skiljer sig fortfarande från den äldre texten.

| Fullständig aktuell nyckel | Befintlig svensk text | Sparad svensk text | Kommentar |
|---|---|---|---|
| `component::tuya::entity::select::vacuum_mode::state::random` | Slumpvis | **Slumpmässigt** | Tillstånd/val av körläge kräver adjektiv, inte adverbet “slumpvis”. |
| `component::wolflink::entity::sensor::state::state::absenkstop` | Stopp för sänkning | **Stopp för temperatursänkning** | Tydliggör att setback gäller temperatursänkning; behöver kontrolleras mot Wolflink-protokollets statusdefinition. |
| `component::wolflink::entity::sensor::state::state::automatik_aus` | Automatisk AV | **Automatik av** | Betecknar automatikens av-läge, inte en automatisk avstängningshändelse. |
| `component::wolflink::entity::sensor::state::state::automatik_ein` | Automatisk PÅ | **Automatik på** | Betecknar automatikens på-läge. |
| `component::wolflink::entity::sensor::state::state::heizbetrieb` | Uppvärmningsläge | **Värmeläge** | Etablerad och kort svensk term för heating mode i värmesystem. |
| `component::wolflink::entity::sensor::state::state::kalibration_heizbetrieb` | Kalibrering av uppvärmningsläge | **Kalibrering av värmeläge** | Mer kompakt term för heating mode calibration, med samma betydelse. |
| `component::wolflink::entity::sensor::state::state::spreizung_hoch` | dT för stort | **För stor temperaturskillnad** | “dT too wide” avser för stor temperaturdifferens; undviker könsoklarhet i dT. |
| `component::wolflink::entity::sensor::state::state::warmwassernachlauf` | Varmvatteneftergång | **Eftergång för varmvatten** | Bevarar eftergångsbegreppet utan den oidiomatiska sammansättningen “varmvatteneftergång”. |
| `component::wolflink::entity::sensor::state::state::warmwasservorrang` | Prioritet för varmvattenberedning | **Prioritet för tappvarmvatten** | DHW avser tappvarmvatten; “varmvattenberedning” kan misstolkas som själva uppvärmningsprocessen. |

## Källor och terminologiskt stöd

- HA Core-källa, revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`: [Tuya strings](https://github.com/home-assistant/core/blob/d196f8e1c81f381e13aff5c16173a065e4d63d8a/homeassistant/components/tuya/strings.json) och [Wolflink strings](https://github.com/home-assistant/core/blob/d196f8e1c81f381e13aff5c16173a065e4d63d8a/homeassistant/components/wolflink/strings.json).
- WOLF:s officiella driftmanual beskriver `Spreizung hoch` som för hög temperaturskillnad mellan pannans temperaturgivare och returtemperaturgivaren: [CGB-2 38/55 manual](https://static1.wolfeu.website.svc.wolf.eu/public/assets/editors/de-de/professionals/wissensmanagement/campus/seminarunterlagen/06-cgb-2-38-100kw/betriebsanleitung-cgb-2-38_55_8616183_202311_web.pdf).
- WOLF skiljer mellan värmevatten och tappvarmvatten (`Trinkwarmwasser`): [WOLF:s officiella värmepumpsterminologi](https://www.wolf.eu/de-de/ratgeber/voraussetzung-waermepumpe).

API-underlag: `2026-11-29-legacy-current-followup-9-live-manifest.json`, `2026-11-29-legacy-current-followup-9-tmx-manifest.json` och `2026-11-29-legacy-platform-current-api-recheck.json`.
