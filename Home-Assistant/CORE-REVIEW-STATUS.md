# Home Assistant Core – granskningsstatus

Senast uppdaterad: 2026-11-28
Källrevision: `1d07105b760c73093145526a51758938e87cc658`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Aktuell status · 2026-11-28

Home Assistant Core-indexet 1–77 656 är genomgånget mot källrevision `1d07105b760c73093145526a51758938e87cc658`. Slutblocket 77 537–77 656: 120/120 poster granskade, 84 tomma svenska värden kompletterade, 95 rader och fem delade mål ändrade; referenser 29/29, platshållare 120/120. Se [slutrapporten](Lokalise/2026-11-28-reviewed-core-77537-77656.md).

Efterkontrollen sparade retroaktivt två dokumenterade rättelser: Electrolux AirFry `CHIPS_AIRFRY` → **Pommes frites** (inklusive två referensägare) och LIFX `Holidays > Independence` → **Högtider > Självständighetsdagen**. Electrolux Breeze är **Eftervädring**. TMX validerar med 42 340 segment; se [uppföljningsgranskningen](Lokalise/2026-11-28-followup-audit.md). HTML-terminologirapporten innehåller 246 kommenterade poster.

## Öppna uppföljningar

- ZHA-knapparna `Aux config/down/up`: källtexten utvecklar inte `Aux`; kontrollera enhetsmodell innan förkortningen expanderas.
- Foreca `icing`: API-dokumentationen anger nederbördstypen men definierar inte undergruppen; översatt brett som ”underkyld nederbörd”. Bekräfta exakt leverantörsbetydelse om dokumentationen kompletteras.

- Batch 75 137–75 256, 75 257–75 376, 75 377–75 496, 75 497–75 616, 75 617–75 736, 75 737–75 856, 75 857–75 976, 75 977–76 096 och 76 097–76 216: Lokalise-flaggan `Reviewed` kunde inte sättas med tillgänglig API-token (HTTP 403: `No permission to update translation status`); editorns massåtgärd visar bara `Unverified`. Innehållsgranskning och text-readback är genomförda; flaggan kräver en behörig reviewer.

- UniFi Protect batch 75 257–75 376: `entry_opened`, `entry_closed` och `tamper` behölls men behöver produkttext för att avgöra om svenska etiketter ska precisera dörr/port respektive sabotage/fysisk påverkan.
- Shelly `component::shelly::entity::update::release_notes_messages::do_not_unplug` saknas i pinnad källsnapshot; se batchrapporten innan källverifiering.
- ABRP `calibrated_ref_cons` är verifierad mot officiell Home Assistant-dokumentation; nuvarande ”Kalibrerad referensförbrukning” är korrekt.
- Broadlink `Heating`: kontrollera referenskontexten från den tidigare batchen.
- Victron `start`-status saknar aktiv källtext; Alexa äldre nyckel behöver historikkontroll.
- Govee `Marquee`-leverantörskontext; SOFAR-dubbla mjukstartsetiketter; Teslemetry saknad källtext.
- LIFX `Holidays > Independence` är preciserad som ”Högtider > Självständighetsdagen” och sparad i båda nycklarna.
- LIFX `Archives > Old Glory`: kontrollera om namnet avser amerikanska flaggan eller en namngiven färgscen.
- Tuya-mätarlarmen `cover_alarm` och `terminal_alarm` kontrollerades mot Tuya standardstatus och mätarmanualer; nuvarande separata etiketter skiljer mätarlock från anslutningsplint.

Senaste rapport: [slutblocket 77 537–77 656](Lokalise/2026-11-28-reviewed-core-77537-77656.md).
