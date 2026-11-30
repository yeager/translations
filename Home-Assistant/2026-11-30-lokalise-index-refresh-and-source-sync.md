# Home Assistant Core – Lokalise-index refresh and source synchronization

Date: 2026-11-30
Previous Core source revision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Current Core source revision: `45570187c1096169efe67aad1dcf0890aef6f935`
Lokalise project: `130246255a974bd3b5e8a1.51616605`

## Index refresh

The saved key index had 77,850 rows. A fresh read of the final API page showed four later-created Lokalise keys; the historical index tail matched the current API page prefix, so the prior positions remain stable. The refreshed total is 77,854. The new keys are indexed at positions 77,851–77,854 and are already reviewed below.

## Four late-added Lokalise keys

### Position 77851: `component::nina::exceptions::update_failed::message`

- English: Error fetching data from the NINA API.
- Existing Swedish: Fel vid hämtning av data från NINA-API:et.
- Current Swedish: Fel vid hämtning av data från NINA-API:et.
- Result: reviewed-no-change
- Comment: Existing target is idiomatic and matches the NINA API context.

### Position 77852: `component::teslemetry::config_subentries::vehicle::error::vehicle_unreachable`

- English: The vehicle could not be reached over Bluetooth. Either the vehicle already has its maximum number of Bluetooth connections, so disconnect other phones or apps from it, or the Bluetooth signal is too weak, so move the Bluetooth adapter closer or add a Bluetooth proxy near the vehicle. Then try again.
- Existing Swedish: Det gick inte att ansluta till fordonet via Bluetooth. Antingen har fordonet redan uppnått det maximala antalet Bluetooth-anslutningar, så koppla bort andra telefoner eller appar från det, eller så är Bluetooth-signalen för svag, så flytta Bluetooth-adaptern närmare eller placera en Bluetooth-proxy i närheten av fordonet. Försök sedan igen.
- Current Swedish: Det gick inte att nå fordonet via Bluetooth. Antingen har fordonet redan nått det högsta tillåtna antalet Bluetooth-anslutningar. Koppla då bort andra telefoner eller appar från fordonet. Eller så är Bluetooth-signalen för svag. Flytta då Bluetooth-adaptern närmare fordonet eller placera en Bluetooth-proxy i närheten. Försök sedan igen.
- Result: saved-and-read-back
- Comment: Clarifies the two alternative failure causes and pairs each with the corresponding recovery instruction.

### Position 77853: `component::mqtt::issues::unsupported_protocol_version::description`

- English: MQTT broker {broker} does not support MQTT protocol version 5, so Home Assistant cannot connect to it. Home Assistant only supports MQTT protocol version 5.

Update your MQTT broker, or switch to a broker that supports MQTT protocol version 5, like the Mosquitto broker app. Then reload the MQTT integration or restart Home Assistant to fix this issue.
- Existing Swedish: MQTT mäklare {broker} stöder inte MQTT protokollversion 5, så Home Assistant kan inte ansluta till den. Home Assistant stöder endast MQTT protokollversion 5.

Uppdatera din MQTT mäklare, eller byt till en broker som stöder MQTT protokollversion 5, till exempel broker appen Mosquitto. Ladda sedan om MQTT integrationen eller starta om Home Assistant för att åtgärda problemet..
- Current Swedish: MQTT-brokern {broker} stöder inte MQTT-protokollversion 5, så Home Assistant kan inte ansluta till den. Home Assistant har endast stöd för MQTT-protokollversion 5.

Uppdatera MQTT-brokern eller byt till en broker som stöder MQTT-protokollversion 5, till exempel Mosquitto Broker-appen. Ladda sedan om MQTT-integrationen eller starta om Home Assistant för att åtgärda problemet.
- Result: saved-and-read-back
- Comment: Corrects MQTT terminology to canonical MQTT-broker and fixes Swedish compounding and punctuation.

### Position 77854: `component::mqtt::issues::unsupported_protocol_version::title`

- English: MQTT broker does not support MQTT protocol version 5
- Existing Swedish: MQTT mäklaren stöder inte MQTT protokollversion 5
- Current Swedish: MQTT-brokern stöder inte MQTT-protokollversion 5
- Result: saved-and-read-back
- Comment: Corrects MQTT terminology to canonical MQTT-broker and fixes Swedish compounding and punctuation.

## Current source changes

Comparing current Home Assistant `dev` source with the earlier snapshot found changes only in `homeassistant/components/mqtt/strings.json`: five keys were removed, two were added and one description changed. The new strings were translated and saved in Lokalise. The existing translation for the changed description was updated to remove the obsolete protocol-version condition. The five removed entries remain in Lokalise; their TMX records are marked `source-path-follow-up` and retain their old target text for traceability. No source code was modified.

### New source keys

- `component::mqtt::issues::unsupported_protocol_version::description` — MQTT broker {broker} does not support MQTT protocol version 5, so Home Assistant cannot connect to it. Home Assistant only supports MQTT protocol version 5.

Update your MQTT broker, or switch to a broker that supports MQTT protocol version 5, like the Mosquitto broker app. Then reload the MQTT integration or restart Home Assistant to fix this issue. → MQTT-brokern {broker} stöder inte MQTT-protokollversion 5, så Home Assistant kan inte ansluta till den. Home Assistant har endast stöd för MQTT-protokollversion 5.

Uppdatera MQTT-brokern eller byt till en broker som stöder MQTT-protokollversion 5, till exempel Mosquitto Broker-appen. Ladda sedan om MQTT-integrationen eller starta om Home Assistant för att åtgärda problemet.
- `component::mqtt::issues::unsupported_protocol_version::title` — MQTT broker does not support MQTT protocol version 5 → MQTT-brokern stöder inte MQTT-protokollversion 5

### Removed source keys

- `component::mqtt::config::step::broker::data::protocol` — existing Lokalise Swedish: MQTT-protokoll. The key no longer exists in current Core source; existing value retained and marked `source-path-follow-up`. No replacement proposed.
- `component::mqtt::config::step::broker::data_description::protocol` — existing Lokalise Swedish: Den MQTT-protokollversion som används. Observera att Home Assistant byter utan avisering till version 5 om MQTT-brokern har stöd för det.. The key no longer exists in current Core source; existing value retained and marked `source-path-follow-up`. No replacement proposed.
- `component::mqtt::exceptions::mqtt_message_expiry_interval_not_supported::message` — existing Lokalise Swedish: Publicering till ämnet {topic} med ett intervall för meddelandets giltighetstid stöds inte med protokollversion {protocol}.. The key no longer exists in current Core source; existing value retained and marked `source-path-follow-up`. No replacement proposed.
- `component::mqtt::issues::protocol_5_migration::description` — existing Lokalise Swedish: Den automatiska migreringen till MQTT-protokollversion 5 misslyckades. MQTT-brokern {broker} är för närvarande konfigurerad för protokollversion {protocol}, men den versionen är föråldrad och stödet för den kommer att tas bort.

Kontrollera att MQTT-brokern stöder protokollversion 5. Uppdatera anslutningsinställningarna för brokern och starta om Home Assistant för att åtgärda problemet.. The key no longer exists in current Core source; existing value retained and marked `source-path-follow-up`. No replacement proposed.
- `component::mqtt::issues::protocol_5_migration::title` — existing Lokalise Swedish: Migreringen av MQTT-protokollet misslyckades. The key no longer exists in current Core source; existing value retained and marked `source-path-follow-up`. No replacement proposed.

### Changed source key

`component::mqtt::services::publish::fields::message_expiry_interval::description` changed in Core by removing its old MQTT 5.0 support sentence. The translation was saved and read back:

- Before: Gör att ett publicerat meddelande upphör att gälla efter det angivna intervallet om den prenumererande enheten tillfälligt var offline eller om meddelandet har markerats som kvarhållet. Stöds endast med MQTT-protokollversion 5.0.
- After: Gör att ett publicerat meddelande upphör att gälla efter det angivna intervallet om den prenumererande enheten tillfälligt är frånkopplad eller om meddelandet har markerats som kvarhållet.

## Terminology and tool repair

The existing Home Assistant terminology record specifies **MQTT-broker**, which is used consistently in the two new translations. Home Assistant’s current MQTT docs call the official Mosquitto product an app; the Swedish targets use `Mosquitto Broker-appen`. The V2C Modbus status changes in batch 189 follow the Modbus specification for acknowledge, negative acknowledge and gateway-target responses.

Hunspell-sv did not recognize the valid Swedish compound *begärandekö* or its inflections, although Swedish technical documentation uses the term. Eight forms were added to both dictionaries and regression coverage. Commit [`354bb61`](https://github.com/yeager/hunspell-sv/commit/354bb61d290a6ddfabd2b4872c2560a81d8c4196) is on `main`; 22 unit tests and the language-policy check pass. No package release was made.

## Updated Home Assistant memory

The canonical TMX now has **62 081 units** (60 898 Lokalise IDs and 1 183 legacy source keys). It includes the four late-added keys, 35 source-path follow-ups from batch 189, and the retroactive correction. Validation passed. SHA-256: `2010ad44a0595cda67ae4b93c5e1efc2279425aaa6a86fbfc86c4069832c3251`.

## Sources

- [Home Assistant Core at current source revision](https://github.com/home-assistant/core/tree/45570187c1096169efe67aad1dcf0890aef6f935/homeassistant/components/mqtt/strings.json)
- [Home Assistant MQTT documentation](https://www.home-assistant.io/integrations/mqtt)
- [Modbus Application Protocol Specification](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf)
- [Modbus Messaging Implementation Guide](https://www.modbus.org/docs/Modbus_Messaging_Implementation_Guide_V1_0b.pdf)
- [Adobe Workfront: begärandekö](https://experienceleague.adobe.com/sv/docs/workfront/using/manage-work/requests/create-and-manage-request-queues/create-request-queue)
- [Microsoft ASP.NET Core: begärandekö](https://learn.microsoft.com/sv-se/aspnet/core/fundamentals/servers/kestrel/diagnostics?view=aspnetcore-10.0)
