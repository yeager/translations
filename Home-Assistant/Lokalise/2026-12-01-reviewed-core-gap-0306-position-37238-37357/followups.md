# Källvägar och uppföljningar

Alla 84 referensanvändningar kontrollerades mot live-Lokalise-ägare. 13 historiska OpenAI-nycklar jämfördes med aktuella nycklar; efter sparad rättelse finns inga målkonflikter. Totalt 28 unika ägare lästes tillbaka.
Källvägsuppföljningarna nedan är historiska/inaktiva och ska inte tolkas som aktiva Core-strängar:
- `component::alexa_devices::config::step::user::data::country` — Alexa Devices: den gamla Country-nyckeln saknas i aktuell konfigurationskälla; måltexten rättades till ”Land”.
- `component::alexa_devices::config::step::user::data_description::country` — Alexa Devices: den äldre landsbeskrivningen saknas i aktuell konfigurationskälla; befintlig svenska är begriplig.
- `component::alexa_devices::entity::binary_sensor::bluetooth::name` — Alexa Devices: Bluetooth-entitetsnyckeln saknas i aktuell strings.json; bekräfta om den har tagits bort eller flyttats.
- `component::openai_conversation::options::step::advanced::title` — OpenAI Conversation: äldre titeln ”Advanced settings” saknas i nuvarande AI-uppgiftens initieringssteg.
- `component::fitbit::config::step::pick_implementation::data::implementation` — Fitbit: äldre autentiseringsval saknas; den aktuella integrationen är borttagen och dess strängar beskriver borttagningen.
- `component::fitbit::config::step::pick_implementation::data_description::implementation` — Fitbit: äldre autentiseringsbeskrivning saknas; den aktuella integrationen är borttagen.
- `component::smartthings::config::step::pick_implementation::data::implementation` — SmartThings: det gamla app-credentials-valet visas inte längre; flödet går till PAT-autentisering.
- `component::smartthings::config::step::pick_implementation::data_description::implementation` — SmartThings: den äldre app-credentials-beskrivningen saknas i aktuellt PAT-flöde.
