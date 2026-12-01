# Home Assistant Core source follow-up — Alexa Devices

## Finding

At Core revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`, `homeassistant/components/alexa_devices/binary_sensor.py` declares five `translation_key` values, but none has a corresponding `entity.binary_sensor` entry in `homeassistant/components/alexa_devices/strings.json`. The reviewed English strings and Swedish translations exist in Lokalise, yet the source resource cannot export those labels for runtime localization.

| Code line | Translation key | English source in Lokalise | Reviewed Swedish |
|---:|---|---|---|
| 71 | `component::alexa_devices::entity::binary_sensor::baby_cry_detection::name` | Baby crying | Bebisgråt |
| 76 | `component::alexa_devices::entity::binary_sensor::beeping_appliance_detection::name` | Beeping appliance | Pipande apparat |
| 81 | `component::alexa_devices::entity::binary_sensor::cough_detection::name` | Coughing | Hosta |
| 86 | `component::alexa_devices::entity::binary_sensor::dog_bark_detection::name` | Dog barking | Hundskall |
| 91 | `component::alexa_devices::entity::binary_sensor::water_sounds_detection::name` | Water sounds | Vattenljud |

## Evidence and recommended fix

The declarations at lines 71, 76, 81, 86 and 91 set these translation keys. The current `strings.json` has no `entity.binary_sensor` section or matching keys. Add the five English `name` entries to `strings.json` so the existing Lokalise targets can be exported and displayed.

This source defect is tracked separately from the translation review. The current checkout is detached at the upstream source revision; no HA Core source file was modified in this review batch.
