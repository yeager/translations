# Home Assistant Core – granskning 0258-position-31478-31597

Datum 2026-12-01. Lokalise-råindex 31 478–31 597 (inte kvar-räkning).

## Omfattning och historik

- Alla 120 poster jämfördes mot aktuell Core-källa, Lokalise och tidigare rapporter. Samtliga hade tidigare radgranskats. 13 måltexter hade ändrats sedan föregående snapshot; de kontrollerades på nytt. Inga engelska källtexter hade ändrats.
- 94 aktiva direkta strängar, 16 referenser och 10 äldre källvägar utan aktuell Core-nod. Samtliga 10 saknade vägar är tidigare dokumenterade och uteslutna ur verifierad TM.
- De 13 ändrade målen var två redan godkända formuleringar för `already_in_progress`, tio DSMR-termer och mediespelarens `media_content_id`-beskrivning. Nuvarande texter är korrekta och lämnades orörda.
- Inga ändringar behövde skickas till Lokalise. Alla 110 aktiva mål verifierades via API; tomma: 0, pluralposter: 0, platshållarmismatchar: 0. Alla 16 referenser matchade sina 13 live-ägare.
- `svlang natural`: samtliga 12 stickprov 10/10. Hunspell flaggade endast DSMR:s protokollkvadranter Q1–Q4; dessa är avsiktliga etiketter.
- TMX XML-validerad, med unika translation-ID:n: 64256 poster, SHA-256 `ac1f2ec632fe9093966f50ecefcb81c034968abee3d609fe8a81c34e36fb04f7`.

## Ändrade måltexter sedan snapshot

| Fullständig nyckel | Tidigare text | Aktuell granskad text | Motivering |
|---|---|---|---|
| `component::iometer::config::abort::already_in_progress` | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Kontrollerad mot aktuell källa och sammanhang; den uppdaterade lydelsen är korrekt. |
| `component::bring::config::error::already_in_progress` | Detta konfigureras redan. Slutför den befintliga konfigurationen innan du börjar igen. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Kontrollerad mot aktuell källa och sammanhang; den uppdaterade lydelsen är korrekt. |
| `component::dsmr::entity::sensor::electricity_reactive_exported_total::name` | Exporterad reaktiv el (totalt) | Total exporterad reaktiv energi | Aktuell källa och sensorkontext avser ackumulerad reaktiv energi; den ändrade formuleringen är mer precis. |
| `component::dsmr::entity::sensor::electricity_reactive_imported_total::name` | Importerad reaktiv el (totalt) | Total importerad reaktiv energi | Aktuell källa och sensorkontext avser ackumulerad reaktiv energi; den ändrade formuleringen är mer precis. |
| `component::dsmr::entity::sensor::electricity_reactive_total_q1::name` | Reaktiv el (Q1) | Reaktiv energi (Q1) | Q1–Q4 är DSMR:s kvadrantbeteckningar; sensorerna mäter reaktiv energi. |
| `component::dsmr::entity::sensor::electricity_reactive_total_q2::name` | Reaktiv el (Q2) | Reaktiv energi (Q2) | Q1–Q4 är DSMR:s kvadrantbeteckningar; sensorerna mäter reaktiv energi. |
| `component::dsmr::entity::sensor::electricity_reactive_total_q3::name` | Reaktiv el (Q3) | Reaktiv energi (Q3) | Q1–Q4 är DSMR:s kvadrantbeteckningar; sensorerna mäter reaktiv energi. |
| `component::dsmr::entity::sensor::electricity_reactive_total_q4::name` | Reaktiv el (Q4) | Reaktiv energi (Q4) | Q1–Q4 är DSMR:s kvadrantbeteckningar; sensorerna mäter reaktiv energi. |
| `component::dsmr::entity::sensor::fuse_threshold_l1::name` | Säkringströskel på L1 | Säkringsgräns L1 | Mätvärdet är en strömsensor och anger säkringsgränsen för fas L1; motsvarande L2/L3 är parallella. |
| `component::dsmr::entity::sensor::fuse_threshold_l2::name` | Säkringströskel på L2 | Säkringsgräns L2 | Mätvärdet är en strömsensor och anger säkringsgränsen för fas L2; motsvarande L1/L3 är parallella. |
| `component::dsmr::entity::sensor::fuse_threshold_l3::name` | Säkringströskel på L3 | Säkringsgräns L3 | Mätvärdet är en strömsensor och anger säkringsgränsen för fas L3; motsvarande L1/L2 är parallella. |
| `component::dsmr::entity::sensor::instantaneous_power_factor_total::name` | Momentan effektfaktor (total) | Momentan effektfaktor (totalt) | ”Totalt” anger den sammanlagda effektsfaktorn; formen granskades mot svenskt adverbbruk. |
| `component::media_player::services::browse_media::fields::media_content_id::description` | ID:t för innehållet att bläddra bland. Integrationsberoende. | ID för innehållet du vill bläddra bland. Beror på integrationen. | Gör instruktionen idiomatisk och behåller betydelsen att ID-formatet beror på integrationen. |

## Äldre nycklar utan aktuell källnod

- `component::iometer::config::abort::already_in_progress` — `This is already being configured. Finish the existing configuration before starting again.` → `Konfigurationen pågår redan. Slutför den innan du startar en ny.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::linear_garage_door::issues::deprecated_integration::description` — `The Linear Garage Door integration will be removed as it has been replaced by the [Nice G.O.]({nice_go}) integration. Please migrate to the new integration.

To resolve this issue, please remove all Linear Garage Door entries from your configuration and add the new Nice G.O. integration. [Click here to see your existing Linear Garage Door integration entries]({entries}).` → `Linear Garage Door-integrationen kommer att tas bort eftersom den har ersatts av [Nice G.O.]({nice_go})-integrationen. Migrera till den nya integrationen.

För att lösa problemet tar du bort alla Linear Garage Door-poster från din konfiguration och lägger till den nya Nice G.O.-integrationen. [Klicka här för att se dina befintliga integrationsposter för Linear Garage Door]({entries}).`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::linear_garage_door::issues::deprecated_integration::title` — `The Linear Garage Door integration will be removed` → `Linear Garage Door-integrationen kommer att tas bort`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::bring::config::abort::reconfigure_successful` — `Reconfiguration was successful` → `Omkonfigureringen lyckades`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::bring::config::error::already_in_progress` — `This is already being configured. Finish the existing configuration before starting again.` → `Konfigurationen pågår redan. Slutför den innan du startar en ny.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::flexit_bacnet::entity::switch::fireplace_mode::name` — `Fireplace mode` → `Läge för eldstad`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::home_connect::config::abort::reauth_successful` — `Re-authentication was successful` → `Återautentisering lyckades`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::pglab::config::abort::single_instance_allowed` — `Already configured. Only a single configuration is possible.` → `Redan konfigurerad. Endast en konfiguration kan göras.`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::kitchen_sink::config_subentries::entity::title` — `Add entity` → `Lägg till entitet`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.
- `component::dsmr::entity::sensor::frequency::name` — `Frequency` → `Frekvens`; historiskt dokumenterad, aktuell Core-nod saknas och den är utelämnad ur verifierad TM.

## Radspårning

Fullständiga nycklar, livevärden, historikmatchning, referensägare och API-readback finns i snapshot, precheck, review-JSON och manifest bredvid rapporten.
