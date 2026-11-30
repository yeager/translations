# Home Assistant Core – granskning av Lokalise-batch 0240

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 318–29 437.

## Omfattning och kontroller

- 120 poster granskades: 74 direkta strängar, 32 referenser och 0 historiska nycklar vars källväg saknas i aktuell Core.
- 18 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 32 referenser verifierades live mot 16 unika ägare.
- 27 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::fronius::exceptions::entry_cannot_connect::message` | Misslyckades med att ansluta till Fronius-enheten på {host}: {fronius_error} | Det gick inte att ansluta till Fronius-enheten på {host}: {fronius_error} |
| `component::fronius::exceptions::update_failed::message` | Ett fel uppstod när du försökte hämta data: {fronius_error} | Ett fel uppstod när data hämtades: {fronius_error} |
| `component::bang_olufsen::services::beolink_join::fields::source_id::description` | Ange vilken källa som ska anslutas, beteendet varierar mellan olika maskinvaruplattformar. Källnamn som inleds med ett plattformsnamn kan endast användas när du ansluter till den plattformen. Till exempel kan ”ASE Beoradio” endast användas när du ansluter till en ASE-enhet, medan ”ASE / Mozart Deezer” kan användas med ASE- eller Mozart-enheter. Ett definierat Beolink JID krävs. | Ange vilken källa som ska anslutas. Vilka källor som är tillgängliga beror på maskinvaruplattformen. Källnamn som börjar med ett plattformsnamn kan bara användas på den plattformen. Till exempel kan ”ASE Beoradio” bara användas med en ASE-enhet, medan ”ASE / Mozart Deezer” kan användas med både ASE- och Mozart-enheter. Ett Beolink-JID måste vara angivet. |
| `component::suez_water::config::step::user::data_description::counter_id` | Ange ditt mätar-ID (t.ex. 12345678). Det bör hittas automatiskt under installationen. Om det inte gör det, se integrationens dokumentation för mer information. | Ange ditt mätar-ID (t.ex. 12345678). Det bör hittas automatiskt under konfigurationen. Om det inte gör det kan du läsa mer i integrationsdokumentationen. |
| `component::suez_water::config::step::user::data_description::password` | Ange ditt lösenord som är kopplat till ditt {tout_sur_mon_eau}-konto | Ange lösenordet till ditt {tout_sur_mon_eau}-konto. |
| `component::suez_water::config::step::user::data_description::username` | Ange din inloggning som är kopplad till ditt {tout_sur_mon_eau}-konto | Ange inloggningsuppgifterna till ditt {tout_sur_mon_eau}-konto. |
| `component::suez_water::config::step::user::description` | Anslut ditt Suez Water {tout_sur_mon_eau}-konto för att hämta din vattenförbrukning | Anslut ditt Suez Water {tout_sur_mon_eau}-konto för att hämta uppgifter om din vattenförbrukning. |
| `component::slide_local::config::step::user::data_description::password` | Enhetskoden för din Slide (inuti Slide eller i lådan, längd 8 tecken). Om din Slide kör firmwareversion 2 är detta valfritt, eftersom det inte används av det lokala API:et. | Enhetskoden för din Slide (finns inuti enheten eller på förpackningen och består av åtta tecken). Koden är valfri om Slide-enheten kör firmwareversion 2, eftersom det lokala API:et inte använder den. |
| `component::slide_local::config::step::zeroconf_confirm::title` | Bekräfta inställningarna för Slide | Bekräfta konfigurationen av Slide |
| `component::cookidoo::config::step::language::data_description::language` | Välj ditt språk för {cookidoo}-innehållet. | Välj språk för innehållet på {cookidoo}. |
| `component::cookidoo::config::step::user::data_description::country` | Välj ditt land för {cookidoo}-innehållet. | Välj land för innehållet på {cookidoo}. |
| `component::cookidoo::config::step::user::data_description::email` | E-post som används för att komma åt ditt {cookidoo}-konto. | E-postadressen som används för att komma åt ditt {cookidoo}-konto. |
| `component::cookidoo::config::step::user::data_description::password` | Lösenord som används för att komma åt ditt {cookidoo}-konto. | Lösenordet som används för att komma åt ditt {cookidoo}-konto. |
| `component::cookidoo::exceptions::setup_authentication_exception::message` | Autentiseringen misslyckades för {email}, kontrollera din e-postadress och ditt lösenord | Autentiseringen misslyckades för {email}. Kontrollera e-postadressen och lösenordet. |
| `component::cookidoo::exceptions::todo_delete_item_failed::message` | Det gick inte att ta bort {count} objekt från Cookidoos inköpslista | Det gick inte att ta bort {count} vara/varor från Cookidoos inköpslista. |
| `component::cookidoo::exceptions::todo_update_item_failed::message` | Det gick inte att uppdatera {name} i Cookidoos inköpslista | Det gick inte att uppdatera {name} i Cookidoos inköpslista. |
| `component::cookidoo::exceptions::update_exception::message` | Det gick inte att ansluta till Cookidoo och hämta data | Det gick inte att ansluta till Cookidoo och hämta data. |
| `component::homeassistant::issues::imperial_unit_system::description` | Det imperiala enhetssystemet är utfasat och ditt system använder för närvarande 'US customary'. Uppdatera din konfiguration för att använda enhetssystemet 'US customary' och ladda sedan om Core-konfigurationen för att åtgärda problemet. | Enhetssystemet imperial är utfasat och systemet använder för närvarande amerikanska måttenheter (US customary). Uppdatera konfigurationen till amerikanska måttenheter och läs sedan in Core-konfigurationen igen för att åtgärda problemet. |
| `component::homeassistant::issues::imperial_unit_system::title` | Det imperiala enhetssystemet är utfasat | Enhetssystemet imperial är utfasat |
| `component::cookidoo::config::step::reauth_confirm::description` | Logga in på {cookidoo} igen för att fortsätta använda denna integration. | Logga in på {cookidoo} igen för att fortsätta använda integrationen. |
| `component::cookidoo::config::step::reauth_confirm::title` | Logga in på {cookidoo} igen | Logga in på {cookidoo} igen |
| `component::twitch::entity::sensor::channel::state_attributes::started_at::name` | Började vid | Starttid |
| `component::twitch::entity::sensor::channel::state_attributes::subscribed::name` | Prenumererar | Prenumererar |
| `component::twitch::entity::sensor::channel::state_attributes::subscription_is_gifted::name` | Prenumerationen är en gåva | Prenumerationen har getts bort |
| `component::twitch::entity::sensor::channel::state_attributes::viewers::name` | Tittare | Tittare |
| `component::slide_local::options::step::init::data_description::invert_position` | Inverterar positionen för ditt Slide-skydd. | Vänder på Slide-persiennens positionsvisning. |
| `component::ohme::config::step::user::description` | Konfigurera ditt Ohme-konto. Om du har registrerat dig för Ohme med ett tredjepartskonto som Google, vänligen återställ ditt lösenord via Ohme innan du konfigurerar denna integration. | Konfigurera ditt Ohme-konto. Om du registrerade dig hos Ohme med ett tredjepartskonto, till exempel Google, måste du återställa lösenordet via Ohme innan du konfigurerar integrationen. |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`.

Kanonisk HA-TMX validerad med 63,090 enheter. SHA-256: `981f61fe08cb11b3dfded6c70df7b3af2e9ce1e387a953e08b40977b91576695`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 438**. Detta är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
