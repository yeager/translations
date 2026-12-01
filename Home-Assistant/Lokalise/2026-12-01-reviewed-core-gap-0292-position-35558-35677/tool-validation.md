# Verktygskontroller – batch 0292

- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga anglicismträffar.
- `hunspell-sv`: flaggade MQTT/JSON-/templating-identifierare och tekniska RGBWW/XY-termer. “Kylflänstemperatur” var en riktig svensk teknisk sammansättning som saknades; den lades till i både `sv_SE.dic` och `sv_SE_expanded.dic`, testkorpusen uppdaterades och README-antal korrigerades. `kylflänstemperatur`, `kylflänstemperaturen`, `kylflänstemperaturer` och `kylflänstemperaturerna` godkänns nu i båda ordböckerna. Hunspell-commit: `42bc566`. Ingen ny release skapades.
- `swedish-foss-terminology`: den generiska termen `Weld → Svets` har låg konfidens och saknar BMS-kontext; den avvisades för denna statusetikett. Svensk tillverkardokumentation använder `växelriktare` och `kylflänsens temperatur`; se [Danfoss svensk manual](https://assets.danfoss.com/documents/273304/BC361182955783sv-000301.pdf#page=67).
- Källbelägg för statusvärden: [Tesla Fleet Telemetry proto](https://github.com/teslamotors/fleet-telemetry/blob/main/protos/vehicle_data.proto) listar BMS- och DriveInverter-state-enumerationer. “Fastsvetsade kontaktorer” är markerat som kontextuell tolkning eftersom HA-källan inte förklarar `Weld`.
- `swedish-tm`: sex tracked HA/MA-TMX-filer kontrollerades i `main`; samtliga ligger direkt i roten. Ny kanonisk HA Core-fil ligger också i roten.
