# Home Assistant Core – granskning av Lokalise-batch 0250

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 30 518–30 637.

## Omfattning och kontroller

- 120 poster granskades: 75 direkta källsträngar, 34 referenser och 11 äldre nycklar vars källväg saknas i aktuell Core.
- 29 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 34 referenser verifierades live mot 28 unika ägare; EN- och SV-värden överensstämmer.
- Inga tomma mål eller placeholder-avvikelser i batchen.
- Elva tidigare dokumenterade nycklar utan aktuell källväg står kvar som uppföljning i `review.json`.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter | Motivering |
|---|---|---|---|
| `component::roborock::exceptions::no_user_agreement::message` | Du har inte ett giltigt användaravtal. Öppna din Roborock-app och acceptera avtalet. | Du har inget giltigt användaravtal. Öppna Roborock-appen och godkänn avtalet. | Rättar idiomatik och använder konsekvent avtalsverb. |
| `component::onewire::config::step::user::data_description::port` | Porten för din OWServer-instans (standard är 4304). | Porten för din OWServer-instans (standardporten är 4304). | Gör standardvärdet begripligt. |
| `component::tplink::config::step::camera_auth_confirm::data_description::live_view` | Om du aktiverar livevisning skapas en entitet för kamerans live-vy och inloggningsuppgifter till ditt kamerakonto krävs. | Om du aktiverar livevisning skapas en kameraentitet för livevisning. Det kräver inloggningsuppgifterna för kamerakontot. | Tar bort svengelsk live-vy och rättar satsstrukturen. |
| `component::tplink::config::step::camera_auth_confirm::data_description::username` | Ditt användarnamn för kamerakontot har konfigurerats för enheten i Tapo-appen. | Användarnamnet för kamerakontot som har konfigurerats för enheten i Tapo-appen. | Nuvarande text säger att användarnamnet har konfigurerats; källan beskriver vilket användarnamn som ska anges. |
| `component::tplink::config::step::user_auth_confirm::data_description::username` | Ditt användarnamn för TP-Link Cloud som är den fullständiga e-postadressen (skriftlägeskänslig). | Ditt användarnamn för TP-Link Cloud är din fullständiga e-postadress och är skiftlägeskänsligt. | Rättar stavfel och gör betydelsen tydlig. |
| `component::fyta::entity::sensor::nutrients_status::name` | Näringsämnen tillstånd | Näringsstatus | Rättar ordföljd och bildar ett naturligt sensornamn. |
| `component::totalconnect::config::step::locations::data_description::usercodes` | Användarkoden är vanligtvis ett 4-siffrigt nummer | Användarkoden består vanligtvis av fyra siffror. | Naturligare svensk formulering. |
| `component::totalconnect::options::step::init::data_description::auto_bypass_low_battery` | Om aktiverat så kommer Total Connect-zoner omedelbart att förbikopplas när de rapporterar låg batterinivå. Det här alternativet är bra eftersom zoner tenderar att rapportera låg batterinivå mitt i natten. Nackdelen med detta alternativ är att när larmsystemet är aktiverat kommer den förbikopplade zonen inte att övervakas. | Om alternativet är aktiverat kopplas Total Connect-zoner omedelbart förbi när de rapporterar låg batterinivå. Det kan vara användbart eftersom zoner ofta rapporterar låg batterinivå mitt i natten. Nackdelen är att en förbikopplad zon inte övervakas när larmsystemet är aktiverat. | Rättar ”Om aktiverat så”, upprepning och ordföljd. |
| `component::fyta::entity::binary_sensor::productive_plant::name` | Produktiv planta | Produktiv växt | Växt är mer idiomatiskt i detta sammanhang. |
| `component::tplink::exceptions::unexpected_device::message` | Oväntad enhet hittad på {host}; förväntade {expected}, hittade {found} | En oväntad enhet hittades på {host}. Förväntad enhet: {expected}. Hittad enhet: {found}. | Rättar particip och gör feluppgifterna tydliga; platshållare bevaras. |
| `component::cookidoo::config::abort::unique_id_mismatch` | Användaridentifieringen stämmer inte överens med den tidigare identifieringen | Användar-ID:t stämmer inte överens med det tidigare användar-ID:t. | Ersätter tung och vag direktöversättning med begriplig identifiering. |
| `component::nmbs::config::step::user::data::exclude_vias` | Endast direktanslutningar | Endast direktförbindelser | Tågresor utan byten kallas direktförbindelser. |
| `component::nmbs::config::step::user::data_description::exclude_vias` | Exkludera anslutningar med byten | Uteslut resor med byten | Naturligare term för tågresor. |
| `component::webostv::config::abort::wrong_device` | Den konfigurerade enheten är inte densamma som finns på det här värdnamnet eller den här IP-adressen. | Enheten som hittades på det här värdnamnet eller den här IP-adressen är inte den konfigurerade enheten. | Rättar stel konstruktion och tydliggör jämförelsen. |
| `component::webostv::config::error::error_pairing` | Parkopplingen misslyckades, se till att acceptera parkopplingsbegäran på TV:n och försök igen. | Parkopplingen misslyckades. Acceptera parkopplingsbegäran på TV:n och försök igen. | Rättar sammanfogade huvudsatser. |

## Verktygskontroller

- `svlang check`: naturlighet 10/10; sällsynthetsflaggor var produktnamn och platshållare.
- Hunspell-SV flaggade `OWServer-instans`, `Tapo-appen` och `{host}`, `{expected}`, `{found}`. Produktnamn och platshållare gav inga skäl till ordboksändring.
- Swedish FOSS-termbasen bekräftade `användaravtal` och `skiftlägeskänsligt`; exakta poster saknades för `Näringsstatus` och `direktförbindelser`.
- Kanonisk TMX validerad med 64 074 enheter.

## Uppföljning

11 äldre nycklar saknar källväg i aktuell Core. De är dokumenterade med fullständig nyckel och tidigare käll-/måltext i `review.json`; de ingår inte som ny aktuell källtext i TMX. Olösta referensmål: 0.

Kanonisk HA-TMX SHA-256: `8ae2dce4288d64d62fceac0ab4ddf8c64c3e1e7049ffaeaf7319967a9fbad38f`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **30 638**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
