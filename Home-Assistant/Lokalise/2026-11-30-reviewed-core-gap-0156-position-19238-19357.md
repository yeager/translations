# Home Assistant Core – radgranskning, batch 156

Datum: 2026-11-30  |  Lokalise-positioner 19238–19357  |  Källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700`

120 poster granskades. 100 aktiva källmatchningar, 17 referenser och 3 tidigare rapporterade nycklar utan aktuell källväg. Alla referenser matchar sina mål. 41 ändringar sparades och lästes tillbaka via Lokalise API. Platshållarmismatch 0, tomma mål 0, pluraler 0.

## Ändringar

| Fullständig nyckel | Engelska | Före | Efter | Motivering |
|---|---|---|---|---|
| component::vicare::entity::sensor::compressor_starts::name | Compressor starts | Kompressor starter | Kompressorstarter | Svensk sammansättning i stället för särskrivningen ”Kompressor starter”. |
| component::vicare::entity::sensor::energy_dhw_summary_consumption_heating_currentday::name | DHW electricity consumption today | Varmvatten elförbrukning i dag | Elförbrukning för varmvatten i dag | Gör storheten och användningsområdet tydligare med naturlig svensk ordföljd. |
| component::vicare::entity::sensor::energy_dhw_summary_consumption_heating_currentmonth::name | DHW electricity consumption this month | Varmvatten elförbrukning denna månad | Elförbrukning för varmvatten denna månad | Enhetlig, naturlig svensk ordföljd. |
| component::vicare::entity::sensor::energy_dhw_summary_consumption_heating_currentyear::name | DHW electricity consumption this year | Varmvatten elförbrukning i år | Elförbrukning för varmvatten i år | Enhetlig, naturlig svensk ordföljd. |
| component::vicare::entity::sensor::energy_summary_consumption_heating_currentday::name | Heating electricity consumption today | Elförbrukning för uppvärmning i dag | Elförbrukning för uppvärmning i dag | Enhetlig svensk ordföljd. |
| component::vicare::entity::sensor::energy_summary_consumption_heating_currentmonth::name | Heating electricity consumption this month | Elförbrukning för värme denna månad | Elförbrukning för uppvärmning denna månad | Rättar varierande ”värme/uppvärmning” till enhetlig betydelse. |
| component::vicare::entity::sensor::energy_summary_consumption_heating_currentyear::name | Heating electricity consumption this year | Elförbrukning för värme i år | Elförbrukning för uppvärmning i år | Enhetlig svensk ordföljd. |
| component::vicare::entity::sensor::energy_summary_consumption_heating_lastsevendays::name | Heating electricity consumption last seven days | Elförbrukning för värme senaste sju dagarna | Elförbrukning för uppvärmning de senaste sju dagarna | Naturligare uttryck för tidsintervallet. |
| component::vicare::entity::sensor::energy_summary_dhw_consumption_heating_lastsevendays::name | DHW electricity consumption last seven days | Varmvatten elförbrukning senaste sju dagarna | Elförbrukning för varmvatten de senaste sju dagarna | Enhetlig term och naturligare tidsangivelse. |
| component::vicare::entity::sensor::gas_consumption_heating_this_month::name | Heating gas consumption this month | Värme gasförbrukning denna månad | Gasförbrukning för uppvärmning denna månad | Rättar den oidiomatiska sammansättningen ”Värme gasförbrukning”. |
| component::vicare::entity::sensor::gas_consumption_heating_this_week::name | Heating gas consumption this week | Värme gasförbrukning denna vecka | Gasförbrukning för uppvärmning denna vecka | Naturlig svensk ordföljd. |
| component::vicare::entity::sensor::gas_consumption_heating_this_year::name | Heating gas consumption this year | Värme gasförbrukning i år | Gasförbrukning för uppvärmning i år | Naturlig svensk ordföljd. |
| component::vicare::entity::sensor::gas_consumption_heating_today::name | Heating gas consumption today | Värme gasförbrukning i dag | Gasförbrukning för uppvärmning i dag | Naturlig svensk ordföljd. |
| component::vicare::entity::sensor::gas_summary_consumption_heating_currentday::name | Heating gas consumption today | Värme gasförbrukning i dag | Gasförbrukning för uppvärmning i dag | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::gas_summary_consumption_heating_currentmonth::name | Heating gas consumption this month | Värme gasförbrukning denna månad | Gasförbrukning för uppvärmning denna månad | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::gas_summary_consumption_heating_currentyear::name | Heating gas consumption this year | Värme gasförbrukning i år | Gasförbrukning för uppvärmning i år | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::gas_summary_consumption_heating_lastsevendays::name | Heating gas consumption last seven days | Värme gasförbrukning senaste sju dagarna | Gasförbrukning för uppvärmning de senaste sju dagarna | Enhetlig term och naturligare tidsangivelse. |
| component::vicare::entity::sensor::hotwater_gas_consumption_heating_this_month::name | DHW gas consumption this month | Varmvatten gasförbrukning denna månad | Gasförbrukning för varmvatten denna månad | Naturligare svensk ordföljd. |
| component::vicare::entity::sensor::hotwater_gas_consumption_heating_this_week::name | DHW gas consumption this week | Varmvatten gasförbrukning denna vecka | Gasförbrukning för varmvatten denna vecka | Naturligare svensk ordföljd. |
| component::vicare::entity::sensor::hotwater_gas_consumption_heating_this_year::name | DHW gas consumption this year | Varmvatten gasförbrukning i år | Gasförbrukning för varmvatten i år | Naturligare svensk ordföljd. |
| component::vicare::entity::sensor::hotwater_gas_consumption_today::name | DHW gas consumption today | Varmvatten gasförbrukning i dag | Gasförbrukning för varmvatten i dag | Naturligare svensk ordföljd. |
| component::vicare::entity::sensor::hotwater_gas_summary_consumption_heating_currentday::name | DHW gas consumption today | Varmvatten gasförbrukning i dag | Gasförbrukning för varmvatten i dag | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::hotwater_gas_summary_consumption_heating_currentmonth::name | DHW gas consumption this month | Varmvatten gasförbrukning denna månad | Gasförbrukning för varmvatten denna månad | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::hotwater_gas_summary_consumption_heating_currentyear::name | DHW gas consumption this year | Varmvatten gasförbrukning i år | Gasförbrukning för varmvatten i år | Enhetlig term med övriga värden. |
| component::vicare::entity::sensor::hotwater_gas_summary_consumption_heating_lastsevendays::name | DHW gas consumption last seven days | Varmvatten gasförbrukning senaste sju dagarna | Gasförbrukning för varmvatten de senaste sju dagarna | Enhetlig term och naturligare tidsangivelse. |
| component::vicare::entity::sensor::hotwater_max_temperature::name | DHW max temperature | Varmvatten högsta temperatur | Högsta varmvattentemperatur | Svensk sammansättning och naturligare ordföljd. |
| component::vicare::entity::sensor::hotwater_min_temperature::name | DHW min temperature | Varmvatten lägsta temperatur | Lägsta varmvattentemperatur | Svensk sammansättning och naturligare ordföljd. |
| component::vicare::entity::sensor::hotwater_out_temperature::name | DHW out temperature | Varmvatten uttemperatur | Utgående varmvattentemperatur | Tydligare svensk term för varmvattnets utloppstemperatur. |
| component::vicare::entity::sensor::power_production_current::name | Power production current | Ström för elproduktion | Aktuell effektproduktion | Källan avser effekt (W), inte elektrisk ström. |
| component::vicare::entity::sensor::primary_circuit_return_temperature::name | Primary circuit return temperature | Primärkrets returtemperatur | Primärkretsens returtemperatur | Rättar särskrivning och gör genitivförhållandet tydligt. |
| component::vicare::entity::sensor::primary_circuit_supply_temperature::name | Primary circuit supply temperature | Primärkrets framledningstemperatur | Primärkretsens framledningstemperatur | Rättar särskrivning. |
| component::vicare::entity::sensor::secondary_circuit_return_temperature::name | Secondary circuit return temperature | Sekundärkrets returtemperatur | Sekundärkretsens returtemperatur | Rättar särskrivning och gör genitivförhållandet tydligt. |
| component::vicare::entity::sensor::secondary_circuit_supply_temperature::name | Secondary circuit supply temperature | Sekundärkrets framledningstemperatur | Sekundärkretsens framledningstemperatur | Rättar särskrivning. |
| component::vicare::entity::sensor::solar_storage_temperature::name | Solar storage temperature | Solenergilagring temperatur | Temperatur i solvärmelagret | Rättar särskrivning och gör sensorvärdet tydligt. |
| component::vicare::entity::sensor::volumetric_flow::name | Volumetric flow | Volymetriskt flöde | Volymflöde | Etablerad svensk fackterm. |
| component::fronius::entity::sensor::meter_location_description::state::consumption_path | Consumption path | Konsumtionens väg | Förbrukningssida | Anger att mätaren sitter på anläggningens förbrukningssida. |
| component::fronius::entity::sensor::meter_location_description::state::feed_in | Grid interconnection point | Sammanlänkningspunkt för elnät | Nätanslutningspunkt | Naturlig svensk term för elnätets anslutningspunkt. |
| component::fronius::entity::sensor::meter_location_description::state::subload | Subload | Underlast | Underordnad last | Gör tydligt att det är en last nedströms huvudmätaren. |
| component::fronius::entity::sensor::state_message::state::keep_minimum_temperature | Keep minimum temperature | Håll lägsta temperatur | Bibehåll minimitemperaturen | Naturligare svensk instruktion. |
| component::vicare::exceptions::program_unknown::message | Cannot translate preset {preset} into a valid ViCare program | Det går inte att översätta förinställda {preset} till ett giltigt ViCare-program | Det går inte att översätta förinställningen {preset} till ett giltigt ViCare-program. | Rättar grammatik och bestämd form; platshållaren bevaras. |
| component::todo::services::add_item::fields::description::description | A more complete description of the to-do item than provided by the item name. | En mer fullständig beskrivning av att-göra-objektet än vad som anges i objektets namn. | En mer utförlig beskrivning av uppgiften än den som anges i uppgiftsnamnet. | Ersätter det onaturliga ”att-göra-objekt” med uppgift. |

## Verktyg och TM

- `svlang` skrivregler/anglicism: inga fynd. Hunspell standard/utökad utan okända ord; 19/19 tester passerade.
- Home Assistant Core-TMX uppdaterad och validerad: 58 805 enheter (57 622 Lokalise-ID, 1 183 äldre källnycklar).
- Tidigare upptäckt TMX-avvikelse är nu rättad: saved-target-historik och målsegment matchar för 70/70 rättelser; verktyget reparerar detta automatiskt vid skrivning.
- `is_reviewed` kunde inte sättas med nuvarande API-roll (tidigare HTTP 403); måltexterna är sparade och återlästa.
- Tre nycklar utan aktuell Core-källväg lämnades oförändrade och hänvisas till tidigare rapporter.
