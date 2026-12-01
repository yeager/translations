# Uppföljningar

- Nycklarna `component::amazon_devices::entity::switch::do_not_disturb::name`, `component::amazon_devices::entity::notify::announce::name` och `component::amazon_devices::entity::notify::speak::name` finns inte i aktuell Core-källan; Lokalise-texterna är historiska och kräver käll-/plattformsbekräftelse.
- `component::spotify::config::step::oauth_discovery::description` saknas i aktuell Spotify strings.json; nuvarande flöde använder OAuth2-implementationsval och har annan källstruktur.
- `component::homeassistant::issues::deprecated_container_armv7::description` har ersatts av aktuell `deprecated_container::description`, där `armv7` nu är `{arch}`. Lokalise-texten behåller den gamla hårdkodade källtexten och behöver följas upp mot aktuell översättningsnyckel.
- Övriga äldre saknade sökvägar i batchen: UniFi Protect `detections_barking` och `hdr_mode` har mappats till aktuella källor; UptimeRobot `api_exception` mappades till `api_switch_exception` med identisk källtext. HA-issue-titeln mappades till aktuell gemensam titel.
- 53 referensanvändningar kontrollerades mot 38 aktiva ägare; 0 källtext- eller målkonflikter.
- 3 strängar har `is_unverified=true`: UniFi Protect `alarm_sound_detection`, `humidity_sensor`, `light_sensor` (position 36885, 36905, 36907). De granskades men flaggan kunde inte ändras; tidigare Lokalise-statusförsök nekades med HTTP 403 (batch 0299).
- Källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.
