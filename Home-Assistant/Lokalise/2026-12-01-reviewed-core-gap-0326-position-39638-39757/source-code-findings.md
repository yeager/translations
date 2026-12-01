# Källkodskontroll – batch 0326

Ingen ny källkodsbugg hittades i detta spann. Sex äldre Lokalise-nycklar saknar aktuell Core-källa/runtime-referens och är markerade som historiska uppföljningar i `source-path-follow-ups.md`.

Den tidigare bekräftade MQTT-källreferensbuggen kvarstår öppen: `climate_preset_mode_settings.data_description.preset_mode_state_topic` och `preset_mode_value_template` i `homeassistant/components/mqtt/strings.json` pekar på `fan_preset_mode_settings` i stället för klimatets beskrivningar. Se [batch 0323](../2026-12-01-reviewed-core-gap-0323-position-39278-39397/source-code-findings.md).
