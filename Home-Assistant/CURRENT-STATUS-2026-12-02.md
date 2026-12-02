# Home Assistant Core – aktuell Lokalise-status

Uppdaterad 2026-12-02. Core-granskningen pågår och är inte färdig. Senaste upstream `dev`: `00db2678f915838201aa13d5d2df879b032e4dbb`.

## Senaste ändringar

- **Batch 0351:** 120/120 rader granskade (58 direkta, 62 alias/42 ägare); alias matchade live. En standardterm ändrades från ”text till tal” till ”text-till-tal” och lästes tillbaka. `svlang` utan skrivregel-/anglicismfynd. Hunspell-SV fick `Govee`, `Grandstream` och `Routes`; 22/22 tester passerade. TMX validerar med 66 443 poster, SHA-256 `622df1beda8c4e686bd27204b429eaab0253a2301bf6d0a385a62cfff124cf73`. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0351-next-120/report.md).
- **Batch 0350:** 120/120 rader granskade (59 direkta, 61 alias/27 ägare); FireServiceRota ”Incidenthantering” rättades till ”Svar på larm” och återlästes. Hunspell-SV fick `FGLair`, `WAN`, `WAN-anslutning`; 22/22 tester passerade. TMX validerade med 66 324 poster. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0350-next-120/report.md).
- **Batch 0349:** 120 rader granskade; två värden korrigerades och lästes tillbaka, referenser matchade. Hunspell-SV kompletterades med `Audio`, `Bravia`, `DWD`, `EcoNet`, `ElevenLabs`, `EnergyID` och `radaropacitet`; 22/22 tester passerade. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0349-next-120/report.md).
- **Batch 0348:** 120 rader granskade (24 direkta, 96 alias/63 ägare); inga textändringar behövdes. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0348-next-120/report.md).
- **Batch 0347:** 120 rader granskade; AnyList-beskrivningen korrigerades för att bevara e-postinstruktionen och `{email}`; sparad och återläst. [Radrapport](Lokalise/2026-12-02-reviewed-core-uncovered-0347-next-120/report.md).
- Lokalise nekar ändring av `is_reviewed`/verifieringsstatus med aktuell token (403, statusbehörighet saknas). Textändringarna fungerar och har lästs tillbaka. Ingen Hunspell-paketrelease gjordes.

## Täckning och nästa steg

Aktuell strikt täckningskontroll mot upstream `00db2678f915838201aa13d5d2df879b032e4dbb` visar **63 515 av 68 753 källnycklar** med dokumenterat radgranskningsspår och **5 238 utan spår**. Det här mäter dokumenterad granskning, inte tomma Lokalise-mål. Kontrollskriptet utesluter snapshots, index och inventeringar. Nästa urval finns i `Lokalise/2026-12-02-reviewed-core-uncovered-0352-candidate-120.json` och börjar med `component::growatt_server::config::abort::already_configured`. Kontrollera aktuell källtext, Lokalise live och referenser före varje beslut. Fullständig Core-granskning är inte klar.

## Kvarstående uppföljningar

- **Återkontrollerat mot Core `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`:** de sex historiska nyckelvägarna från batch 0326 har fortfarande ingen motsvarande aktiv text eller runtime-referens i `ezviz/strings.json`, `template/strings.json` eller `mqtt/strings.json`. De är historiska Lokalise-rader och räknas inte som aktuella Core-strängar förrän nyckel-/arkivhistorik styrker det.
- **Återkontrollerat mot samma revision:** MQTT-klimatets `preset_mode_state_topic` och `preset_mode_value_template` refererar fortfarande till fläktinställningarnas beskrivningar (`homeassistant/components/mqtt/strings.json`, raderna 530–531). Detta är en upstream-källbugg, inte en översättningsändring; behålls som rapporterad uppföljning.
- Lokalises `is_reviewed`-flagga kunde inte sättas för 324 granskade HA-poster: PUT gav 403 och GET bekräftade oförändrad text och `is_reviewed=false`. Kräver Reviewer/review permission.

Fullständig Core-granskning är **inte klar**: den strikta spårkontrollen mot aktuell upstream visar 5 238 källnycklar utan dokumenterat radspår. Därutöver saknas LaMetric `Win 2`-nyckeln och 198 sparade mål sitter under felaktiga nyckelnamn; dessa nyckelhanteringsåtgärder kräver `Manage keys`. Lokalises `is_reviewed` API-flagga kan inte sättas med nuvarande behörighet. Täckningsantalet gäller dokumenterade radspår; varje nästa post måste verifieras live innan den räknas som granskad.
