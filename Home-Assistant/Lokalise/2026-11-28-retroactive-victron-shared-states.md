# Synkning av Victrons delade tillståndstermer

Datum: 2026-11-28 · Home Assistant Core revision `1d07105b760c73093145526a51758938e87cc658` · samtliga mål API-sparade och återlästa.

Victrons svenska manual använder **BatterySafe-läge** och **bulkladdning/bulkläge**. Den gemensamma källnyckeln och alla åtta tillståndsägare per term är synkade (18 Lokalise-mål). Victrons svenska BMV-manual använder **djupaste urladdning** för batteriövervakarens historikvärde. Källor: [BatterySafe-läge](https://www.victronenergy.com/media/pg/Quattro-II_2x_120V/sv/configuration.html), [bulkladdning](https://www.victronenergy.com/media/pg/Quattro-II_230V/sv/operation.html), [djupaste urladdning](https://www.victronenergy.com/upload/documents/Manual-VBC-12-24-48-EN-NL-FR-DE-ES-SE.pdf).

## Fullnycklar

### 828725814 · `component::victron_gx::entity::sensor::alternator_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123030563`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828725945 · `component::victron_gx::entity::sensor::charger_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123038947`
- Kommentar: BatteriSafe-läge är belagt i Victrons svenska manual; denna laddarstatus använder samma gemensamma term som alternator state.

### 828725974 · `component::victron_gx::entity::sensor::dcdc_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123040803`
- Kommentar: BatteriSafe-läge är belagt i Victrons svenska manual; denna DC/DC-laddarstatus använder samma gemensamma term.

### 828726161 · `component::victron_gx::entity::sensor::inverter_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123052771`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828726228 · `component::victron_gx::entity::sensor::multi_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123057059`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828726313 · `component::victron_gx::entity::sensor::solarcharger_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123062499`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828726508 · `component::victron_gx::entity::sensor::system_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123074979`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828726658 · `component::victron_gx::entity::sensor::vebus_inverter_state::state::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8123084579`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 836505136 · `component::victron_gx::common::battery_safe`

- Källa: Battery Safe
- Före: Battery Safe
- Efter: BatterySafe-läge
- Lokalise mål-ID: `8264144710`
- Kommentar: Victrons svenska manual benämner funktionen BatterySafe-läge. Gemensam term synkas till alla åtta tillståndsägare.

### 828725815 · `component::victron_gx::entity::sensor::alternator_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123030627`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 828725946 · `component::victron_gx::entity::sensor::charger_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123039011`
- Kommentar: Bulkladdning är Victrons svenska term för Bulk-steget; denna laddarstatus använder samma gemensamma term.

### 828725975 · `component::victron_gx::entity::sensor::dcdc_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123040867`
- Kommentar: Bulkladdning är Victrons svenska term för Bulk-steget; denna DC/DC-laddarstatus använder samma gemensamma term.

### 828726162 · `component::victron_gx::entity::sensor::inverter_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123052835`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 828726229 · `component::victron_gx::entity::sensor::multi_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123057123`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 828726314 · `component::victron_gx::entity::sensor::solarcharger_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123062563`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 828726509 · `component::victron_gx::entity::sensor::system_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123075043`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 828726659 · `component::victron_gx::entity::sensor::vebus_inverter_state::state::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8123084643`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.

### 836505139 · `component::victron_gx::common::bulk`

- Källa: Bulk
- Före: Bulkfas
- Efter: Bulkladdning
- Lokalise mål-ID: `8264144902`
- Kommentar: Victrons svenska manual använder bulkladdning/bulkläge för laddarens Bulk-steg. Bulkladdning är mer etablerat och begripligt än blandformen Bulkfas; gemensam term synkas till alla åtta tillståndsägare.
