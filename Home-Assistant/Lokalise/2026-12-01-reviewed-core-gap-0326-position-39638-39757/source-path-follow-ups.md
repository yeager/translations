# Historisk källvägsavstämning – batch 0326

Kontrollerad på nytt 2026-12-02 mot Home Assistant Core `868dc22499588e431ccde2abd2a56cd4ae1086f8` och Lokalise API.

- `component::ezviz::entity::sensor::online_status::name` — Lokalise aktiv (`is_archived=False`), svensk text `Onlinestatus`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.
- `component::ezviz::entity::sensor::power_status::name` — Lokalise aktiv (`is_archived=False`), svensk text `Strömstatus`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.
- `component::ezviz::entity::sensor::record_mode::name` — Lokalise aktiv (`is_archived=False`), svensk text `Inspelningsläge`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.
- `component::template::issues::deprecated_battery_level::description` — Lokalise aktiv (`is_archived=False`), svensk text `Mallalternativen för dammsugare `battery_level` och `battery_level_template` tas bort i version 2026.8.

Ta bort alternativet `battery_level` eller `battery_level_template` från YAML-konfigurationen för {entity_id} ({entity_name}).`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.
- `component::template::issues::deprecated_battery_level::title` — Lokalise aktiv (`is_archived=False`), svensk text `Föråldrad inställning för batterinivå i {entity_name}`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.
- `component::mqtt::triggers::_::description_configured` — Lokalise aktiv (`is_archived=False`), svensk text `När ett MQTT-meddelande har mottagits`, `is_unverified=False`; ingen motsvarande aktuell Core-källrad eller runtime-referens. Behålls historiskt; ej en aktuell Core-lucka.

Samtliga sex rader är dokumenterade med fullständig live-readback i `source-path-follow-ups-readback.json`. Ingen text ändrades.
