# Home Assistant Core, batch 86: position 10958–11077

## Omfattning

120 Lokalise-nycklar hämtades live och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`. Alla 120 finns i tidigare rapporter. 67 rader matchar aktuella källsträngar direkt och 2 är liveverifierade referenser. De återstående 51 gamla källpaths mappades till aktiva ägare: 42 sensorernas generella device-class-etiketter, 8 SQL-fält som flyttats under additional options och Sensibos horisontella svängning som flyttats till ett tillståndsattribut. Samtliga aktiva ägare hämtades live. Två äldre SQL-beskrivningar skiljer sig från den aktuella ägartexten; ägaren är den text som visas av dagens källkod och de gamla inaktiva fälten är markerade som uppföljning.

## Ändringar sparade i Lokalise

14 rättningar PUT-sparades och återlästes.

| Position | Fullständig nyckel | Före | Sparad text | Motivering |
|---:|---|---|---|---|
| 10958 | `component::plugwise::entity::sensor::electricity_produced_off_peak_interval::name` | Elproduktion under lågtrafik per intervall | **Elproduktion under lågpristid per intervall** | Off-peak betyder lågpristid, inte lågtrafik. |
| 10959 | `component::plugwise::entity::sensor::electricity_produced_off_peak_point::name` | Elproduktion under lågtrafik, punktvärde | **Effektproduktion under lågpristid** | Sensorvärdet är effekt i watt, inte energi vid ett punktvärde. |
| 10960 | `component::plugwise::entity::sensor::electricity_produced_peak_cumulative::name` | Ackumulerad elproduktion under högtrafik | **Ackumulerad elproduktion under högpristid** | Peak tariff betyder högpristid, inte högtrafik. |
| 10961 | `component::plugwise::entity::sensor::electricity_produced_peak_interval::name` | Elproduktion under högtrafik per intervall | **Elproduktion under högpristid per intervall** | Peak tariff betyder högpristid, inte högtrafik. |
| 10962 | `component::plugwise::entity::sensor::electricity_produced_peak_point::name` | Elproduktion under högtrafik, punktvärde | **Effektproduktion under högpristid** | Sensorvärdet är effekt i watt, inte energi vid ett punktvärde. |
| 10963 | `component::plugwise::entity::sensor::electricity_produced_point::name` | Elproduktion, punktvärde | **Effektproduktion** | Källan anger momentan effekt i watt, inte ett punktvärde för energi. |
| 10965 | `component::plugwise::entity::sensor::gas_consumed_interval::name` | Gasförbrukning per intervall | **Gasflöde** | Mätvärdet är volymflöde i kubikmeter per timme. |
| 10967 | `component::plugwise::entity::sensor::intended_boiler_temperature::name` | Avsedd panntemperatur | **Önskad panntemperatur** | “Intended” avser här den önskade måltemperaturen för pannan. |
| 10970 | `component::plugwise::entity::sensor::net_electricity_cumulative::name` | Ackumulerad nettoel | **Ackumulerad nettoelförbrukning** | Netto Electricity cumulative is the signed grid balance; it can be negative when electricity is exported. |
| 10971 | `component::plugwise::entity::sensor::net_electricity_point::name` | Nettoel, punktvärde | **Momentan nettoeffekt** | Källan anger momentan effekt i watt, inte ett energipunktvärde. |
| 11000 | `component::sensibo::entity::sensor::climate_react_high::name` | Climate React tröskelvärde för hög temperatur | **Tröskelvärde för hög temperatur i Climate React** | Gör relationen mellan produktfunktionen och temperaturtröskeln naturlig på svenska. |
| 11001 | `component::sensibo::entity::sensor::climate_react_low::name` | Climate React tröskelvärde för låg temperatur | **Tröskelvärde för låg temperatur i Climate React** | Gör relationen mellan produktfunktionen och temperaturtröskeln naturlig på svenska. |
| 10997 | `component::sensibo::entity::sensor::airq_co2::name` | Luftkvalitet CO2 | **AirQ CO₂** | Skriver den kemiska formeln med nedsänkt tvåa. |
| 11013 | `component::slack::entity::sensor::do_not_disturb_until::name` | Stör ej förrän | **Stör ej till** | Sensorn innehåller sluttiden; “förrän” blir ofullständigt som etikett. |

## Mappning av äldre källvägar

SQL:s device-class-alternativ är aktiva sensor-klassetiketter i dagens Core. SQL-konfigurationsfält har flyttats under `sections.additional_options`; Sensibos `horizontalswing`-namn ligger nu under sensorernas tillståndsattribut. Alla 51 vägar, ägare och eventuella värdeskillnader listas i `-source-absent.json`. De två SQL-beskrivningar som skiljer sig är gamla, borttagna config-flow-etiketter; deras svenska mål ligger kvar historiskt medan aktiv owner visar den aktuella formuleringen.

## Validering

- Mål ifyllda 120/120; platshållare 120/120; pluralnycklar 0; tomma mål 0. Referenser 2/2 matchar liveägare.
- `svlang skrivregler --enable-interpunktion` och `svlang svengelska`: inga fynd. Hunspell-SV: inga okända svenska ord i slutvärdena; regressionssviten 20/20. Gren `codex/ha-core-terms-20261129`, commit `7530500`.
- TMX XML-parse, unika TUID, engelska/svenska segment och alla 120 livevärden verifierades. {len(alltu)} poster; {added} nya, {updated} uppdaterade/återverifierade; SHA-256 `{sha}`.
- Lokalise `is_reviewed`-flaggan gick inte att ändra med API-token (tidigare HTTP 403); alla textvärden har sparats och återlästs.

Nästa position: **11078**.
