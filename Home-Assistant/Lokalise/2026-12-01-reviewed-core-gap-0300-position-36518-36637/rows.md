# Radrapport – Home Assistant Core, batch 0300

Positionsintervall 36 518–36 637; 120/120 rader granskade. Källrevision `45570187c1096169efe67aad1dcf0890aef6f935`.

## 36518 — `component::matter::entity::select::pump_operation_mode::state::maximum`

- Källtext (EN): Maximum
- Befintlig text (SV): Maximum
- Slutlig text (SV): Maximum
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36519 — `component::matter::entity::select::pump_operation_mode::state::minimum`

- Källtext (EN): Minimum
- Befintlig text (SV): Minimum
- Slutlig text (SV): Minimum
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36520 — `component::matter::entity::select::pump_operation_mode::state::normal`

- Källtext (EN): Normal
- Befintlig text (SV): Normal
- Slutlig text (SV): Normal
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::state::normal`

## 36521 — `component::matter::entity::sensor::pump_control_mode::name`

- Källtext (EN): Control mode
- Befintlig text (SV): Styrläge
- Slutlig text (SV): Styrläge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36522 — `component::matter::entity::sensor::pump_control_mode::state::automatic`

- Källtext (EN): Automatic
- Befintlig text (SV): Automatisk
- Slutlig text (SV): Automatisk
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36523 — `component::matter::entity::sensor::pump_control_mode::state::constant_flow`

- Källtext (EN): Constant flow
- Befintlig text (SV): Konstant flöde
- Slutlig text (SV): Konstant flöde
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36524 — `component::matter::entity::sensor::pump_control_mode::state::constant_pressure`

- Källtext (EN): Constant pressure
- Befintlig text (SV): Konstant tryck
- Slutlig text (SV): Konstant tryck
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36525 — `component::matter::entity::sensor::pump_control_mode::state::constant_speed`

- Källtext (EN): Constant speed
- Befintlig text (SV): Konstant hastighet
- Slutlig text (SV): Konstant hastighet
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36526 — `component::matter::entity::sensor::pump_control_mode::state::constant_temperature`

- Källtext (EN): Constant temp
- Befintlig text (SV): Konstant temperatur
- Slutlig text (SV): Konstant temperatur
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36527 — `component::matter::entity::sensor::pump_control_mode::state::proportional_pressure`

- Källtext (EN): Proportional pressure
- Befintlig text (SV): Proportionellt tryck
- Slutlig text (SV): Proportionellt tryck
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36528 — `component::matter::entity::sensor::pump_speed::name`

- Källtext (EN): Rotation speed
- Befintlig text (SV): Rotationshastighet
- Slutlig text (SV): Rotationshastighet
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36529 — `component::mqtt::config_subentries::device::error::fan_preset_mode_reset_in_preset_modes_list`

- Källtext (EN): Payload "reset preset mode" is not a valid as a preset mode
- Befintlig text (SV): Nyttolasten ”återställ förinställt läge” är inte giltig som förinställt läge.
- Slutlig text (SV): Nyttolasten ”återställ förinställt läge” kan inte användas som ett förinställt läge.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Förtydligar vad som är ogiltigt och gör meningen idiomatisk.
- Källnot: engelskan innehåller grammatikfelet “is not a valid as a”; översättningen återger avsedd betydelse.

## 36530 — `component::mqtt::config_subentries::device::error::fan_speed_range_max_must_be_greater_than_speed_range_min`

- Källtext (EN): Speed range max must be greater than speed range min
- Befintlig text (SV): Det högsta hastighetsvärdet måste vara större än det lägsta hastighetsvärdet
- Slutlig text (SV): Det högsta hastighetsvärdet måste vara större än det lägsta hastighetsvärdet.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Lägger till avslutande punkt.

## 36531 — `component::mqtt::config_subentries::device::step::entity_platform_config::data::fan_feature_direction`

- Källtext (EN): Direction support
- Befintlig text (SV): Stöd för riktning
- Slutlig text (SV): Stöd för riktningsstyrning
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Förtydligar vilken typ av riktningsstöd fläkten har.

## 36532 — `component::mqtt::config_subentries::device::step::entity_platform_config::data::fan_feature_oscillation`

- Källtext (EN): Oscillation support
- Befintlig text (SV): Stöd för oscillation
- Slutlig text (SV): Stöd för svängning
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation i fläkt-/klimatsammanhang.

## 36533 — `component::mqtt::config_subentries::device::step::entity_platform_config::data::fan_feature_preset_modes`

- Källtext (EN): Preset modes support
- Befintlig text (SV): Stöd för förinställda lägen
- Slutlig text (SV): Stöd för förinställda lägen
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36534 — `component::mqtt::config_subentries::device::step::entity_platform_config::data::fan_feature_speed`

- Källtext (EN): Speed support
- Befintlig text (SV): Stöd för hastighet
- Slutlig text (SV): Stöd för hastighet
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36535 — `component::mqtt::config_subentries::device::step::entity_platform_config::data_description::fan_feature_direction`

- Källtext (EN): The fan supports direction.
- Befintlig text (SV): Fläkten stöder riktning.
- Slutlig text (SV): Fläkten stöder riktningsstyrning.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Förtydligar innebörden av direction support.

## 36536 — `component::mqtt::config_subentries::device::step::entity_platform_config::data_description::fan_feature_oscillation`

- Källtext (EN): The fan supports oscillation.
- Befintlig text (SV): Fläkten stöder oscillation.
- Slutlig text (SV): Fläkten stöder svängning.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36537 — `component::mqtt::config_subentries::device::step::entity_platform_config::data_description::fan_feature_preset_modes`

- Källtext (EN): The fan supports preset modes.
- Befintlig text (SV): Fläkten stöder förinställda lägen.
- Slutlig text (SV): Fläkten stöder förinställda lägen.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36538 — `component::mqtt::config_subentries::device::step::entity_platform_config::data_description::fan_feature_speed`

- Källtext (EN): The fan supports multiple speeds.
- Befintlig text (SV): Fläkten stöder flera hastigheter.
- Slutlig text (SV): Fläkten stöder flera hastigheter.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36539 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data::direction_command_template`

- Källtext (EN): Direction command template
- Befintlig text (SV): Mall för riktningskommando
- Slutlig text (SV): Mall för riktningskommando
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36540 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data::direction_command_topic`

- Källtext (EN): Direction command topic
- Befintlig text (SV): Topic för riktningskommando
- Slutlig text (SV): Ämne för riktningskommando
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: MQTT topic översätts konsekvent med ämne.

## 36541 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data::direction_state_topic`

- Källtext (EN): Direction state topic
- Befintlig text (SV): Topic för riktningstillstånd
- Slutlig text (SV): Ämne för riktningstillstånd
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: MQTT topic översätts konsekvent med ämne.

## 36542 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data::direction_value_template`

- Källtext (EN): Direction value template
- Befintlig text (SV): Mall för riktningsvärde
- Slutlig text (SV): Mall för riktningsvärde
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36543 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data_description::direction_command_template`

- Källtext (EN): A [template]({command_templating_url}) to compose the payload to be published at the direction command topic. The template variable `value` will be either `forward` or `reverse`.
- Befintlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som ska publiceras till topic för riktningskommandon. Mallvariabeln `value` är antingen `forward` eller `reverse`.
- Slutlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som publiceras på ämnet för riktningskommandon. Mallvariabeln `value` är antingen `forward` eller `reverse`.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och gör meningen mer naturlig.

## 36544 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data_description::direction_command_topic`

- Källtext (EN): The MQTT topic to publish commands to change the fan direction. The payload will be either `forward` or `reverse` and can be customized using the direction command template. [Learn more.]({url}#direction_command_topic)
- Befintlig text (SV): Det MQTT-topic som kommandon för att ändra fläktens riktning publiceras till. Nyttolasten är antingen `forward` eller `reverse` och kan anpassas med mallen för riktningskommandon. [Läs mer.]({url}#direction_command_topic)
- Slutlig text (SV): MQTT-ämnet där kommandon publiceras för att ändra fläktens riktning. Nyttolasten är antingen `forward` eller `reverse` och kan anpassas med mallen för riktningskommandon. [Läs mer.]({url}#direction_command_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och stramar upp ordföljden.

## 36545 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data_description::direction_state_topic`

- Källtext (EN): The MQTT topic subscribed to receive fan direction state. Accepted state payloads are `forward` or `reverse`. [Learn more.]({url}#direction_state_topic)
- Befintlig text (SV): Det MQTT-topic som Home Assistant prenumererar på för att ta emot fläktens riktning. Godkända nyttolaster är `forward` eller `reverse`. [Läs mer.]({url}#direction_state_topic)
- Slutlig text (SV): MQTT-ämnet som Home Assistant prenumererar på för att ta emot fläktens riktningsstatus. Godkända nyttolaster är `forward` eller `reverse`. [Läs mer.]({url}#direction_state_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och preciserar att det gäller riktningens status.

## 36546 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::data_description::direction_value_template`

- Källtext (EN): Defines a [template]({value_templating_url}) to extract fan direction state value. The template should return either `forward` or `reverse`. When the template returns an empty string, the direction will be ignored.
- Befintlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta fläktens riktning. Mallen ska returnera antingen `forward` eller `reverse`. Om mallen returnerar en tom sträng ignoreras riktningen.
- Slutlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta fläktens riktning. Mallen ska returnera antingen `forward` eller `reverse`. Om mallen returnerar en tom sträng ignoreras riktningen.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36547 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_direction_settings::name`

- Källtext (EN): Direction settings
- Befintlig text (SV): Riktningsinställningar
- Slutlig text (SV): Riktningsinställningar
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36548 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::oscillation_command_template`

- Källtext (EN): Oscillation command template
- Befintlig text (SV): Mall för oscillationskommando
- Slutlig text (SV): Mall för svängningskommando
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36549 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::oscillation_command_topic`

- Källtext (EN): Oscillation command topic
- Befintlig text (SV): Topic för oscillationskommando
- Slutlig text (SV): Ämne för svängningskommando
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och använder etablerad HA-översättning av oscillation.

## 36550 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::oscillation_state_topic`

- Källtext (EN): Oscillation state topic
- Befintlig text (SV): Topic för oscillationstillstånd
- Slutlig text (SV): Ämne för svängningstillstånd
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och använder etablerad HA-översättning av oscillation.

## 36551 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::oscillation_value_template`

- Källtext (EN): Oscillation value template
- Befintlig text (SV): Mall för oscillationsvärde
- Slutlig text (SV): Mall för svängningsvärde
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36552 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::payload_oscillation_off`

- Källtext (EN): Payload "oscillation off"
- Befintlig text (SV): Nyttolast "oscillation av"
- Slutlig text (SV): Nyttolast ”svängning av”
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36553 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data::payload_oscillation_on`

- Källtext (EN): Payload "oscillation on"
- Befintlig text (SV): Nyttolast "oscillation på"
- Slutlig text (SV): Nyttolast ”svängning på”
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36554 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::oscillation_command_template`

- Källtext (EN): A [template]({command_templating_url}) to compose the payload to be published at the oscillation command topic.
- Befintlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som ska publiceras till topic för oscillationskommandon.
- Slutlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som publiceras på ämnet för svängningskommandon.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och använder etablerad HA-översättning av oscillation.

## 36555 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::oscillation_command_topic`

- Källtext (EN): The MQTT topic to publish commands to change the fan oscillation state. [Learn more.]({url}#oscillation_command_topic)
- Befintlig text (SV): Det MQTT-topic som kommandon för att ändra fläktens oscillationstillstånd publiceras till. [Läs mer.]({url}#oscillation_command_topic)
- Slutlig text (SV): MQTT-ämnet där kommandon publiceras för att ändra fläktens svängningstillstånd. [Läs mer.]({url}#oscillation_command_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne, använder etablerad HA-översättning av oscillation och stramar upp ordföljden.

## 36556 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::oscillation_state_topic`

- Källtext (EN): The MQTT topic subscribed to receive fan oscillation state. [Learn more.]({url}#oscillation_state_topic)
- Befintlig text (SV): Det MQTT-topic som Home Assistant prenumererar på för att ta emot fläktens oscillationstillstånd. [Läs mer.]({url}#oscillation_state_topic)
- Slutlig text (SV): MQTT-ämnet som Home Assistant prenumererar på för att ta emot fläktens svängningstillstånd. [Läs mer.]({url}#oscillation_state_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och använder etablerad HA-översättning av oscillation.

## 36557 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::oscillation_value_template`

- Källtext (EN): Defines a [template]({value_templating_url}) to extract fan oscillation state value.
- Befintlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta fläktens oscillationstillstånd.
- Slutlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta värdet för fläktens svängning.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36558 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::payload_oscillation_off`

- Källtext (EN): The payload that represents the oscillation "off" state.
- Befintlig text (SV): Nyttolasten som representerar oscillationens avstängda tillstånd.
- Slutlig text (SV): Nyttolasten som motsvarar fläktens avstängda svängning.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation och förenklar formuleringen.

## 36559 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::data_description::payload_oscillation_on`

- Källtext (EN): The payload that represents the oscillation "on" state.
- Befintlig text (SV): Nyttolasten som representerar oscillationens påslagna tillstånd.
- Slutlig text (SV): Nyttolasten som motsvarar fläktens påslagna svängning.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation och förenklar formuleringen.

## 36560 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_oscillation_settings::name`

- Källtext (EN): Oscillation settings
- Befintlig text (SV): Oscillationsinställningar
- Slutlig text (SV): Inställningar för svängning
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder etablerad HA-översättning av oscillation.

## 36561 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::payload_reset_preset_mode`

- Källtext (EN): Payload "reset preset mode"
- Befintlig text (SV): Nyttolast ”återställ förinställt läge”
- Slutlig text (SV): Nyttolast ”återställ förinställt läge”
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36562 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::preset_mode_command_template`

- Källtext (EN): Preset mode command template
- Befintlig text (SV): Mall för kommando för förinställt läge
- Slutlig text (SV): Mall för kommando för förinställt läge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36563 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::preset_mode_command_topic`

- Källtext (EN): Preset mode command topic
- Befintlig text (SV): Ämne för kommandon för förinställt läge
- Slutlig text (SV): Ämne för kommandon för förinställt läge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36564 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::preset_mode_state_topic`

- Källtext (EN): Preset mode state topic
- Befintlig text (SV): Ämne för tillstånd för förinställt läge
- Slutlig text (SV): Ämne för tillstånd för förinställt läge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36565 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::preset_mode_value_template`

- Källtext (EN): Preset mode value template
- Befintlig text (SV): Mall för värdet för förinställt läge
- Slutlig text (SV): Mall för värdet för förinställt läge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36566 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data::preset_modes`

- Källtext (EN): Preset modes
- Befintlig text (SV): Förinställda lägen
- Slutlig text (SV): Förinställda lägen
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36567 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::payload_reset_preset_mode`

- Källtext (EN): A special payload that resets the fan preset mode state attribute to unknown when received at the preset mode state topic.
- Befintlig text (SV): En särskild nyttolast som återställer tillståndsattributet för fläktens förinställda läge till okänt när den tas emot på lägets tillstånds-topic.
- Slutlig text (SV): En särskild nyttolast som återställer tillståndsattributet för fläktens förinställda läge till okänt när den tas emot på MQTT-ämnet för förinställt läge.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och gör mottagarens funktion tydligare.

## 36568 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::preset_mode_command_template`

- Källtext (EN): A [template]({command_templating_url}) to compose the payload to be published at the preset mode command topic.
- Befintlig text (SV): En [mall]({command_templating_url}) för att skapa nyttolasten som publiceras på ämnet för kommandon om förinställt läge.
- Slutlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som publiceras på ämnet för kommandon om förinställt läge.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Använder naturligare svensk ordföljd.

## 36569 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::preset_mode_command_topic`

- Källtext (EN): The MQTT topic to publish commands to change the fan preset mode. [Learn more.]({url}#preset_mode_command_topic)
- Befintlig text (SV): Det MQTT-topic som kommandon för att ändra fläktens förinställda läge publiceras till. [Läs mer.]({url}#preset_mode_command_topic)
- Slutlig text (SV): MQTT-ämnet där kommandon publiceras för att ändra fläktens förinställda läge. [Läs mer.]({url}#preset_mode_command_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och stramar upp ordföljden.

## 36570 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::preset_mode_state_topic`

- Källtext (EN): The MQTT topic subscribed to receive fan preset mode. [Learn more.]({url}#preset_mode_state_topic)
- Befintlig text (SV): MQTT-ämnet som tar emot fläktens förinställda läge. [Läs mer.]({url}#preset_mode_state_topic)
- Slutlig text (SV): MQTT-ämnet som Home Assistant prenumererar på för att ta emot fläktens förinställda läge. [Läs mer.]({url}#preset_mode_state_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Förtydligar att Home Assistant prenumererar på ämnet för att ta emot läget.

## 36571 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::preset_mode_value_template`

- Källtext (EN): Defines a [template]({value_templating_url}) to extract fan preset mode value.
- Befintlig text (SV): Definierar en [mall]({value_templating_url}) som hämtar värdet för fläktens förinställda läge.
- Slutlig text (SV): Definierar en [mall]({value_templating_url}) som hämtar värdet för fläktens förinställda läge.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36572 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::data_description::preset_modes`

- Källtext (EN): List of preset modes this fan is capable of running at. Common examples include auto, smart, whoosh, eco and breeze.
- Befintlig text (SV): Lista över förinställda lägen som den här fläkten kan köras i. Vanliga exempel inkluderar auto, smart, whoosh, eco och breeze.
- Slutlig text (SV): Lista över de förinställda lägen som fläkten kan köras i. Vanliga exempel är auto, smart, whoosh, eco och breeze.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Tar bort det engelskpåverkade uttrycket ”exempel inkluderar” och behåller payload-värdena oförändrade.

## 36573 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_preset_mode_settings::name`

- Källtext (EN): Preset mode settings
- Befintlig text (SV): Inställningar för förinställt läge
- Slutlig text (SV): Inställningar för förinställt läge
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36574 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::payload_reset_percentage`

- Källtext (EN): Payload "reset percentage"
- Befintlig text (SV): Nyttolast "återställ procent"
- Slutlig text (SV): Nyttolast "återställ procent"
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36575 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::percentage_command_template`

- Källtext (EN): Percentage command template
- Befintlig text (SV): Mall för procentkommando
- Slutlig text (SV): Mall för procentkommando
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36576 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::percentage_command_topic`

- Källtext (EN): Percentage command topic
- Befintlig text (SV): Topic för procentkommando
- Slutlig text (SV): Ämne för procentkommando
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne.

## 36577 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::percentage_state_topic`

- Källtext (EN): Percentage state topic
- Befintlig text (SV): Topic för procenttillstånd
- Slutlig text (SV): Ämne för procenttillstånd
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne.

## 36578 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::percentage_value_template`

- Källtext (EN): Percentage value template
- Befintlig text (SV): Mall för procentvärde
- Slutlig text (SV): Mall för procentvärde
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36579 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::speed_range_max`

- Källtext (EN): Speed range max
- Befintlig text (SV): Högsta hastighet
- Slutlig text (SV): Högsta hastighet
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36580 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data::speed_range_min`

- Källtext (EN): Speed range min
- Befintlig text (SV): Lägsta hastighet
- Slutlig text (SV): Lägsta hastighet
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36581 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::payload_reset_percentage`

- Källtext (EN): A special payload that resets the fan speed percentage state attribute to unknown when received at the percentage state topic.
- Befintlig text (SV): En särskild nyttolast som återställer tillståndsattributet för fläktens hastighet i procent till okänt när den tas emot på topic för procenttillstånd.
- Slutlig text (SV): En särskild nyttolast som återställer tillståndsattributet för fläktens hastighet i procent till okänt när den tas emot på MQTT-ämnet för procenttillstånd.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och gör referensen till MQTT tydlig.

## 36582 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::percentage_command_template`

- Källtext (EN): A [template]({command_templating_url}) to compose the payload to be published at the percentage command topic.
- Befintlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som ska publiceras till topic för procentkommandon.
- Slutlig text (SV): En [mall]({command_templating_url}) som skapar nyttolasten som publiceras på ämnet för procentkommandon.
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och gör formuleringen smidigare.

## 36583 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::percentage_command_topic`

- Källtext (EN): The MQTT topic to publish commands to change the fan speed state based on a percentage setting. The value shall be in the range from "speed range min" to "speed range max". [Learn more.]({url}#percentage_command_topic)
- Befintlig text (SV): Det MQTT-topic som kommandon för att ändra fläktens hastighet utifrån en procentinställning publiceras till. Värdet ska ligga inom intervallet från ”lägsta hastighet” till ”högsta hastighet”. [Läs mer.]({url}#percentage_command_topic)
- Slutlig text (SV): MQTT-ämnet där kommandon publiceras för att ändra fläktens hastighet med ett procentvärde. Värdet ska ligga inom intervallet från ”lägsta hastighet” till ”högsta hastighet”. [Läs mer.]({url}#percentage_command_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och förtydligar sambandet mellan hastighet och procentvärde.

## 36584 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::percentage_state_topic`

- Källtext (EN): The MQTT topic subscribed to receive fan speed state. This is a value in the range from "speed range min" to "speed range max". [Learn more.]({url}#percentage_state_topic)
- Befintlig text (SV): Det MQTT-topic som Home Assistant prenumererar på för att ta emot fläktens hastighet. Värdet ligger inom intervallet från ”lägsta hastighet” till ”högsta hastighet”. [Läs mer.]({url}#percentage_state_topic)
- Slutlig text (SV): MQTT-ämnet som Home Assistant prenumererar på för att ta emot fläktens hastighetsvärde. Värdet ligger inom intervallet från ”lägsta hastighet” till ”högsta hastighet”. [Läs mer.]({url}#percentage_state_topic)
- Bedömning: saved-and-read-back; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Motivering: Byter topic mot ämne och preciserar att ämnet innehåller ett hastighetsvärde.

## 36585 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::percentage_value_template`

- Källtext (EN): Defines a [template]({value_templating_url}) to extract the speed percentage value.
- Befintlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta hastigheten i procent.
- Slutlig text (SV): Definierar en [mall]({value_templating_url}) för att hämta hastigheten i procent.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36586 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::speed_range_max`

- Källtext (EN): The maximum of numeric output range (representing 100 %). The percentage step is 100 / number of speeds within the "speed range".
- Befintlig text (SV): Det maximala värdet i det numeriska utgångsintervallet (motsvarande 100 %). Procentsteget är 100 dividerat med antalet hastigheter inom ”hastighetsintervallet”.
- Slutlig text (SV): Det maximala värdet i det numeriska utgångsintervallet (motsvarande 100 %). Procentsteget är 100 dividerat med antalet hastigheter inom ”hastighetsintervallet”.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36587 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::data_description::speed_range_min`

- Källtext (EN): The minimum of numeric output range (off not included, so speed_range_min - 1 represents 0 %). The percentage step is 100 / the number of speeds within the "speed range".
- Befintlig text (SV): Det minsta värdet i det numeriska utgångsintervallet (läget ”av” ingår inte, så speed_range_min - 1 motsvarar 0 %). Procentsteget är 100 dividerat med antalet hastigheter inom ”hastighetsintervallet”.
- Slutlig text (SV): Det minsta värdet i det numeriska utgångsintervallet (läget ”av” ingår inte, så speed_range_min - 1 motsvarar 0 %). Procentsteget är 100 dividerat med antalet hastigheter inom ”hastighetsintervallet”.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36588 — `component::mqtt::config_subentries::device::step::mqtt_platform_config::sections::fan_speed_settings::name`

- Källtext (EN): Speed settings
- Befintlig text (SV): Hastighetsinställningar
- Slutlig text (SV): Hastighetsinställningar
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36589 — `component::mqtt::selector::platform::options::fan`

- Källtext (EN): Fan
- Befintlig text (SV): Fläkt
- Slutlig text (SV): Fläkt
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::fan::title`

## 36590 — `component::statistics::config::step::options::data::entity_id`

- Källtext (EN): Entity
- Befintlig text (SV): Entitet
- Slutlig text (SV): Entitet
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::user::data::entity_id`

## 36591 — `component::statistics::config::step::options::data::state_characteristic`

- Källtext (EN): Statistic characteristic
- Befintlig text (SV): Statistikmått
- Slutlig text (SV): Statistikmått
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::state_characteristic::data::state_characteristic`

## 36592 — `component::statistics::config::step::options::data_description::entity_id`

- Källtext (EN): Entity to get statistics from.
- Befintlig text (SV): Entitet att hämta statistik från.
- Slutlig text (SV): Entitet att hämta statistik från.
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::user::data_description::entity_id`

## 36593 — `component::statistics::config::step::options::data_description::state_characteristic`

- Källtext (EN): The statistic characteristic that should be used as the state of the sensor.
- Befintlig text (SV): Det statistikmått som ska användas som sensorns tillstånd.
- Slutlig text (SV): Det statistikmått som ska användas som sensorns tillstånd.
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::state_characteristic::data_description::state_characteristic`

## 36594 — `component::statistics::options::step::init::data::entity_id`

- Källtext (EN): Entity
- Befintlig text (SV): Entitet
- Slutlig text (SV): Entitet
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::user::data::entity_id`

## 36595 — `component::statistics::options::step::init::data::state_characteristic`

- Källtext (EN): Statistic characteristic
- Befintlig text (SV): Statistikmått
- Slutlig text (SV): Statistikmått
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::state_characteristic::data::state_characteristic`

## 36596 — `component::statistics::options::step::init::data_description::entity_id`

- Källtext (EN): Entity to get statistics from.
- Befintlig text (SV): Entitet att hämta statistik från.
- Slutlig text (SV): Entitet att hämta statistik från.
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::user::data_description::entity_id`

## 36597 — `component::statistics::options::step::init::data_description::state_characteristic`

- Källtext (EN): The statistic characteristic that should be used as the state of the sensor.
- Befintlig text (SV): Det statistikmått som ska användas som sensorns tillstånd.
- Slutlig text (SV): Det statistikmått som ska användas som sensorns tillstånd.
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::statistics::config::step::state_characteristic::data_description::state_characteristic`

## 36598 — `component::androidtv_remote::options::step::apps::data_description::app_icon`

- Källtext (EN): Image URL. From the Play Store app page, right click on the icon and select 'Copy image address' and then paste it here. Alternatively, download the image, upload it under /config/www/ and use the URL /local/filename
- Befintlig text (SV): Bildens URL. Högerklicka på ikonen på appens sida i Google Play Butik och välj ”Kopiera bildadress”. Klistra sedan in adressen här. Alternativt kan du ladda ner bilden, ladda upp den under `/config/www/` och använda URL:en `/local/filename`.
- Slutlig text (SV): Bildens URL. Högerklicka på ikonen på appens sida i Google Play Butik och välj ”Kopiera bildadress”. Klistra sedan in adressen här. Alternativt kan du ladda ner bilden, ladda upp den under `/config/www/` och använda URL:en `/local/filename`.
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36599 — `component::androidtv_remote::options::step::apps::data_description::app_id`

- Källtext (EN): E.g. {example_app_id} for {example_app_play_store_url}
- Befintlig text (SV): T.ex. {example_app_id} för {example_app_play_store_url}
- Slutlig text (SV): T.ex. {example_app_id} för {example_app_play_store_url}
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36600 — `component::comelit::entity::climate::thermostat::state_attributes::preset_mode::state::automatic`

- Källtext (EN): Auto
- Befintlig text (SV): Auto
- Slutlig text (SV): Auto
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::state::auto`

## 36601 — `component::comelit::entity::climate::thermostat::state_attributes::preset_mode::state::manual`

- Källtext (EN): Manual
- Befintlig text (SV): Manuell
- Slutlig text (SV): Manuell
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::state::manual`

## 36602 — `component::smartthings::entity::sensor::cooler_temperature::name`

- Källtext (EN): Fridge temperature
- Befintlig text (SV): Kylskåpstemperatur
- Slutlig text (SV): Kylskåpstemperatur
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36603 — `component::smartthings::entity::sensor::freezer_temperature::name`

- Källtext (EN): Freezer temperature
- Befintlig text (SV): Frystemperatur
- Slutlig text (SV): Frystemperatur
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36604 — `component::paperless_ngx::config::abort::reauth_successful`

- Källtext (EN): Re-authentication was successful
- Befintlig text (SV): Återautentisering lyckades
- Slutlig text (SV): Återautentisering lyckades
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36605 — `component::paperless_ngx::config::abort::reconfigure_successful`

- Källtext (EN): Reconfiguration was successful
- Befintlig text (SV): Omkonfigureringen lyckades
- Slutlig text (SV): Omkonfigureringen lyckades
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36606 — `component::paperless_ngx::config::step::reauth_confirm::data::api_key`

- Källtext (EN): API key
- Befintlig text (SV): API-nyckel
- Slutlig text (SV): API-nyckel
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::config_flow::data::api_key`

## 36607 — `component::paperless_ngx::config::step::reauth_confirm::data_description::api_key`

- Källtext (EN): API key to connect to the Paperless-ngx API
- Befintlig text (SV): API-nyckel för att ansluta till Paperless-ngx-API:et
- Slutlig text (SV): API-nyckel för att ansluta till Paperless-ngx-API:et
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::paperless_ngx::config::step::user::data_description::api_key`

## 36608 — `component::paperless_ngx::config::step::reauth_confirm::title`

- Källtext (EN): Re-auth Paperless-ngx instance
- Befintlig text (SV): Återautentisera Paperless-ngx-instansen
- Slutlig text (SV): Återautentisera Paperless-ngx-instansen
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36609 — `component::paperless_ngx::config::step::reconfigure::data::api_key`

- Källtext (EN): API key
- Befintlig text (SV): API-nyckel
- Slutlig text (SV): API-nyckel
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::config_flow::data::api_key`

## 36610 — `component::paperless_ngx::config::step::reconfigure::data::url`

- Källtext (EN): URL
- Befintlig text (SV): URL
- Slutlig text (SV): URL
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `common::config_flow::data::url`

## 36611 — `component::paperless_ngx::config::step::reconfigure::data_description::api_key`

- Källtext (EN): API key to connect to the Paperless-ngx API
- Befintlig text (SV): API-nyckel för att ansluta till Paperless-ngx-API:et
- Slutlig text (SV): API-nyckel för att ansluta till Paperless-ngx-API:et
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::paperless_ngx::config::step::user::data_description::api_key`

## 36612 — `component::paperless_ngx::config::step::reconfigure::data_description::url`

- Källtext (EN): URL to connect to the Paperless-ngx instance
- Befintlig text (SV): URL för att ansluta till Paperless-ngx-instansen
- Slutlig text (SV): URL för att ansluta till Paperless-ngx-instansen
- Bedömning: reference-live-owner-verified; källa: reference; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Referensmål: `component::paperless_ngx::config::step::user::data_description::url`

## 36613 — `component::paperless_ngx::config::step::reconfigure::title`

- Källtext (EN): Reconfigure Paperless-ngx instance
- Befintlig text (SV): Konfigurera om Paperless-ngx-instansen
- Slutlig text (SV): Konfigurera om Paperless-ngx-instansen
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.

## 36614 — `component::amazon_devices::common::data_code`

- Källtext (EN): One-time password (OTP code)
- Befintlig text (SV): Engångslösenord (OTP-kod)
- Slutlig text (SV): Engångslösenord (OTP-kod)
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_code`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36615 — `component::amazon_devices::common::data_country`

- Källtext (EN): Country code
- Befintlig text (SV): Landskod
- Slutlig text (SV): Landskod
- Bedömning: source-path-follow-up; källa: source-path-follow-up; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Uppföljning: Landskodskällan saknar aktuell motsvarighet i alexa_devices; ingen säker exakt ägare hittades.

## 36616 — `component::amazon_devices::common::data_description_code`

- Källtext (EN): The one-time password to log in to your account. Currently, only tokens from OTP applications are supported.
- Befintlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast engångskoder från autentiseringsappar.
- Slutlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast koder från OTP-appar.
- Bedömning: saved-and-read-back; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_code`; engelska och svenska kontrollerade mot ägarnyckeln.
- Motivering: Aktuell HA-källtext refererar till denna delade Alexa Devices-nyckel; synkroniserar äldre Lokalise-nyckel med live-översättningen av exakt samma källsträng.

## 36617 — `component::amazon_devices::common::data_description_country`

- Källtext (EN): The country of your Amazon account.
- Befintlig text (SV): Landet för ditt Amazon-konto.
- Slutlig text (SV): Landet för ditt Amazon-konto.
- Bedömning: source-path-follow-up; källa: source-path-follow-up; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Uppföljning: Landbeskrivningen finns inte längre i aktuell alexa_devices-källtext och saknar exakt referensägare.

## 36618 — `component::amazon_devices::common::data_description_password`

- Källtext (EN): The password of your Amazon account.
- Befintlig text (SV): Lösenordet för ditt Amazon-konto.
- Slutlig text (SV): Lösenordet för ditt Amazon-konto.
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_password`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36619 — `component::amazon_devices::common::data_description_username`

- Källtext (EN): The email address of your Amazon account.
- Befintlig text (SV): E-postadressen för ditt Amazon-konto.
- Slutlig text (SV): E-postadressen för ditt Amazon-konto.
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_username`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36620 — `component::amazon_devices::config::abort::already_configured`

- Källtext (EN): Service is already configured
- Befintlig text (SV): Tjänsten är redan konfigurerad
- Slutlig text (SV): Tjänsten är redan konfigurerad
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::abort::already_configured_service`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36621 — `component::amazon_devices::config::abort::cannot_connect`

- Källtext (EN): Failed to connect
- Befintlig text (SV): Det gick inte att ansluta
- Slutlig text (SV): Det gick inte att ansluta
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::cannot_connect`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36622 — `component::amazon_devices::config::abort::invalid_auth`

- Källtext (EN): Invalid authentication
- Befintlig text (SV): Ogiltig autentisering
- Slutlig text (SV): Ogiltig autentisering
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::invalid_auth`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36623 — `component::amazon_devices::config::abort::unknown`

- Källtext (EN): Unexpected error
- Befintlig text (SV): Oväntat fel
- Slutlig text (SV): Oväntat fel
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::unknown`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36624 — `component::amazon_devices::config::error::cannot_connect`

- Källtext (EN): Failed to connect
- Befintlig text (SV): Det gick inte att ansluta
- Slutlig text (SV): Det gick inte att ansluta
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::cannot_connect`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36625 — `component::amazon_devices::config::error::invalid_auth`

- Källtext (EN): Invalid authentication
- Befintlig text (SV): Ogiltig autentisering
- Slutlig text (SV): Ogiltig autentisering
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::invalid_auth`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36626 — `component::amazon_devices::config::error::unknown`

- Källtext (EN): Unexpected error
- Befintlig text (SV): Oväntat fel
- Slutlig text (SV): Oväntat fel
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::error::unknown`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36627 — `component::amazon_devices::config::flow_title`

- Källtext (EN): {username}
- Befintlig text (SV): {username}
- Slutlig text (SV): {username}
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::config::flow_title`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36628 — `component::amazon_devices::config::step::user::data::code`

- Källtext (EN): The one-time password to log in to your account. Currently, only tokens from OTP applications are supported.
- Befintlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast engångskoder från autentiseringsappar.
- Slutlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast koder från OTP-appar.
- Bedömning: saved-and-read-back; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_code`; engelska och svenska kontrollerade mot ägarnyckeln.
- Motivering: Aktuell HA-källtext refererar till denna delade Alexa Devices-nyckel; synkroniserar äldre Lokalise-nyckel med live-översättningen av exakt samma källsträng.

## 36629 — `component::amazon_devices::config::step::user::data::country`

- Källtext (EN): Country code
- Befintlig text (SV): Landskod
- Slutlig text (SV): Landskod
- Bedömning: source-path-follow-up; källa: source-path-follow-up; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Uppföljning: User country-fältet finns inte i aktuell alexa_devices-källtext och saknar exakt referensägare.

## 36630 — `component::amazon_devices::config::step::user::data::password`

- Källtext (EN): Password
- Befintlig text (SV): Lösenord
- Slutlig text (SV): Lösenord
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::data::password`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36631 — `component::amazon_devices::config::step::user::data::username`

- Källtext (EN): Username
- Befintlig text (SV): Användarnamn
- Slutlig text (SV): Användarnamn
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `common::config_flow::data::username`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36632 — `component::amazon_devices::config::step::user::data_description::code`

- Källtext (EN): The one-time password to log in to your account. Currently, only tokens from OTP applications are supported.
- Befintlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast engångskoder från autentiseringsappar.
- Slutlig text (SV): Engångslösenordet för att logga in på ditt konto. För närvarande stöds endast koder från OTP-appar.
- Bedömning: saved-and-read-back; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_code`; engelska och svenska kontrollerade mot ägarnyckeln.
- Motivering: Aktuell HA-källtext refererar till denna delade Alexa Devices-nyckel; synkroniserar äldre Lokalise-nyckel med live-översättningen av exakt samma källsträng.

## 36633 — `component::amazon_devices::config::step::user::data_description::country`

- Källtext (EN): The country of your Amazon account.
- Befintlig text (SV): Landet för ditt Amazon-konto.
- Slutlig text (SV): Landet för ditt Amazon-konto.
- Bedömning: source-path-follow-up; källa: source-path-follow-up; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Uppföljning: User country-beskrivningen finns inte i aktuell alexa_devices-källtext och saknar exakt referensägare.

## 36634 — `component::amazon_devices::config::step::user::data_description::password`

- Källtext (EN): The password of your Amazon account.
- Befintlig text (SV): Lösenordet för ditt Amazon-konto.
- Slutlig text (SV): Lösenordet för ditt Amazon-konto.
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_password`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36635 — `component::amazon_devices::config::step::user::data_description::username`

- Källtext (EN): The email address of your Amazon account.
- Befintlig text (SV): E-postadressen för ditt Amazon-konto.
- Slutlig text (SV): E-postadressen för ditt Amazon-konto.
- Bedömning: reference-live-owner-verified; källa: source-alias; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Aktuellt källalias: `component::alexa_devices::common::data_description_username`; engelska och svenska kontrollerade mot ägarnyckeln.

## 36636 — `component::amazon_devices::entity::binary_sensor::bluetooth::name`

- Källtext (EN): Bluetooth
- Befintlig text (SV): Bluetooth
- Slutlig text (SV): Bluetooth
- Bedömning: source-path-follow-up; källa: source-path-follow-up; tidigare rapporterad: ja; Lokalise API readback: verifierad.
- Uppföljning: Bluetooth-entiteten finns inte i aktuell alexa_devices-källtext; samma engelska ord räcker inte för att fastställa rätt funktion eller ägare.

## 36637 — `component::zha::entity::number::update_frequency::name`

- Källtext (EN): Update frequency
- Befintlig text (SV): Uppdateringsfrekvens
- Slutlig text (SV): Uppdateringsfrekvens
- Bedömning: reviewed-no-change; källa: source-match; tidigare rapporterad: ja; Lokalise API readback: verifierad.
