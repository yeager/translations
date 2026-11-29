# Overkiz `Sensor room`-värden

Aktuell HA Core-källrevision: `d196f8e1c81f381e13aff5c16173a065e4d63d8a`.

Nycklarna hör till Somfys `SomfySmokeIOSystemSensor`, inte till ett rumsklimat eller en generell rumsentitet. Home Assistant namnger enum-sensorn `Sensor room`, använder `mdi:spray-bottle` och läser värdena `clean`/`dirty` från `io:SensorRoomState`. Därför var den tidigare rekommendationen att ändra `Rent` till `Ren` obestyrkt; den byggde på att ordet syftade på ett utrum-substantiv. Behåll den nuvarande måltexten `Rent` för `Clean`. Den parallella `Dirty`-översättningen är redan `Smutsigt`.

| Fullständig nyckel | Källtext | Aktuell svenska | Beslut |
|---|---|---|---|
| `component::overkiz::entity::sensor::sensor_room::state::clean` | Clean | Rent | Behåll; API-readback bekräftade aktuell text. Svensk neutrumform är förenlig med `rum`. |
| `component::overkiz::entity::sensor::sensor_room::state::dirty` | Dirty | Smutsigt | Behåll; neutrumformen är parallell med `Rent`. |

Home Assistant-källor:

- [Overkiz strings.json](https://github.com/home-assistant/core/blob/d196f8e1c81f381e13aff5c16173a065e4d63d8a/homeassistant/components/overkiz/strings.json): state options `clean` och `dirty`.
- [Overkiz sensor.py](https://github.com/home-assistant/core/blob/d196f8e1c81f381e13aff5c16173a065e4d63d8a/homeassistant/components/overkiz/sensor.py): `Sensor room`, enum, `SomfySmokeIOSystemSensor` context is confirmed in the component snapshot.
- [Overkiz integration test snapshot](https://github.com/home-assistant/core/blob/d196f8e1c81f381e13aff5c16173a065e4d63d8a/tests/components/overkiz/snapshots/test_sensor.ambr): entity `...smoke_detector_sensor_room`.

Somfys public smoke detector manuals explain cleaning and dusty environments, but do not define the exact API state `SensorRoomState`; the underlying technical meaning remains unverified. This report therefore records the observed HA device context and keeps the already saved Swedish pair unchanged instead of guessing another noun or grammatical gender.
