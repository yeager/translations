# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 939333838 | `component::template::config::step::binary_sensor::sections::additional_options::data::delay_off` | Delay off | Fördröjning vid avstängning | Fördröjning för av |
| 939333839 | `component::template::config::step::binary_sensor::sections::additional_options::data::delay_on` | Delay on | Fördröjning vid påslagning | Fördröjning för på |
| 939333840 | `component::template::config::step::binary_sensor::sections::additional_options::data_description::delay_off` | The amount of time the template state must not be met before this sensor switches to `off`. | Hur länge villkoret i mallen måste vara ouppfyllt innan sensorn växlar till `off`. | Tiden som malltillståndet måste vara ouppfyllt innan sensorn växlar till `off`. |
| 939333841 | `component::template::config::step::binary_sensor::sections::additional_options::data_description::delay_on` | The amount of time the template state must be met before this sensor switches to `on`. | Hur länge villkoret i mallen måste vara uppfyllt innan sensorn växlar till `on`. | Tiden som malltillståndet måste vara uppfyllt innan sensorn växlar till `on`. |
| 939333842 | `component::template::options::step::binary_sensor::sections::additional_options::data::delay_off` | Delay off | Fördröjning vid avstängning | Fördröjning för av |
| 939333843 | `component::template::options::step::binary_sensor::sections::additional_options::data::delay_on` | Delay on | Fördröjning vid påslagning | Fördröjning för på |
| 939333844 | `component::template::options::step::binary_sensor::sections::additional_options::data_description::delay_off` | The amount of time the template state must not be met before this sensor switches to `off`. | Hur länge villkoret i mallen måste vara ouppfyllt innan sensorn växlar till `off`. | Tiden som malltillståndet måste vara ouppfyllt innan sensorn växlar till `off`. |
| 939333845 | `component::template::options::step::binary_sensor::sections::additional_options::data_description::delay_on` | The amount of time the template state must be met before this sensor switches to `on`. | Hur länge villkoret i mallen måste vara uppfyllt innan sensorn växlar till `on`. | Tiden som malltillståndet måste vara uppfyllt innan sensorn växlar till `on`. |
| 939390661 | `component::environment_canada::services::get_precipitation_forecast::description` | Retrieves the precipitation forecast series from the selected weather service. | Hämtar tidsserien med nederbördsprognosen från den valda vädertjänsten. | Hämtar serien med nederbördsprognoser från den valda vädertjänsten. |
| 939390665 | `component::environment_canada::services::get_precipitation_forecast::fields::future_minutes::name` | Future minutes | Minuter framåt | Framtida minuter |
| 939390667 | `component::environment_canada::services::get_precipitation_forecast::fields::hourly_hours::name` | Hourly hours | Antal timmar i timserien | Timserie i timmar |
| 939390669 | `component::environment_canada::services::get_precipitation_forecast::fields::past_minutes::name` | Past minutes | Minuter bakåt | Tidigare minuter |
| 939426346 | `component::threema::config::step::credentials::data_description::api_secret` | Secret you received from Threema | API-hemligheten du fick från Threema | Hemlighet som du fick från Threema |
| 939426348 | `component::threema::config::step::credentials::data_description::private_key` | Private key as hex string (64 characters). A 'private:' prefix, as used by Threema's key export tools, is accepted and stripped automatically. Leave empty for simple (non-E2E) mode. | Privat nyckel i hexadecimalt format (64 tecken). Prefixet 'private:', som används av Threemas verktyg för nyckelexport, accepteras och tas bort automatiskt. Lämna tomt för enkelt läge utan E2E. | Privat nyckel som hexsträng (64 tecken). Prefixet 'private:', som används av Threemas verktyg för nyckelexport, accepteras och tas bort automatiskt. Lämna tomt för enkelt läge utan E2E. |
| 939426349 | `component::threema::config::step::credentials::data_description::public_key` | Never stored — only checked once against the private key above to catch copy-paste mistakes. Paste the public key you registered at gateway.threema.ch (a 'public:' prefix is accepted). | Lagras aldrig. Kontrolleras endast en gång mot den privata nyckeln ovan för att upptäcka misstag när du kopierar och klistrar in. Klistra in den offentliga nyckel som du registrerat på gateway.threema.ch (prefixet 'public:' accepteras). | Lagras aldrig. Kontrolleras endast en gång mot den privata nyckeln ovan för att fånga kopierings- och inklistringsmisstag. Klistra in den offentliga nyckeln som du registrerade på gateway.threema.ch (prefixet 'public:' accepteras). |
| 939426351 | `component::threema::config::step::credentials::title` | Gateway credentials | Inloggningsuppgifter för Gateway | Gateway-inloggningsuppgifter |
| 939426352 | `component::threema::config::step::setup_new::description` | Your keys have been generated. Save them now before continuing!

Public key: `{public_key}`
Private key: `{private_key}`

When registering at gateway.threema.ch, paste the public key as shown above. Store the private key securely — it cannot be recovered. | Nycklarna har genererats. Spara dem nu innan du fortsätter!

Offentlig nyckel: `{public_key}`
Privat nyckel: `{private_key}`

När du registrerar dig på gateway.threema.ch klistrar du in den offentliga nyckeln enligt ovan. Förvara den privata nyckeln säkert. Den går inte att återställa. | Nycklarna har genererats. Spara dem innan du fortsätter!

Offentlig nyckel: `{public_key}`
Privat nyckel: `{private_key}`

När du registrerar dig på gateway.threema.ch klistrar du in den offentliga nyckeln enligt ovan. Förvara den privata nyckeln säkert. Den går inte att återställa. |
| 939426369 | `component::threema::exceptions::send_error::message` | Error sending message: {error} | Det gick inte att skicka meddelandet: {error} | Fel vid skickande av meddelande: {error} |
| 939426380 | `component::theben_conexa::config::step::user::data_description::host` | The IP of your smartmeter gateway provided by your power grid operator | IP-adressen till gatewayen för den smarta elmätaren, som du fått från elnätsoperatören. | IP-adressen till smartmätargatewayen från nätägaren |
| 939426383 | `component::theben_conexa::config::step::user::description` | As a prerequisite you must be able to log in to your smartmeter gateway from a web browser via `https://[IP of your gateway]`. | Du måste kunna logga in på gatewayen för den smarta elmätaren i en webbläsare via `https://[IP-adressen för din gateway]`. | Du måste kunna logga in på smartmätargatewayen i en webbläsare via `https://[IP-adressen för din gateway]`. |
| 939515315 | `component::knx::config_panel::dpt::options::1_013` | Dimming send style | Sändningsmetod för dimning | Sändstil för dimning |
| 939543118 | `component::xbox::entity::image::branded_key_art::name` | Branded key art | Nyckelbild med Xbox-logotyp | Varumärkt nyckelbild |
| 939543119 | `component::xbox::entity::image::feature_promotional_square_art::name` | Feature promotional square art | Kvadratisk kampanjbild med spelogotyp | Kvadratisk kampanjbild för funktion |
| 939543121 | `component::xbox::entity::image::super_hero_art::name` | Superhero art | Spelbild utan text | Superhjältebild |

Nästa aktiva nyckel-ID: **939333838**. Aktiv granskning återstår för **371** delta-poster; **2568** matchar tidigare granskningar och **370** har följdgranskats.
