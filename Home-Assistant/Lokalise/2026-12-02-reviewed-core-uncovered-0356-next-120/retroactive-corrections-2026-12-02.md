# Home Assistant Core – retroaktiva korrigeringar av batch 0356

Datum: 2026-12-02. De här tio ändringarna upptäcktes när batch 0358 av misstag startades med 0356:s kandidatlista. De är därför dokumenterade som retroaktiva rättelser till redan granskade 0356-nycklar, inte som nya granskade nycklar. Alla tio sparades och lästes tillbaka från Lokalise.

| Fullständig nyckel | Engelsk källtext | Tidigare svenska | Korrigerad svenska | Motivering |
|---|---|---|---|
| `component::homematicip_cloud::exceptions::setup_failed::message` | Error connecting with HomematicIP Cloud | Fel vid anslutning till Homematic IP Cloud | Fel vid anslutning till Homematic IP-molnet. | Normaliserar produktnamnet Homematic IP och gör Cloud till svenskans molnet i felmeddelandet. |
| `component::homematicip_cloud::services::pull_latch::fields::pin::description` | The PIN of the access authorization. Only needed if a PIN is configured for it. | PIN-koden för åtkomstbehörigheten. Behövs bara om en sådan har konfigurerats. | PIN-koden för åtkomstbehörigheten. Behövs bara om en PIN-kod har konfigurerats. | Förtydligar den engelska betydelsen; ”en sådan” syftade oklart på åtkomstbehörigheten i stället för PIN-koden. |
| `component::homewizard::entity::number::status_light_brightness::name` | Status light brightness | Ljusstyrka för statuslampa | Ljusstyrka för statuslampan | Svenskans bestämda form passar namnet på enhetens statuslampa. |
| `component::homewizard::entity::sensor::active_power_average_w::name` | Average demand | Genomsnittlig effekt | Genomsnittlig effektförbrukning | Källfältet är medeleffekt för 15 minuter och enheten är W; effektförbrukning uttrycker detta tydligare än efterfrågan. |
| `component::homewizard::entity::sensor::monthly_power_peak_w::name` | Peak demand current month | Högsta effektbehov denna månad | Högsta effektförbrukning denna månad | Källfältet är en effekt (W), inte ett abstrakt effektbehov; väljer begriplig UI-term. |
| `component::homewizard::entity::sensor::total_liter_m3::name` | Total water usage | Total vattenförbrukning | Total vattenmängd | Sensorvärdet är ackumulerad vattenvolym i m³; ”vattenmängd” undviker att förväxlas med momentan förbrukning. |
| `component::homewizard::entity::switch::switch_lock::name` | Switch lock | Brytarlås | Lås strömbrytaren | Entity slår av/på switch_lock; infinitivfras beskriver kontrollen tydligare än sammansättningen Brytarlås. |
| `component::hp_printer::entity::sensor::scanner_jams::name` | Scanner jams | Pappersstopp i dokumentmataren | Pappersstopp i skannern | Mätaren avser scanner_usage.jam_events; befintlig text pekade felaktigt ut dokumentmataren. |
| `component::hp_printer::entity::sensor::scanner_mispicks::name` | Scanner mispicks | Matningsfel i dokumentmataren | Matningsfel i skannern | Mätaren avser scanner_usage.mispick_events; neutral skanneretikett är korrekt när skannerns matningsmekanism inte specificeras. |
| `component::html5::config::step::user::data_description::vapid_email` | This contact address will be included in the metadata of each notification. | Denna kontaktadress kommer att ingå i metadata för varje meddelande. | Den här kontaktadressen inkluderas i metadata för varje avisering. | Kortar och gör hjälptexten idiomatisk utan att ändra vad som sker med kontaktadressen. |

## Kontroll

- 10/10 Lokalise-översättningar återlästa efter sparning.
- HomeWizard-vattenflöde stämmer med enheten liter/minut; effektsensorerna visar W; vattenvolym är ackumulerad m³.
- HP scanner-felräknarna avser `scanner_usage`, inte dokumentmataren.
- Platshållare bevarade.
