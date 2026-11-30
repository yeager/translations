# Home Assistant Core – radgranskning, batch 155

Datum: 2026-11-30  |  Lokalise-positioner 19118–19237  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 65 aktiva källmatchningar, 23 referenser och 32 tidigare rapporterade nycklar utan aktuell källväg. Alla referenser matchar sina mål. 20 ändringar sparades och lästes tillbaka via API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::reolink::entity::number::ai_animal_delay::name | AI animal delay | AI djur fördröjning | Fördröjning vid AI-detektering av djur | Gör tydligt vad fördröjningen gäller; den nuvarande ordställningen är svårtolkad. |
| component::roborock::config::step::reauth_confirm::description | The Roborock integration needs to re-authenticate your account | Roborock-integrationen behöver autentisera ditt konto på nytt | Roborock-integrationen måste autentisera ditt konto på nytt. | Naturligare verbval för kontoinloggning. |
| component::overkiz::config::error::developer_mode_disabled | Developer Mode disabled. Activate the Developer Mode of your Somfy TaHoma box first. | Utvecklarläget är inaktiverat. Aktivera först utvecklingsläget för din Somfy TaHoma-box. | Utvecklarläget är inaktiverat. Aktivera först utvecklarläget för din Somfy TaHoma-box. | Använder samma svenska term för Developer Mode i båda satserna. |
| component::overkiz::config::step::cloud::description | Enter your credentials. | Ange dina autentiseringsuppgifter för applikationen. | Ange dina inloggningsuppgifter. | Källan nämner inte någon applikation; den befintliga texten lägger till information. |
| component::netatmo::services::clear_temperature_setting::description | Clears any temperature setting for a Netatmo climate device reverting it to the current preset or schedule. | Raderar alla temperaturinställningar för en Netatmo klimatenhet och återställer den till aktuell förinställning eller schema. | Rensar eventuell temperaturinställning för en Netatmo-klimatenhet och återgår till det aktuella förinställda läget eller schemat. | ”Any” betyder eventuell, inte alla; gör också återgången tydligare. |
| component::netatmo::services::clear_temperature_setting::name | Clear temperature setting | Rensa temperaturinställning | Rensa temperaturinställningen | Bestämd form är naturligare för en befintlig inställning. |
| component::netatmo::services::set_temperature_with_end_datetime::fields::end_datetime::description | Date & time the target temperature will be active until. | Datum och tid som måltemperaturen ska vara aktiv fram till. | Datum och tid till och med vilka måltemperaturen ska gälla. | Idiomatisk beskrivning av slutdatum och sluttid. |
| component::netatmo::services::set_temperature_with_end_datetime::name | Set temperature with end date & time | Ställ in temperatur med slutdatum och -tid | Ställ in temperatur till ett slutdatum och en sluttid | Rättar den otydliga konstruktionen ”med slutdatum och -tid”. |
| component::netatmo::services::set_temperature_with_time_period::description | Sets the target temperature for a Netatmo climate device with time period. | Ställer in måltemperaturen för en Netatmo-klimatenhet med tidsperiod. | Ställer in måltemperaturen för en Netatmo-klimatenhet under en angiven tidsperiod. | Rättar saknat obestämt artikelled. |
| component::netatmo::services::set_temperature_with_time_period::name | Set temperature with time period | Ställ in temperatur med tidsperiod | Ställ in temperatur för en tidsperiod | Naturligare tjänstenamn. |
| component::pvpc_hourly_pricing::config::step::api_token::description | To use the extended API you must request a personal token by mailing to {mail_to_link}. | För att använda det utökade API:et måste du begära en personlig token genom att skicka ett mail till {mail_to_link}. | För att använda det utökade API:et måste du begära en personlig token genom att skicka ett mejl till {mail_to_link}. | Rättar svensk stavning av mejl och behåller länksplatshållaren. |
| component::surepetcare::config::step::reauth_confirm::description | Re-authenticate by entering password for {username} | Autentisera på nytt genom att ange lösenord för {username} | Ange lösenordet för {username} för att autentisera på nytt. | Naturligare svensk ordföljd; platshållaren bevaras. |
| component::vicare::entity::binary_sensor::domestic_hot_water_charging::name | DHW charging | Varmvatten laddning | Varmvattenladdning | Rättar svensk sammanskrivning. |
| component::vicare::entity::binary_sensor::domestic_hot_water_circulation_pump::name | DHW circulation pump | Varmvatten cirkulationspump | Varmvattencirkulationspump | Rättar svensk sammanskrivning. |
| component::vicare::entity::binary_sensor::domestic_hot_water_pump::name | DHW pump | Varmvatten pump | Varmvattenpump | Rättar svensk sammanskrivning. |
| component::vicare::entity::climate::heating::name | Heating | Värmer | Uppvärmning | En klimatentitet benämns naturligt med substantivet uppvärmning, inte verbformen värmer. |
| component::vicare::entity::sensor::buffer_main_temperature::name | Buffer main temperature | Temperatur i buffertens mitt | Temperatur i bufferttankens mitt | Tydligare benämning av mätpunkten än ”buffertens mitt”. |
| component::reolink::services::ptz_move::description | Moves the camera with a specific speed. | Vrider kameran med en specificerad hastighet. | Flyttar kameran med angiven hastighet. | Naturligare beskrivning av PTZ-rörelsen. |
| component::reolink::services::ptz_move::fields::speed::description | PTZ move speed. | PTZ-rörelsehastighet. | Hastighet för PTZ-rörelsen. | Naturligare svensk ordföljd. |
| component::homeassistant::exceptions::config_validation_err::message | Invalid config for integration {domain} at {config_file}, line {line}: {error}. | Ogiltig konfiguration för integration {domain} på {config_file}, rad {line}: {error}. Kontrollera loggarna för mer information. | Ogiltig konfiguration för integrationen {domain} i filen {config_file}, rad {line}: {error}. Kontrollera loggarna för mer information. | Svensk idiomatik: en konfiguration finns i en fil. |

## Verktyg och TM

- `svlang` skrivregler/anglicism: inga fynd. Hunspell utan okända svenska ord efter uppdatering; 19/19 tester passerade. Ordlistan fick Somfy/TaHoma-namn efter verifiering.
- Home Assistant Core-TMX validerad: 58 686 enheter (57 503 Lokalise-ID, 1 183 äldre källnycklar).
- `is_reviewed` kan inte sättas med nuvarande API-roll (tidigare HTTP 403); måltexterna är sparade och återlästa.
- 32 historiska nycklar utan aktiv källväg lämnades oförändrade; de är redan dokumenterade.
