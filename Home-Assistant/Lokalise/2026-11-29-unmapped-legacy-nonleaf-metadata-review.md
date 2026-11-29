# Äldre HA-poster utan aktiv strängbladstext

Datum: 2026-11-29

24 tidigare extra nycklar API-kontrollerades. Deras EN-värde är serialiserad pluralbehållare med tomma `one`/`other`-fält; det finns ingen engelsk sträng att översätta i den nyckeln. De är metadata-/nyckelstädning, inte översättningsluckor. Åtta har gamla svenska testord och behöver administrativ städning när Lokalise-behörighet tillåter.

| Fullständig nyckel | API-värde EN | API-värde SV | Bedömning |
|---|---|---|
| `component::actron_air::config::step::connection_error::data` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::actron_air::config::step::timeout::data` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::arcam_fmj::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::cloud::config::step` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::demo::issues::cold_tea::fix_flow::step` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::dsmr::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::dsmr::config::step` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::firmata::config::step` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::github::config::step` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::homeassistant::config::step` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::kitchen_sink::options::step::init::data` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::klik_aan_klik_uit::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::kraken::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::kraken::config::step::user::data` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::monzo::config::step::approval_timeout::data` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::monzo::config::step::connection_error::data` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tom"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::onewire::options::step::ack_no_options::data` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::rfxtrx` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::rfxtrx::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::rfxtrx::config::step` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::roku::config::step::discovery_confirm::data` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |
| `component::roon::config::step::user` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::slimproto::config::step::user` | `{"one": "", "other": ""}` | `{"one": "Tom", "other": "Tomma"}` | Föråldrat testvärde i containerfält; metadata behöver städas, inte språkgranskas som sträng. |
| `component::switchbot::config::error` | `{"one": "", "other": ""}` | `{"one": "", "other": ""}` | Tom pluralbehållare; ingen strängbladstext. |

## Övriga historiska strängar som ännu kräver kontext

- `component::powersensor_au::entity::sensor::device_role::state::unknown`: äldre källvärde `Unknown`/`Okänd`. Aktuell kod skickar `None` för saknad roll och kommentaren anger att Home Assistant visar det som unknown; integrationens nuvarande strings.json-option är “Not yet assigned” men används inte som samma enumvärde. Kontrollera UI-rendering/front-end innan man hävdar full svensk motsvarighet.
- PrusaLink `printer_state::cancelling` och `printer_state::pausing`: äldre `Cancelling`/`Pausing` → `Avbryter`/`Pausar`. Aktuell PrusaLink `PrinterState`-enum-/strings.json-källa saknar dessa värden; de kan därför inte återanvändas som aktiva Core-översättningar. Dokumentera som borttagna/historiska statusar, inte som saknade aktuella svenska texter.
- `rfxtrx`, `config::error`, `config::step` samt resterande `config/options::step/...::data` är parent-/dataobjekt och inte terminala engelsk-svenska strängar. Ingen text ska uppfinnas i dessa nycklar.
