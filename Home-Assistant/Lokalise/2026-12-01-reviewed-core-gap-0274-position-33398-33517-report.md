# Home Assistant Core – granskning 0274 (position 33 398–33 517)

Datum 2026-12-01. Råpositioner i Lokalise.

## Omfattning och kontroller

- 120/120 poster granskade mot live-Lokalise, Core-källa (`45570187c1096169efe67aad1dcf0890aef6f935`), rapporthistorik och svensk måltext. 90 direkta källmatchningar och 30 referenser; inga källsaknade poster.
- Alla 30 referenser matchar sina liveägare på engelska och svenska.
- 57 mål skiljde sig från snapshots och granskades på nytt. Fyra ändringar sparades i Lokalise och API-lästes tillbaka.
- Tomma mål, pluralposter och platshållarmismatchar: 0.
- 90 direkta aktiva mål markerades verifierade (`is_unverified=false`) med API GET-readback.
- Hunspell flaggor: `GIOS-API`, `IMGW-PIB-API`, `device`, `entity`, `entry`, `error`, `name`; API-/källnyckelord och variabelnamn.
- TMX parsades: 64284 enheter, 0 duplicerade ID:n, SHA-256 `c9fb87d21e882076275d4ca8c2aa0e3914497e1105b09d728aaca10c2cc5eef1`. `swedish-tm` uppdateras endast med TMX; rapport och evidens sparas i `translations`.

## Ändringar sparade i Lokalise

| Fullständig nyckel | Tidigare text | Ny text | Motivering |
|---|---|---|---|
| `component::squeezebox::entity::button::bass_down::name` | Sänk basen. | Sänk basen | Knapp-/åtgärdsnamn ska inte ha meningsavslutande punkt; behåller kort imperativ formulering. |
| `component::squeezebox::entity::button::bass_up::name` | Höj basen. | Höj basen | Knapp-/åtgärdsnamn ska inte ha meningsavslutande punkt; behåller kort imperativ formulering. |
| `component::squeezebox::entity::button::brightness_down::name` | Sänk ljusstyrkan. | Sänk ljusstyrkan | Knapp-/åtgärdsnamn ska inte ha meningsavslutande punkt; behåller kort imperativ formulering. |
| `component::squeezebox::entity::button::brightness_up::name` | Höj ljusstyrkan. | Höj ljusstyrkan | Knapp-/åtgärdsnamn ska inte ha meningsavslutande punkt; behåller kort imperativ formulering. |

## 57 historiskt ändrade måltexter granskade

| Fullständig nyckel | Tidigare måltext(er) | Nuvarande granskade text | Kommentar |
|---|---|---|---|
| `component::vodafone_station::config::step::user::data_description::password` | Lösenordet för din Vodafone-station. / Lösenordet till din Vodafone Station. | Lösenordet till din Vodafone Station. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::vodafone_station::config::step::user::data_description::username` | Användarnamnet för din Vodafone-station. / Användarnamnet till din Vodafone Station. | Användarnamnet till din Vodafone Station. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::vodafone_station::options::step::init::data_description::consider_home` | Antal sekunder från det att en enhet kopplas från nätverket till dess att den markeras som borta. / Antalet sekunder att vänta tills en enhet markeras som inte hemma efter att den kopplats från nätverket. | Antal sekunder från det att en enhet kopplas från nätverket till dess att den markeras som borta. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::imgw_pib::exceptions::cannot_connect::message` | Ett fel uppstod vid anslutning till IMGW-PIB-API:et för {entry}: {error} / Ett fel uppstod vid anslutningen till IMGW-PIB API för {entry}: {error} | Ett fel uppstod vid anslutning till IMGW-PIB-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::imgw_pib::exceptions::update_error::message` | Ett fel uppstod när data hämtades från IMGW-PIB API för {entry}: {error} / Ett fel uppstod när data hämtades från IMGW-PIB-API:et för {entry}: {error} | Ett fel uppstod när data hämtades från IMGW-PIB-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::reolink::issues::password_too_long::description` | Lösenordet för "{name}" är längre än 31 tecken och fungerar inte längre med Reolink-API:et. Ändra det i Reolink-appen eller -klienten till ett lösenord kortare än 32 tecken. Ange sedan det nya lösenordet i flödet för återautentisering av Reolink i Home Assistant så att du kan fortsätta använda integrationen. Den senaste versionen av Reolink-appen eller -klienten har också en lösenordsgräns på 31 tecken. / Lösenordet för "{name}" är längre än 31 tecken och är inte längre kompatibelt med Reolink-API:et. Ändra lösenordet i Reolink-appen eller -klienten till ett lösenord som är kortare än 32 tecken. När du har ändrat lösenordet anger du det nya lösenordet i Reolinks återautentiseringsflöde för att fortsätta använda integrationen. Den senaste versionen av Reolink-appen eller -klienten har också en lösenordsgräns på 31 tecken. | Lösenordet för "{name}" är längre än 31 tecken och fungerar inte längre med Reolink-API:et. Ändra det i Reolink-appen eller -klienten till ett lösenord kortare än 32 tecken. Ange sedan det nya lösenordet i flödet för återautentisering av Reolink i Home Assistant så att du kan fortsätta använda integrationen. Den senaste versionen av Reolink-appen eller -klienten har också en lösenordsgräns på 31 tecken. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::roborock::exceptions::update_data_fail::message` | Det gick inte att uppdatera data. / Misslyckades med att uppdatera data | Det gick inte att uppdatera data. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::gios::exceptions::cannot_connect::message` | Ett fel uppstod vid anslutning till GIOS API för {entry}: {error} / Ett fel uppstod vid anslutning till GIOS-API:et för {entry}: {error} | Ett fel uppstod vid anslutning till GIOS-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::gios::exceptions::update_error::message` | Ett fel uppstod när data hämtades från GIOS API för {entry}: {error} / Ett fel uppstod när data hämtades från GIOS-API:et för {entry}: {error} | Ett fel uppstod när data hämtades från GIOS-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::squeezebox::entity::button::bass_down::name` | Bas ner / Sänk basen. | Sänk basen. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::squeezebox::entity::button::bass_up::name` | Bas upp / Höj basen. | Höj basen. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::squeezebox::entity::button::brightness_down::name` | Ljusstyrka ner / Sänk ljusstyrkan. | Sänk ljusstyrkan. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::squeezebox::entity::button::brightness_up::name` | Höj ljusstyrkan. / Ljusstyrka upp | Höj ljusstyrkan. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::nextdns::exceptions::auth_error::message` | Autentiseringen misslyckades för {entry}, uppdatera din API-nyckel / Autentiseringen misslyckades för {entry}. Uppdatera din API-nyckel. | Autentiseringen misslyckades för {entry}. Uppdatera din API-nyckel. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::nextdns::exceptions::cannot_connect::message` | Ett fel uppstod vid anslutning till NextDNS API för {entry}: {error} / Ett fel uppstod vid anslutning till NextDNS-API:et för {entry}: {error} | Ett fel uppstod vid anslutning till NextDNS-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::nextdns::exceptions::method_error::message` | Ett fel uppstod när NextDNS API-metoden anropades för {entity}: {error} / Ett fel uppstod när metoden anropades via NextDNS-API:et för {entity}: {error} | Ett fel uppstod när metoden anropades via NextDNS-API:et för {entity}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::nextdns::exceptions::update_error::message` | Ett fel uppstod när data hämtades från NextDNS-API:et för {entry}: {error} / Ett fel uppstod vid hämtning av data från NextDNS API för {entry}: {error} | Ett fel uppstod när data hämtades från NextDNS-API:et för {entry}: {error} | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_20` | 20 °C för kläder / 20 ºC kläder | 20 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_30` | 30 °C för kläder / 30 ºC kläder | 30 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_40` | 40 °C för kläder / 40 ºC kläder | 40 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_50` | 50 °C för kläder / 50 ºC kläder | 50 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_60` | 60 °C för kläder / 60 ºC kläder | 60 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_70` | 70 °C för kläder / 70 ºC kläder | 70 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_80` | 80 °C för kläder / 80 ºC kläder | 80 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::entity::select::washer_temperature::state::laundry_care_washer_enum_type_temperature_g_c_90` | 90 °C för kläder / 90 ºC kläder | 90 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_20` | 20 °C för kläder / 20 ºC kläder | 20 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_30` | 30 °C för kläder / 30 ºC kläder | 30 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_40` | 40 °C för kläder / 40 ºC kläder | 40 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_50` | 50 °C för kläder / 50 ºC kläder | 50 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_60` | 60 °C för kläder / 60 ºC kläder | 60 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_70` | 70 °C för kläder / 70 ºC kläder | 70 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_80` | 80 °C för kläder / 80 ºC kläder | 80 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::home_connect::selector::washer_temperature::options::laundry_care_washer_enum_type_temperature_g_c_90` | 90 °C för kläder / 90 ºC kläder | 90 °C för kläder | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::shelly::exceptions::device_communication_action_error::message` | Ett kommunikationsfel uppstod när åtgärden för {entity} på enheten {device} anropades. / Fel i enhetskommunikationen uppstod vid anrop av åtgärd för {entity} på {device} | Ett kommunikationsfel uppstod när åtgärden för {entity} på enheten {device} anropades. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::shelly::exceptions::rpc_call_action_error::message` | Ett RPC-fel uppstod när åtgärden för {entity} på enheten {device} anropades. / RPC-anropsfel inträffade vid anrop av åtgärd för {entity} för {device} | Ett RPC-fel uppstod när åtgärden för {entity} på enheten {device} anropades. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::webdav::config::error::invalid_method` | Servern stöder inte de metoder som krävs. Kontrollera att du har rätt URL. Kontakta din leverantör för att få rätt URL. / Servern stöder inte de metoder som krävs. Kontrollera webbadressen. Kontakta leverantören för att få rätt webbadress. | Servern stöder inte de metoder som krävs. Kontrollera webbadressen. Kontakta leverantören för att få rätt webbadress. | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::double` | Dubbel / Dubbeltryck | Dubbeltryck | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down` | Nedtryckt / Ner | Nedtryckt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_2x` | Nedtryckt 2 gånger / Ner 2x | Nedtryckt 2 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_3x` | Nedtryckt 3 gånger / Ner 3x | Nedtryckt 3 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_4x` | Nedtryckt 4 gånger / Ner 4x | Nedtryckt 4 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_5x` | Nedtryckt 5 gånger / Ner 5x | Nedtryckt 5 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_6x` | Nedtryckt 6 gånger / Ner 6x | Nedtryckt 6 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::down_hold` | Håll nere / Hålls nedtryckt | Hålls nedtryckt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::held` | Hålls / Hålls intryckt | Hålls intryckt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::pushed_2x` | Tryckt 2 gånger / Tryckt 2x | Tryckt 2 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::pushed_3x` | Tryckt 3 gånger / Tryckt 3x | Tryckt 3 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::pushed_4x` | Tryckt 4 gånger / Tryckt 4x | Tryckt 4 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::pushed_5x` | Tryckt 5 gånger / Tryckt 5x | Tryckt 5 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::pushed_6x` | Tryckt 6 gånger / Tryckt 6x | Tryckt 6 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::swipe_down` | Svep neråt / Svept nedåt | Svept nedåt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::swipe_left` | Svep vänster / Svept åt vänster | Svept åt vänster | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::swipe_right` | Svep höger / Svept åt höger | Svept åt höger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::swipe_up` | Svep uppåt / Svept uppåt | Svept uppåt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::up` | Upp / Upptryckt | Upptryckt | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::up_2x` | Upp 2x / Upptryckt 2 gånger | Upptryckt 2 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |
| `component::smartthings::entity::event::button::state::up_3x` | Upp 3x / Upptryckt 3 gånger | Upptryckt 3 gånger | Kontrollerad mot aktuell källa och sammanhang; behålls. |

## Fortsättning

Nästa råposition: **33 518**. Granskningen fortsätter; fullständig omfattning är inte fastställd.
