# Radgranskning 0318 · position 38 678–38 797

## 38678 — `component::template::config::step::cover::data_description::state`

- Källtext: `Defines a template to get the state of the cover. Valid output values from the template are `open`, `opening`, `closing` and `closed` which are directly mapped to the corresponding states. If both a state and a position are specified, only `opening` and `closing` are set from the state template.`
- Tidigare måltext: Definierar en mall som hämtar skyddets tillstånd. Giltiga utdatavärden från mallen är `open`, `opening`, `closing` och `closed`, som direkt motsvarar tillstånden. Om både ett tillstånd och en position anges hämtas endast `opening` och `closing` från mallen för tillståndet.
- Granskad måltext: Definierar en mall som hämtar skyddets tillstånd. Giltiga utdatavärden från mallen är `open`, `opening`, `closing` och `closed`, som direkt motsvarar tillstånden. Om både ett tillstånd och en position anges hämtas endast `opening` och `closing` från mallen för tillståndet.
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Befintlig måltext granskades och markerades verifierad via API; read-back bekräftar `is_unverified=false`.

## 38679 — `component::template::config::step::cover::data_description::stop_cover`

- Källtext: `Defines actions to run when the cover is stopped.`
- Tidigare måltext: Anger vilka åtgärder som körs när skyddet stoppas.
- Granskad måltext: Anger vilka åtgärder som körs när skyddet stoppas.
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Radgranskad i sammanhanget. Ingen ändring behövdes.

## 38680 — `component::template::config::step::cover::sections::advanced_options::data::availability`

- Källtext: `Availability`
- Tidigare måltext: Tillgänglighet
- Granskad måltext: Tillgänglighet
- Källkontroll: Äldre källsökväg är en referens till `component::template::common::availability`; aktuell ägare `component::template::common::availability` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::availability` → Tillgänglighet.

## 38681 — `component::template::config::step::cover::sections::advanced_options::name`

- Källtext: `Advanced options`
- Tidigare måltext: Ytterligare alternativ
- Granskad måltext: Ytterligare alternativ
- Källkontroll: Äldre källsökväg är en referens till `component::template::common::advanced_options`; aktuell ägare `component::template::common::additional_options` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::advanced_options` → Ytterligare alternativ.

## 38682 — `component::template::config::step::cover::title`

- Källtext: `Template cover`
- Tidigare måltext: Mall för skydd
- Granskad måltext: Mall för skydd
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Radgranskad i sammanhanget. Ingen ändring behövdes.

## 38683 — `component::template::config::step::user::menu_options::cover`

- Källtext: `Cover`
- Tidigare måltext: Jalusi
- Granskad måltext: Jalusi
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::title` → Jalusi.

## 38684 — `component::template::options::step::cover::data::close_cover`

- Källtext: `Actions on close`
- Tidigare måltext: Åtgärder vid stängning
- Granskad måltext: Åtgärder vid stängning
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data::close_cover` → Åtgärder vid stängning.

## 38685 — `component::template::options::step::cover::data::device_id`

- Källtext: `Device`
- Tidigare måltext: Enhet
- Granskad måltext: Enhet
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `common::config_flow::data::device` → Enhet.

## 38686 — `component::template::options::step::cover::data::open_cover`

- Källtext: `Actions on open`
- Tidigare måltext: Åtgärder vid öppning
- Granskad måltext: Åtgärder vid öppning
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data::open_cover` → Åtgärder vid öppning.

## 38687 — `component::template::options::step::cover::data::position`

- Källtext: `Position`
- Tidigare måltext: Position
- Granskad måltext: Position
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data::position` → Position.

## 38688 — `component::template::options::step::cover::data::set_cover_position`

- Källtext: `Actions on set position`
- Tidigare måltext: Åtgärder när positionen ställs in
- Granskad måltext: Åtgärder när positionen ställs in
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data::set_cover_position` → Åtgärder när positionen ställs in.

## 38689 — `component::template::options::step::cover::data::state`

- Källtext: `State`
- Tidigare måltext: Tillstånd
- Granskad måltext: Tillstånd
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::state` → Tillstånd.

## 38690 — `component::template::options::step::cover::data::stop_cover`

- Källtext: `Actions on stop`
- Tidigare måltext: Åtgärder vid stopp
- Granskad måltext: Åtgärder vid stopp
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data::stop_cover` → Åtgärder vid stopp.

## 38691 — `component::template::options::step::cover::data_description::close_cover`

- Källtext: `Defines actions to run when the cover is closed.`
- Tidigare måltext: Definierar vilka åtgärder som körs när skyddet stängs.
- Granskad måltext: Definierar vilka åtgärder som körs när skyddet stängs.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::close_cover` → Definierar vilka åtgärder som körs när skyddet stängs..

## 38692 — `component::template::options::step::cover::data_description::device_id`

- Källtext: `Select a device to link to this entity.`
- Tidigare måltext: Välj en enhet att länka till den här entiteten.
- Granskad måltext: Välj en enhet att länka till den här entiteten.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::device_id_description` → Välj en enhet att länka till den här entiteten..

## 38693 — `component::template::options::step::cover::data_description::open_cover`

- Källtext: `Defines actions to run when the cover is opened.`
- Tidigare måltext: Definierar vilka åtgärder som körs när skyddet öppnas.
- Granskad måltext: Definierar vilka åtgärder som körs när skyddet öppnas.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::open_cover` → Definierar vilka åtgärder som körs när skyddet öppnas..

## 38694 — `component::template::options::step::cover::data_description::position`

- Källtext: `Defines a template to get the position of the cover. Value values are numbers between `0` (`closed`) and `100` (`open`).`
- Tidigare måltext: Definierar en mall som hämtar skyddets öppningsgrad. Värdet ska vara ett tal mellan `0` (`closed`) och `100` (`open`).
- Granskad måltext: Definierar en mall som hämtar skyddets öppningsgrad. Värdet ska vara ett tal mellan `0` (`closed`) och `100` (`open`).
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::position` → Definierar en mall som hämtar skyddets öppningsgrad. Värdet ska vara ett tal mellan `0` (`closed`) och `100` (`open`)..

## 38695 — `component::template::options::step::cover::data_description::set_cover_position`

- Källtext: `Defines actions to run when the cover is given a `set_cover_position` command. Receives variable `position`.`
- Tidigare måltext: Definierar vilka åtgärder som körs när skyddet får kommandot `set_cover_position`. Variabeln `position` är tillgänglig.
- Granskad måltext: Definierar vilka åtgärder som körs när skyddet får kommandot `set_cover_position`. Variabeln `position` är tillgänglig.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::set_cover_position` → Definierar vilka åtgärder som körs när skyddet får kommandot `set_cover_position`. Variabeln `position` är tillgänglig..

## 38696 — `component::template::options::step::cover::data_description::state`

- Källtext: `Defines a template to get the state of the cover. Valid output values from the template are `open`, `opening`, `closing` and `closed` which are directly mapped to the corresponding states. If both a state and a position are specified, only `opening` and `closing` are set from the state template.`
- Tidigare måltext: Definierar en mall som hämtar skyddets tillstånd. Giltiga utdatavärden från mallen är `open`, `opening`, `closing` och `closed`, som direkt motsvarar tillstånden. Om både ett tillstånd och en position anges hämtas endast `opening` och `closing` från mallen för tillståndet.
- Granskad måltext: Definierar en mall som hämtar skyddets tillstånd. Giltiga utdatavärden från mallen är `open`, `opening`, `closing` och `closed`, som direkt motsvarar tillstånden. Om både ett tillstånd och en position anges hämtas endast `opening` och `closing` från mallen för tillståndet.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::state` → Definierar en mall som hämtar skyddets tillstånd. Giltiga utdatavärden från mallen är `open`, `opening`, `closing` och `closed`, som direkt motsvarar tillstånden. Om både ett tillstånd och en position anges hämtas endast `opening` och `closing` från mallen för tillståndet..

## 38697 — `component::template::options::step::cover::data_description::stop_cover`

- Källtext: `Defines actions to run when the cover is stopped.`
- Tidigare måltext: Anger vilka åtgärder som körs när skyddet stoppas.
- Granskad måltext: Anger vilka åtgärder som körs när skyddet stoppas.
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::data_description::stop_cover` → Anger vilka åtgärder som körs när skyddet stoppas..

## 38698 — `component::template::options::step::cover::sections::advanced_options::data::availability`

- Källtext: `Availability`
- Tidigare måltext: Tillgänglighet
- Granskad måltext: Tillgänglighet
- Källkontroll: Äldre källsökväg är en referens till `component::template::common::availability`; aktuell ägare `component::template::common::availability` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::availability` → Tillgänglighet.

## 38699 — `component::template::options::step::cover::sections::advanced_options::name`

- Källtext: `Advanced options`
- Tidigare måltext: Ytterligare alternativ
- Granskad måltext: Ytterligare alternativ
- Källkontroll: Äldre källsökväg är en referens till `component::template::common::advanced_options`; aktuell ägare `component::template::common::additional_options` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::common::advanced_options` → Ytterligare alternativ.

## 38700 — `component::template::options::step::cover::title`

- Källtext: `Template cover`
- Tidigare måltext: Mall för skydd
- Granskad måltext: Mall för skydd
- Källkontroll: Aktuell Core-källa: referensnyckel; live-ägaren jämfördes.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-38657-38776-references.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::template::config::step::cover::title` → Mall för skydd.

## 38701 — `component::template::selector::cover_device_class::options::awning`

- Källtext: `Awning`
- Tidigare måltext: Markis
- Granskad måltext: Markis
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::awning::name`; aktuell ägare `component::cover::entity_component::awning::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::awning::name` → Markis.

## 38702 — `component::template::selector::cover_device_class::options::blind`

- Källtext: `Blind`
- Tidigare måltext: Persienn
- Granskad måltext: Persienn
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::blind::name`; aktuell ägare `component::cover::entity_component::blind::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::blind::name` → Persienn.

## 38703 — `component::template::selector::cover_device_class::options::curtain`

- Källtext: `Curtain`
- Tidigare måltext: Gardin
- Granskad måltext: Gardin
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::curtain::name`; aktuell ägare `component::cover::entity_component::curtain::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::curtain::name` → Gardin.

## 38704 — `component::template::selector::cover_device_class::options::damper`

- Källtext: `Damper`
- Tidigare måltext: Spjäll
- Granskad måltext: Spjäll
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::damper::name`; aktuell ägare `component::cover::entity_component::damper::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::damper::name` → Spjäll.

## 38705 — `component::template::selector::cover_device_class::options::door`

- Källtext: `Door`
- Tidigare måltext: Dörr
- Granskad måltext: Dörr
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::door::name`; aktuell ägare `component::cover::entity_component::door::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::door::name` → Dörr.

## 38706 — `component::template::selector::cover_device_class::options::garage`

- Källtext: `Garage`
- Tidigare måltext: Garageport
- Granskad måltext: Garageport
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::garage::name`; aktuell ägare `component::cover::entity_component::garage::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::garage::name` → Garageport.

## 38707 — `component::template::selector::cover_device_class::options::gate`

- Källtext: `Gate`
- Tidigare måltext: Grind
- Granskad måltext: Grind
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::gate::name`; aktuell ägare `component::cover::entity_component::gate::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::gate::name` → Grind.

## 38708 — `component::template::selector::cover_device_class::options::shade`

- Källtext: `Shade`
- Tidigare måltext: Solskydd
- Granskad måltext: Rullgardin
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::shade::name`; aktuell ägare `component::cover::entity_component::shade::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Synkas med den aktuella referensägaren för cover-device-class `shade`; dess verifierade måltext är `Rullgardin`. Ändringen sparades i Lokalise och API-lästes tillbaka. Referensägare: `component::cover::entity_component::shade::name` → Rullgardin.

## 38709 — `component::template::selector::cover_device_class::options::shutter`

- Källtext: `Shutter`
- Tidigare måltext: Jalusi
- Granskad måltext: Fönsterlucka
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::shutter::name`; aktuell ägare `component::cover::entity_component::shutter::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Synkas med den aktuella referensägaren för cover-device-class `shutter`; dess verifierade måltext är `Fönsterlucka`. Ändringen sparades i Lokalise och API-lästes tillbaka. Referensägare: `component::cover::entity_component::shutter::name` → Fönsterlucka.

## 38710 — `component::template::selector::cover_device_class::options::window`

- Källtext: `Window`
- Tidigare måltext: Fönster
- Granskad måltext: Fönster
- Källkontroll: Äldre källsökväg är en referens till `component::cover::entity_component::window::name`; aktuell ägare `component::cover::entity_component::window::name` och dess svenska måltext kontrollerades.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Referensägare: `component::cover::entity_component::window::name` → Fönster.

## 38711 — `component::alexa_devices::common::device_id_description`

- Källtext: `The ID of the device to send the command to.`
- Tidigare måltext: ID:t för enheten som kommandot ska skickas till.
- Granskad måltext: ID:t för enheten som kommandot ska skickas till.
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-26-reviewed-core-39137-39256-references.json, 2026-11-25-reviewed-core-26851-26970.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Radgranskad i sammanhanget. Ingen ändring behövdes.

## 38712 — `component::alexa_devices::exceptions::device_serial_number_missing::message`

- Källtext: `Device serial number missing: {device_id}`
- Tidigare måltext: Enhetens serienummer saknas: {device_id}
- Granskad måltext: Enhetens serienummer saknas: {device_id}
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Radgranskad i sammanhanget. Ingen ändring behövdes.

## 38713 — `component::alexa_devices::exceptions::entry_not_loaded::message`

- Källtext: `Entry not loaded: {entry}`
- Tidigare måltext: Konfigurationsposten har inte lästs in: {entry}
- Granskad måltext: Konfigurationsposten har inte lästs in: {entry}
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Äldre Alexa-felnyckel verifierad i källhistoriken; saknas i aktuell Core och behålls som historisk Lokalise-post.

## 38714 — `component::alexa_devices::exceptions::invalid_device_id::message`

- Källtext: `Invalid device ID specified: {device_id}`
- Tidigare måltext: Ogiltigt enhets-ID angavs: {device_id}
- Granskad måltext: Ogiltigt enhets-ID angavs: {device_id}
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Äldre Alexa-felnyckel verifierad i källhistoriken; saknas i aktuell Core och behålls som historisk Lokalise-post.

## 38715 — `component::alexa_devices::exceptions::invalid_sound_value::message`

- Källtext: `Invalid sound {sound} specified`
- Tidigare måltext: Ogiltigt ljudvärde har angetts: {sound}
- Granskad måltext: Ogiltigt ljudvärde har angetts: {sound}
- Källkontroll: Aktuell Core-källa: direkt match.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776-tmx.json, 2026-11-26-reviewed-core-38657-38776.json, granskning-36245-36274.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Radgranskad i sammanhanget. Ingen ändring behövdes.

## 38716 — `component::alexa_devices::selector::sound::options::air_horn`

- Källtext: `Air Horn`
- Tidigare måltext: Signalhorn
- Granskad måltext: Signalhorn
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38717 — `component::alexa_devices::selector::sound::options::air_horns`

- Källtext: `Air Horns`
- Tidigare måltext: Flera signalhorn
- Granskad måltext: Flera signalhorn
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38718 — `component::alexa_devices::selector::sound::options::airboat`

- Källtext: `Airboat`
- Tidigare måltext: Luftbåt
- Granskad måltext: Luftbåt
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38719 — `component::alexa_devices::selector::sound::options::airport`

- Källtext: `Airport`
- Tidigare måltext: Flygplats
- Granskad måltext: Flygplats
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38720 — `component::alexa_devices::selector::sound::options::aliens`

- Källtext: `Aliens`
- Tidigare måltext: Utomjordingar
- Granskad måltext: Utomjordingar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38721 — `component::alexa_devices::selector::sound::options::amzn_sfx_airplane_takeoff_whoosh`

- Källtext: `Airplane Takeoff Whoosh`
- Tidigare måltext: Flygplan lyfter med ett sus
- Granskad måltext: Flygplan lyfter med ett sus
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38722 — `component::alexa_devices::selector::sound::options::amzn_sfx_army_march_clank_7x`

- Källtext: `Army March Clank 7x`
- Tidigare måltext: Armémarsch med metallklirr, 7 gånger
- Granskad måltext: Armémarsch med metallklirr, 7 gånger
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38723 — `component::alexa_devices::selector::sound::options::amzn_sfx_army_march_large_8x`

- Källtext: `Army March Large 8x`
- Tidigare måltext: Stor armémarsch, 8 gånger
- Granskad måltext: Stor armémarsch, 8 gånger
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38724 — `component::alexa_devices::selector::sound::options::amzn_sfx_army_march_small_8x`

- Källtext: `Army March Small 8x`
- Tidigare måltext: Liten armémarsch, 8 gånger
- Granskad måltext: Liten armémarsch, 8 gånger
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38725 — `component::alexa_devices::selector::sound::options::amzn_sfx_baby_big_cry`

- Källtext: `Baby Big Cry`
- Tidigare måltext: Högljudd bebisgråt
- Granskad måltext: Högljudd bebisgråt
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38726 — `component::alexa_devices::selector::sound::options::amzn_sfx_baby_cry`

- Källtext: `Baby Cry`
- Tidigare måltext: Bebisgråt
- Granskad måltext: Bebisgråt
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38727 — `component::alexa_devices::selector::sound::options::amzn_sfx_baby_fuss`

- Källtext: `Baby Fuss`
- Tidigare måltext: Gnällande bebis
- Granskad måltext: Gnällande bebis
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38728 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_group_clanks`

- Källtext: `Battle Group Clanks`
- Tidigare måltext: Metallklirr från en stridsgrupp
- Granskad måltext: Metallklirr från en stridsgrupp
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38729 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_man_grunts`

- Källtext: `Battle Man Grunts`
- Tidigare måltext: Krigare stönar
- Granskad måltext: Krigare stönar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38730 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_men_grunts`

- Källtext: `Battle Men Grunts`
- Tidigare måltext: Flera krigare stönar
- Granskad måltext: Flera krigare stönar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38731 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_men_horses`

- Källtext: `Battle Men Horses`
- Tidigare måltext: Krigare och hästar i strid
- Granskad måltext: Krigare och hästar i strid
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38732 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_noisy_clanks`

- Källtext: `Battle Noisy Clanks`
- Tidigare måltext: Högljutt metallklirr under strid
- Granskad måltext: Högljutt metallklirr under strid
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38733 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_yells_men`

- Källtext: `Battle Yells Men`
- Tidigare måltext: Män ropar i strid
- Granskad måltext: Män ropar i strid
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38734 — `component::alexa_devices::selector::sound::options::amzn_sfx_battle_yells_men_run`

- Källtext: `Battle Yells Men Run`
- Tidigare måltext: Män ropar och springer i strid
- Granskad måltext: Män ropar och springer i strid
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38735 — `component::alexa_devices::selector::sound::options::amzn_sfx_bear_groan_roar`

- Källtext: `Bear Groan Roar`
- Tidigare måltext: Björn morrar och ryter
- Granskad måltext: Björn morrar och ryter
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38736 — `component::alexa_devices::selector::sound::options::amzn_sfx_bear_roar_grumble`

- Källtext: `Bear Roar Grumble`
- Tidigare måltext: Björn ryter och morrar
- Granskad måltext: Björn ryter och morrar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38737 — `component::alexa_devices::selector::sound::options::amzn_sfx_bear_roar_small`

- Källtext: `Bear Roar Small`
- Tidigare måltext: Litet björnvrål
- Granskad måltext: Litet björnvrål
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38738 — `component::alexa_devices::selector::sound::options::amzn_sfx_beep_1x`

- Källtext: `Beep 1x`
- Tidigare måltext: Pip 1x
- Granskad måltext: Pip 1x
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38739 — `component::alexa_devices::selector::sound::options::amzn_sfx_bell_med_chime`

- Källtext: `Bell Med Chime`
- Tidigare måltext: Medelhög klockklang
- Granskad måltext: Medelhög klockklang
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38740 — `component::alexa_devices::selector::sound::options::amzn_sfx_bell_short_chime`

- Källtext: `Bell Short Chime`
- Tidigare måltext: Kort klockklang
- Granskad måltext: Kort klockklang
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38741 — `component::alexa_devices::selector::sound::options::amzn_sfx_bell_timer`

- Källtext: `Bell Timer`
- Tidigare måltext: Timerklocka ringer
- Granskad måltext: Timerklocka ringer
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38742 — `component::alexa_devices::selector::sound::options::amzn_sfx_bicycle_bell_ring`

- Källtext: `Bicycle Bell Ring`
- Tidigare måltext: Cykelklocka ringer
- Granskad måltext: Cykelklocka ringer
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38743 — `component::alexa_devices::selector::sound::options::amzn_sfx_bird_chickadee_chirp_1x`

- Källtext: `Bird Chickadee Chirp 1x`
- Tidigare måltext: Tita kvittrar (1 gång)
- Granskad måltext: Tita kvittrar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38744 — `component::alexa_devices::selector::sound::options::amzn_sfx_bird_chickadee_chirps`

- Källtext: `Bird Chickadee Chirps`
- Tidigare måltext: Tita kvittrar
- Granskad måltext: Tita kvittrar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38745 — `component::alexa_devices::selector::sound::options::amzn_sfx_bird_forest`

- Källtext: `Bird Forest`
- Tidigare måltext: Fågelsång i skogen
- Granskad måltext: Fågelsång i skogen
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38746 — `component::alexa_devices::selector::sound::options::amzn_sfx_bird_forest_short`

- Källtext: `Bird Forest Short`
- Tidigare måltext: Kort fågelsång i skogen
- Granskad måltext: Kort fågelsång i skogen
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38747 — `component::alexa_devices::selector::sound::options::amzn_sfx_bird_robin_chirp_1x`

- Källtext: `Bird Robin Chirp 1x`
- Tidigare måltext: Rödhake kvittrar (1 gång)
- Granskad måltext: Rödhake kvittrar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38748 — `component::alexa_devices::selector::sound::options::amzn_sfx_boing_long_1x`

- Källtext: `Boing Long 1x`
- Tidigare måltext: Långt boingljud
- Granskad måltext: Långt boingljud
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38749 — `component::alexa_devices::selector::sound::options::amzn_sfx_boing_med_1x`

- Källtext: `Boing Med 1x`
- Tidigare måltext: Medellångt boingljud
- Granskad måltext: Medellångt boingljud
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38750 — `component::alexa_devices::selector::sound::options::amzn_sfx_boing_short_1x`

- Källtext: `Boing Short 1x`
- Tidigare måltext: Kort boingljud
- Granskad måltext: Kort boingljud
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38751 — `component::alexa_devices::selector::sound::options::amzn_sfx_bus_drive_past`

- Källtext: `Bus Drive Past`
- Tidigare måltext: En buss kör förbi
- Granskad måltext: En buss kör förbi
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38752 — `component::alexa_devices::selector::sound::options::amzn_sfx_buzz_electronic`

- Källtext: `Buzz Electronic`
- Tidigare måltext: Elektroniskt surr
- Granskad måltext: Elektroniskt surr
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38753 — `component::alexa_devices::selector::sound::options::amzn_sfx_buzzer_loud_alarm`

- Källtext: `Buzzer Loud Alarm`
- Tidigare måltext: Högljutt larm från en summer
- Granskad måltext: Högljutt larm från en summer
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38754 — `component::alexa_devices::selector::sound::options::amzn_sfx_buzzer_small`

- Källtext: `Buzzer Small`
- Tidigare måltext: Liten summer
- Granskad måltext: Liten summer
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38755 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_accelerate`

- Källtext: `Car Accelerate`
- Tidigare måltext: En bil accelererar
- Granskad måltext: En bil accelererar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38756 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_accelerate_noisy`

- Källtext: `Car Accelerate Noisy`
- Tidigare måltext: En bil accelererar högljutt
- Granskad måltext: En bil accelererar högljutt
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38757 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_click_seatbelt`

- Källtext: `Car Click Seatbelt`
- Tidigare måltext: Bilbältet knäpps fast
- Granskad måltext: Bilbältet knäpps fast
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38758 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_close_door_1x`

- Källtext: `Car Close Door 1x`
- Tidigare måltext: Bildörr stängs
- Granskad måltext: Bildörr stängs
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38759 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_drive_past`

- Källtext: `Car Drive Past`
- Tidigare måltext: En bil kör förbi
- Granskad måltext: En bil kör förbi
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38760 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_honk_1x`

- Källtext: `Car Honk 1x`
- Tidigare måltext: Bil tutar (1 gång)
- Granskad måltext: Bil tutar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38761 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_honk_2x`

- Källtext: `Car Honk 2x`
- Tidigare måltext: Bil tutar (2 gånger)
- Granskad måltext: Bil tutar (2 gånger)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38762 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_honk_3x`

- Källtext: `Car Honk 3x`
- Tidigare måltext: Bil tutar (3 gånger)
- Granskad måltext: Bil tutar (3 gånger)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38763 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_honk_long_1x`

- Källtext: `Car Honk Long 1x`
- Tidigare måltext: Lång biltuta (1 gång)
- Granskad måltext: Lång biltuta (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38764 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_into_driveway`

- Källtext: `Car Into Driveway`
- Tidigare måltext: Bil kör in på uppfarten
- Granskad måltext: Bil kör in på uppfarten
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38765 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_into_driveway_fast`

- Källtext: `Car Into Driveway Fast`
- Tidigare måltext: Bil kör snabbt in på uppfarten
- Granskad måltext: Bil kör snabbt in på uppfarten
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38766 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_slam_door_1x`

- Källtext: `Car Slam Door 1x`
- Tidigare måltext: Bildörr slår igen
- Granskad måltext: Bildörr slår igen
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38767 — `component::alexa_devices::selector::sound::options::amzn_sfx_car_undo_seatbelt`

- Källtext: `Car Undo Seatbelt`
- Tidigare måltext: Bilbältet knäpps upp
- Granskad måltext: Bilbältet knäpps upp
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38768 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_angry_meow_1x`

- Källtext: `Cat Angry Meow 1x`
- Tidigare måltext: Arg katt jamar (1 gång)
- Granskad måltext: Arg katt jamar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38769 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_angry_screech_1x`

- Källtext: `Cat Angry Screech 1x`
- Tidigare måltext: Arg katt skriker (1 gång)
- Granskad måltext: Arg katt skriker (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38770 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_long_meow_1x`

- Källtext: `Cat Long Meow 1x`
- Tidigare måltext: Katt jamar länge (1 gång)
- Granskad måltext: Katt jamar länge (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38771 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_meow_1x`

- Källtext: `Cat Meow 1x`
- Tidigare måltext: Katt jamar (1 gång)
- Granskad måltext: Katt jamar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38772 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_purr`

- Källtext: `Cat Purr`
- Tidigare måltext: Katt spinner
- Granskad måltext: Katt spinner
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38773 — `component::alexa_devices::selector::sound::options::amzn_sfx_cat_purr_meow`

- Källtext: `Cat Purr Meow`
- Tidigare måltext: Katt spinner och jamar
- Granskad måltext: Katt spinner och jamar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38774 — `component::alexa_devices::selector::sound::options::amzn_sfx_chicken_cluck`

- Källtext: `Chicken Cluck`
- Tidigare måltext: Höna kacklar
- Granskad måltext: Höna kacklar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38775 — `component::alexa_devices::selector::sound::options::amzn_sfx_church_bell_1x`

- Källtext: `Church Bell 1x`
- Tidigare måltext: Kyrkklocka ringer (1 gång)
- Granskad måltext: Kyrkklocka ringer (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38776 — `component::alexa_devices::selector::sound::options::amzn_sfx_church_bells_ringing`

- Källtext: `Church Bells Ringing`
- Tidigare måltext: Kyrkklockor ringer
- Granskad måltext: Kyrkklockor ringer
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38657-38776.md, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38657-38776-tmx.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38777 — `component::alexa_devices::selector::sound::options::amzn_sfx_clear_throat_ahem`

- Källtext: `Clear Throat Ahem`
- Tidigare måltext: Någon harklar sig
- Granskad måltext: Någon harklar sig
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38778 — `component::alexa_devices::selector::sound::options::amzn_sfx_clock_ticking`

- Källtext: `Clock Ticking`
- Tidigare måltext: Klockan tickar
- Granskad måltext: Klockan tickar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38779 — `component::alexa_devices::selector::sound::options::amzn_sfx_clock_ticking_long`

- Källtext: `Clock Ticking Long`
- Tidigare måltext: Klockan tickar länge
- Granskad måltext: Klockan tickar länge
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38780 — `component::alexa_devices::selector::sound::options::amzn_sfx_copy_machine`

- Källtext: `Copy Machine`
- Tidigare måltext: Kopieringsmaskin
- Granskad måltext: Kopieringsmaskin
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38781 — `component::alexa_devices::selector::sound::options::amzn_sfx_cough`

- Källtext: `Cough`
- Tidigare måltext: Hosta
- Granskad måltext: Hosta
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38782 — `component::alexa_devices::selector::sound::options::amzn_sfx_crow_caw_1x`

- Källtext: `Crow Caw 1x`
- Tidigare måltext: Kråka kraxar (1 gång)
- Granskad måltext: Kråka kraxar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38783 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_applause`

- Källtext: `Crowd Applause`
- Tidigare måltext: Applåder från publiken
- Granskad måltext: Applåder från publiken
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-40817-40936.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38784 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_bar`

- Källtext: `Crowd Bar`
- Tidigare måltext: Sorl från en bar
- Granskad måltext: Sorl från en bar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38785 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_bar_rowdy`

- Källtext: `Crowd Bar Rowdy`
- Tidigare måltext: Stökigt sorl från en bar
- Granskad måltext: Stökigt sorl från en bar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38786 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_boo`

- Källtext: `Crowd Boo`
- Tidigare måltext: Publiken buar
- Granskad måltext: Publiken buar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38787 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_cheer_med`

- Källtext: `Crowd Cheer Med`
- Tidigare måltext: Måttligt jubel från publiken
- Granskad måltext: Måttligt jubel från publiken
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38788 — `component::alexa_devices::selector::sound::options::amzn_sfx_crowd_excited_cheer`

- Källtext: `Crowd Excited Cheer`
- Tidigare måltext: Entusiastiskt publikjubel
- Granskad måltext: Entusiastiskt publikjubel
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38789 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_med_bark_1x`

- Källtext: `Dog Med Bark 1x`
- Tidigare måltext: Hundskall 1x
- Granskad måltext: Hundskall 1x
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-40817-40936.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38790 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_med_bark_2x`

- Källtext: `Dog Med Bark 2x`
- Tidigare måltext: Hundskall 2x
- Granskad måltext: Hundskall 2x
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38791 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_med_bark_growl`

- Källtext: `Dog Med Bark Growl`
- Tidigare måltext: Hund skäller och morrar
- Granskad måltext: Hund skäller och morrar
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38792 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_med_growl_1x`

- Källtext: `Dog Med Growl 1x`
- Tidigare måltext: Hund morrar (1 gång)
- Granskad måltext: Hund morrar (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38793 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_med_woof_1x`

- Källtext: `Dog Med Woof 1x`
- Tidigare måltext: Hund skäller (1 gång)
- Granskad måltext: Hund skäller (1 gång)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38794 — `component::alexa_devices::selector::sound::options::amzn_sfx_dog_small_bark_2x`

- Källtext: `Dog Small Bark 2x`
- Tidigare måltext: Litet hundskall (2 gånger)
- Granskad måltext: Litet hundskall (2 gånger)
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38795 — `component::alexa_devices::selector::sound::options::amzn_sfx_door_open`

- Källtext: `Door Open`
- Tidigare måltext: Dörr öppnas
- Granskad måltext: Dörr öppnas
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38796 — `component::alexa_devices::selector::sound::options::amzn_sfx_door_shut`

- Källtext: `Door Shut`
- Tidigare måltext: Dörr stängs
- Granskad måltext: Dörr stängs
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-38777-38896.md …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.

## 38797 — `component::alexa_devices::selector::sound::options::amzn_sfx_doorbell`

- Källtext: `Doorbell`
- Tidigare måltext: Dörrklocka
- Granskad måltext: Dörrklocka
- Källkontroll: Källan finns inte längre på den gamla sökvägen i aktuell Core. Den engelska källtexten matchar exakt i Core-källhistoriken.
- Historik: tidigare dokumenterad (2026-11-26-reviewed-core-38777-38896.json, 2026-11-25-full-core-missing-audit.json, 2026-11-26-reviewed-core-40817-40936.json …); platshållare stämmer; plural=False; is_unverified=False.
- Kommentar: Historisk Alexa-sound-option; källtexten verifierad i revisionen före upstream-listbytet `aea39133d0e`, som tog bort denna gamla ljudlista. Översättningen behålls som historisk Lokalise-post.
