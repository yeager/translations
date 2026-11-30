# Home Assistant Core – granskning av Lokalise-batch 0234

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 28 598–28 717.

## Omfattning och kontroller

- 120 poster granskades: 68 direkta strängar, 42 referenser och 0 tidigare dokumentade nycklar vars källväg saknas i aktuell Core.
- 12 poster hade tidigare rapportspår; de matchades via fullständig nyckel och granskades mot aktuell källa/livevärden.
- Alla 42 referenser verifierades live mot 19 unika ägare.
- 25 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::rainbird::config::step::user::data_description::password` | Det lösenord som används för att autentisera med Rain Bird-enheten. | Lösenordet som används för att autentisera mot Rain Bird-enheten. |
| `component::acaia::config::step::user::data_description::address` | Välj den Acaia-våg som du vill konfigurera | Välj den Acaia-våg du vill konfigurera. |
| `component::fritz::exceptions::update_failed::message` | Fel vid överföring av data: {error} | Fel vid uppdatering av data: {error} |
| `component::rainbird::config::step::reauth_confirm::data_description::password` | Lösenordet för att autentisera med din Rain Bird-enhet. | Lösenordet som används för att autentisera mot Rain Bird-enheten. |
| `component::stookwijzer::entity::sensor::advice::name` | Kod för rådgivning | Rekommendationskod |
| `component::stookwijzer::issues::location_migration_failed::description` | Stookwijzer-integrationen kunde inte automatiskt migrera din plats till ett nytt format som de uppdaterade integrationerna använder.<br><br>Se till att du är ansluten till internet och starta om Home Assistant för att försöka igen.<br><br>Om detta inte löser felet, ta bort och lägg till integrationen igen. | Stookwijzer-integrationen kunde inte automatiskt migrera platsen till det nya format som den uppdaterade integrationen använder. /  / Kontrollera att du är ansluten till internet och starta om Home Assistant för att försöka igen. /  / Om felet kvarstår tar du bort integrationen och lägger till den igen. |
| `component::stookwijzer::exceptions::no_data_received::message` | Inga uppgifter mottagna från Stookwijzer. | Inga data togs emot från Stookwijzer. |
| `component::ista_ecotrend::config::step::user::description` | Anslut ditt **ista EcoTrend**-konto till Home Assistant för att få tillgång till dina månatliga uppgifter om värme- och vattenanvändning. | Anslut ditt **ista EcoTrend**-konto till Home Assistant för att se din månatliga värme- och vattenförbrukning. |
| `component::habitica::config::step::advanced::data_description::api_key` | API-token för Habitica-kontot | API-token för ditt Habitica-konto. |
| `component::habitica::config::step::advanced::data_description::url` | URL för Habitica-installationen att ansluta till. Standardvärdet är `{default_url}` | URL:en till den Habitica-installation du vill ansluta till. Standardvärdet är `{default_url}` |
| `component::habitica::config::step::login::data_description::password` | Lösenord för kontot för att ansluta Home Assistant till Habitica | Lösenordet för kontot som ska anslutas till Habitica i Home Assistant. |
| `component::habitica::config::step::login::data_description::username` | E-post eller användarnamn (skiftlägeskänsligt) för att ansluta Home Assistant till ditt Habitica-konto | E-postadress eller användarnamn (skiftlägeskänsligt) för ditt Habitica-konto. |
| `component::habitica::config::step::login::description` | Ange dina inloggningsuppgifter för att börja använda Habitica med Home Assistant<br><br>[Glömt ditt lösenord?]({forgot_password}) | Ange dina inloggningsuppgifter för att börja använda Habitica i Home Assistant. /  / [Glömt lösenordet?]({forgot_password}) |
| `component::habitica::config::step::user::title` | Habitica – Gamifiera ditt liv | Habitica – gör livet till ett spel |
| `component::reolink::entity::select::main_bit_rate::name` | Hög klarhet-bithastighet | Hög bithastighet |
| `component::reolink::entity::select::main_frame_rate::name` | Hög klarhet-bildfrekvens | Hög bildfrekvens |
| `component::reolink::entity::select::sub_bit_rate::name` | Låg klarhet-bithastighet | Låg bithastighet |
| `component::reolink::entity::select::sub_frame_rate::name` | Låg klarhet-bildfrekvens | Låg bildfrekvens |
| `component::reolink::entity::select::binning_mode::name` | Binning-läge | Pixelgrupperingsläge |
| `component::discovergy::config::abort::account_mismatch` | Det inexogy-konto som autentiserades med stämmer inte överens med det konto som behövde autentiseras på nytt. | Det inexogy-konto som användes för autentisering är inte samma konto som behöver autentiseras på nytt. |
| `component::homewizard::config::abort::wrong_device` | Den konfigurerade enheten är inte densamma som finns på den här IP-adressen. | Den konfigurerade enheten är inte samma enhet som hittades på den här IP-adressen. |
| `component::homewizard::config::step::reconfigure::description` | Uppdatera konfigurationen för {title}. | Uppdatera konfigurationen för {title}. |
| `component::emoncms::entity::sensor::flow::name` | Flöde {emoncms_details} | Flödeshastighet {emoncms_details} |
| `component::emoncms::entity::sensor::percent::name` | Procent {emoncms_details} | Procentandel {emoncms_details} |
| `component::emoncms::entity::sensor::pressure::name` | Tryck {emoncms_details} | Tryck {emoncms_details} |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`. De lämnas utanför verifierad TM i väntan på aktuell källhistorik.

## TM och underlag

Kanonisk HA-TMX uppdaterad med 110 aktuella poster och validerad med 62,448 enheter. SHA-256: `4652c8f56ca4af7edffcc67d4b2e36e7c8658aff0c7ddfbbb24938b79d2aba9e`. Rapport och granskningsunderlag sparas i `yeager/translations`; `yeager/swedish-tm` innehåller endast TM/TMX.

Nästa råindexposition: **28 718**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
