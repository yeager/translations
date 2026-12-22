# Home Assistant Core – Flexit BACnet-granskning 2026-12-22

## Omfattning och QA

42 tomma svenska mål i Flexit BACnet-projektet granskades mot Lokalise och fylldes. Exakt key ID, key name, English-källtext och svensk translation ID verifierades före varje skrivning. Alla 42 API-skrivningar lästes tillbaka från Lokalise.

- l10n-lint: 0 fel och 0 varningar.
- msgfmt --check --check-format: godkänd.
- svlang skrivregler: inga fynd; svengelska: inga fynd; consistency: konsekvent.
- Hunspell-sv: inga träffar.
- Swedish TM: inga exakta källtextmatchningar.
- Swedish FOSS terminology: ”Economy” har kanonisk träff ”Ekonomi”; UI-valet ”Ekonomiläge” användes för att visa att värdet är ett driftläge. Övriga etiketter bedömdes i ventilations-/BACnet-kontext.
- Källorna saknar nyckelreferenser och platshållare.

Engelska källtexter och live-mål lästes från Lokalise 2026-12-22. De aktuella state-nycklarna finns inte i den lokala äldre källsnapshoten, därför tillskrivs de ingen specifik kodrevision.

## Granskade och verifierade Lokalise-värden

| Lokalise key | English source | Svenska | Readback |
|---|---|---|---|
| `component::flexit_bacnet::entity::binary_sensor::dehumidification_by_slope::name` | Dehumidification by humidity rise | Avfuktning vid stigande luftfuktighet | verified |
| `component::flexit_bacnet::entity::binary_sensor::free_cooling_active::name` | Free cooling active | Frikyla aktiv | verified |
| `component::flexit_bacnet::entity::sensor::dehumidification_fan_control::name` | Dehumidification fan control | Fläktstyrning för avfuktning | verified |
| `component::flexit_bacnet::entity::sensor::dehumidification_slope::name` | Humidity rise | Ökning av luftfuktighet | verified |
| `component::flexit_bacnet::entity::sensor::humidity_setpoint::name` | Humidity setpoint | Börvärde för luftfuktighet | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::name` | Plant operating mode | Aggregatets driftläge | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::air_volume_flow_off` | Air volume flow off | Luftflödet avstängt | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::comfort` | Comfort | Komfortläge | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::condensation_overflow_protection` | Condensation overflow protection | Översvämningsskydd för kondensvatten | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::cool_down` | Cool-down | Nedkylning | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::economy` | Economy | Ekonomiläge | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::equipment_temperature_protection` | Equipment temperature protection | Utrustningens temperaturskydd | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::free_cooling` | Free cooling | Frikyla | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::night_cooling` | Night cooling | Nattkyla | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::off` | Off | Av | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::pre_comfort` | Pre-comfort | Förberedande komfortläge | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::protection` | Protection | Skyddsläge | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::purge` | Purge | Rensning | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::room_low_temperature_protection` | Room low temperature protection | Skydd mot låg rumstemperatur | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::smoke_extraction_negative_pressure` | Smoke extraction (negative pressure) | Rökevakuering (undertryck) | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::smoke_extraction_positive_pressure` | Smoke extraction (positive pressure) | Rökevakuering (övertryck) | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::ventilation` | Ventilation | Ventilation | verified |
| `component::flexit_bacnet::entity::sensor::plant_operating_mode::state::warm_up` | Warm-up | Uppvärmning | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::name` | Plant state | Aggregatstatus | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::air_quality_control` | Air quality control | Luftkvalitetsreglering | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::alarm_protection` | Alarm protection | Larmskydd | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::dehumidification_setpoint` | Dehumidification (humidity above setpoint) | Avfuktning (luftfuktigheten över börvärdet) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::dehumidification_slope` | Dehumidification (rapid humidity rise) | Avfuktning (snabb ökning av luftfuktigheten) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::deicing_exhaust_temperature` | Deicing (exhaust air temperature) | Avfrostning (frånluftstemperatur) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::deicing_fan` | Deicing (fan) | Avfrostning (fläkt) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::deicing_heat_exchanger` | Deicing (heat exchanger) | Avfrostning (värmeväxlare) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::emergency_off` | Emergency off | Nödstopp | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::free_cooling` | Free cooling | Frikyla | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::frost_water` | Frost protection (water) | Frostskydd (vatten) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::maintenance_shutdown` | Maintenance shutdown | Avstängd för underhåll | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::normal_operation` | Normal operation | Normal drift | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::power_up` | Controller power-up | Styrenheten startar | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::shutdown` | Shutdown | Avstängning | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::smoke_extract_exhaust` | Smoke extraction (exhaust) | Rökevakuering (frånluft) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::smoke_extract_supply` | Smoke extraction (supply) | Rökevakuering (tilluft) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::smoke_extract_supply_exhaust` | Smoke extraction (supply and exhaust) | Rökevakuering (tilluft och frånluft) | verified |
| `component::flexit_bacnet::entity::sensor::plant_state::state::startup` | Startup | Startar | verified |
