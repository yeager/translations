# Terminologigranskning – Home Assistant Core, svensk batch 2

## Källor och verktyg

- Granskade HA:s aktuella integrationskällor i `home-assistant/core` för iCloud, BLUETTI Modbus, Foreca, Fronius, Satel Integra och AirOS.
- Jämförde exakta källsträngar med `yeager/swedish-tm`-filen `sv-home-assistant-core-lokalise-verified-canonical.tmx` (11 strängar hade exakta träffar; varianter bedömdes i sammanhang).
- Slog upp projekttermer i `yeager/swedish-foss-terminology` (`reviewed/data/home-assistant-terminology.jsonl`). Inga direkta poster för de nya integrationsspecifika termerna; relaterade poster kontrollerades för att undvika terminologikrockar.

## Beslut

| Källterm | Svensk term/beslut | Sammanhang |
|---|---|---|
| Backup storage / Documents storage / Photos storage | Lagringsutrymme för säkerhetskopior / dokument / bilder | iCloud-kategorier; samma mönster används för e-post, meddelanden och dynamisk `{name}` |
| Available / Total / Used storage | Tillgängligt / Totalt / Använt lagringsutrymme | iCloud-kvot; val från TM där de passar kategorisensorn |
| Weather symbol | Vädersymbol | Foreca-entitet som rapporterar symbolkod för väderförhållanden |
| Battery mode | Batteriläge | Fronius enum-tillstånd |
| Charge boost | Forcerad laddning | Fronius batteritillstånd; återger laddningsboost utan engelskt lån |
| Deplete recovery | Återhämtning efter urladdning | Fronius enum-tillstånd |
| Disabled | Inaktiverat | Neutrum syftar på batteriet/batteriläget; TM-förslaget Inaktiverad passar inte denna kontext |
| Grid support | Stöd till elnätet | Fronius enum-tillstånd |
| Nearly depleted | Nästan urladdat | Fronius batteritillstånd, neutrum |
| Not operable | Drift ej möjlig | Fronius driftstatus med temperatur- respektive spänningsorsak |
| Suspended | Pausad | Fronius batteritillstånd; inte helt avstängd |
| Alarm memory | Larmminne | Satel Integra binär sensor för lagrat larm |
| availability | tillgänglighet | AirOS mätvärde i procent |
| capacity | kapacitet | AirOS datahastighet för radioförbindelsen |
| connected time / uptime | total anslutningstid / drifttid | AirOS skiljer ackumulerad anslutningstid från radiolänkens drifttid |
| signal | signalstyrka | AirOS-mätvärde med enhet för signalstyrka |
| signal-to-noise ratio | signal-brusförhållande | AirOS radiomätvärde |
| Active band | Aktivt frekvensband | AirOS enum-tillstånd |

## Källreferenser

- [HA iCloud sensor source](https://github.com/home-assistant/core/blob/dev/homeassistant/components/icloud/sensor.py)
- [HA Fronius sensor source](https://github.com/home-assistant/core/blob/dev/homeassistant/components/fronius/sensor.py)
- [HA AirOS sensor source](https://github.com/home-assistant/core/blob/dev/homeassistant/components/airos/sensor.py)
- [HA Satel Integra binary sensors](https://github.com/home-assistant/core/blob/dev/homeassistant/components/satel_integra/binary_sensor.py)
- [HA Foreca sensors](https://github.com/home-assistant/core/blob/dev/homeassistant/components/foreca/sensor.py)
- [Fronius operating instructions, Hybrid_Operating_State table](https://www.fronius.au/~/downloads/Solar%20Energy/Operating%20Instructions/42%2C0410%2C2012.pdf#page=87)
