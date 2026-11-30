# Home Assistant Core – granskning av Lokalise-batch 0239

**Datum:** 2026-11-30  
**Källa:** Home Assistant Core `45570187c1096169efe67aad1dcf0890aef6f935`  
**Köpositioner:** råindexpositioner 29 198–29 317.

## Omfattning och kontroller

- 120 poster granskades: 77 direkta strängar, 34 referenser och 0 tidigare dokumentade nycklar vars källväg saknas i aktuell Core.
- 31 poster hade tidigare rapportspår; de matchades via fullständig nyckel.
- Alla 34 referenser verifierades live mot 24 unika ägare.
- 25 korrigeringar sparades i Lokalise och API-lästes tillbaka. Inga tomma mål, pluralformer eller platshållaravvikelser.

## Korrigeringar sparade och API-lästa tillbaka

| Fullständig nyckel | Före | Efter |
|---|---|---|
| `component::squeezebox::entity::sensor::info_total_albums::unit_of_measurement` | album | album |
| `component::iron_os::entity::number::keep_awake_pulse_delay::name` | Fördröjning för vakenhållningspuls | Fördröjning för väckningspuls |
| `component::iron_os::entity::number::keep_awake_pulse_duration::name` | Varaktighet för vakenhållningspuls | Längd på väckningspuls |
| `component::iron_os::entity::number::keep_awake_pulse_power::name` | Intensitet för vakenhållningspuls | Effekt för väckningspuls |
| `component::powerfox::config::step::user::description` | Anslut till ditt Powerfox-konto för att få information om din energi-, värme- eller vattenförbrukning. | Anslut till ditt Powerfox-konto för att se uppgifter om din el-, värme- eller vattenförbrukning. |
| `component::powerfox::entity::sensor::energy_usage_high_tariff::name` | Energianvändning hög tariff | Energiförbrukning, högpristaxa |
| `component::powerfox::entity::sensor::energy_usage_low_tariff::name` | Energianvändning låg tariff | Energiförbrukning, lågpristaxa |
| `component::powerfox::entity::sensor::energy_return::name` | Energiåterföring | Återmatad energi |
| `component::onkyo::config::step::eiscp_discovery::data_description::device` | Välj den receiver som ska konfigureras. | Välj den receiver som ska konfigureras. |
| `component::onkyo::config::step::manual::data_description::host` | Värdnamn eller IP-adress för receivern. | Värdnamn eller IP-adress till receivern. |
| `component::onkyo::options::step::init::data_description::max_volume` | Maximal volymgräns i procent. Detta kommer att koppla Home Assistants maximala volym till detta värde på mottagaren, dvs. om du ställer in detta på 50 %, kommer inställningen av volymen till 100 % i Home Assistant att göra att volymen på mottagaren ställs in på 50 % av dess maximala värde. | Högsta volymgräns i procent. Det här värdet kopplas till Home Assistants maxvolym. Om du till exempel anger 50 % här ställs receiverns volym in på 50 % av max när du ställer in volymen på 100 % i Home Assistant. |
| `component::bring::config::abort::unique_id_mismatch` | Inloggningsuppgifterna hör till ett annat konto. Autentisera det tidigare konfigurerade kontot på nytt. | Inloggningsuppgifterna tillhör ett annat konto. Autentisera det tidigare konfigurerade kontot på nytt. |
| `component::plugwise::config::step::user::data_description::port` | Som standard använder din Smile port 80, du ska normalt inte behöva ändra detta. | Din Smile använder port 80 som standard. Vanligtvis behöver du inte ändra den. |
| `component::plugwise::config::step::user::data_description::username` | Standard är `smile`, eller `stretch` för den äldre Stretch. | Standardvärdet är `smile`, eller `stretch` för den äldre Stretch-modellen. |
| `component::home_connect::exceptions::execute_command::message` | Fel vid kommando {command}: {error} | Det gick inte att köra kommandot {command}: {error} |
| `component::home_connect::exceptions::set_options_active_program::message` | Fel när alternativ ställdes in för det aktiva programmet: {error} | Det gick inte att ställa in alternativen för det aktiva programmet: {error} |
| `component::home_connect::exceptions::set_options_selected_program::message` | Fel när alternativ ställdes in för det valda programmet: {error} | Det gick inte att ställa in alternativen för det valda programmet: {error} |
| `component::palazzetti::entity::number::combustion_power::name` | Förbränningskraft | Förbränningseffekt |
| `component::plugwise::exceptions::data_incomplete_or_missing::message` | Data är ofullständig eller saknas. | Data saknas eller är ofullständiga. |
| `component::plugwise::exceptions::error_communicating_with_api::message` | Fel vid kommunikation med API: {error}. | Fel vid kommunikation med API:et: {error}. |
| `component::ituran::config::error::invalid_otp` | OTP ogiltig | Engångskoden är ogiltig. |
| `component::ituran::config::step::user::data_description::id_or_passport` | Det statliga ID- eller passnummer som du angav när du registrerade dig hos Ituran. | Det nationella ID- eller passnummer du angav när du registrerade dig hos Ituran. |
| `component::ituran::config::step::user::data_description::phone_number` | Det mobiltelefonnummer som du angav när du registrerade dig hos Ituran. Ett engångslösenord kommer att skickas till detta mobilnummer. | Mobilnumret du angav när du registrerade dig hos Ituran. En engångskod skickas till det här numret. |
| `component::ituran::exceptions::auth_error::message` | Det gick inte att autentisera med Ituran-tjänsten, vänligen autentisera integrationen igen. | Det gick inte att autentisera med Ituran-tjänsten. Autentisera integrationen på nytt. |
| `component::cambridge_audio::config::abort::wrong_device` | Denna Cambridge Audio-enhet matchar inte den befintliga enhetens ID. Kontrollera att du har angett rätt IP-adress. | Cambridge Audio-enheten har inte samma enhets-ID som den befintliga enheten. Kontrollera att du har angett rätt IP-adress. |

## Uppföljning

0 historiska nycklar saknar källväg i aktuell Core; se `review.json`.

Kanonisk HA-TMX validerad med 62,989 enheter. SHA-256: `6516c5204350af7a1882adf56189e7a16949f97b283c792a2c2cf56a900d0dd8`. Rapport/granskningsunderlag till `yeager/translations`; enbart TM/TMX till `yeager/swedish-tm`.

Nästa råindexposition: **29 318**. Det är inte ett antal återstående ogranskade nycklar; total kvar-räkning kräver full nyckelavstämning.
