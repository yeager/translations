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

- `component::powersensor_au::entity::sensor::device_role::state::unknown`: äldre källvärde `Unknown`/`Okänd`. Aktuell integration skickar `None` för saknad roll; Home Assistant Frontend visar den via `localize("state.default.unknown")`. Detta är en frontendägd runtime-sträng, inte en aktuell Core-stränglucka. Svensk frontend-resource kunde inte återläsas här, så lokaliserad UI-visning kvarstår som ett frontend-locale-uppföljningsärende. Källrevisioner: Core `d196f8e1c81f381e13aff5c16173a065e4d63d8a`, Frontend `12008d3a06e4197a6b5059ab11a451a035c34dfc` ([state display source](https://github.com/home-assistant/frontend/blob/12008d3a06e4197a6b5059ab11a451a035c34dfc/src/common/entity/compute_state_display.ts), [English key](https://github.com/home-assistant/frontend/blob/12008d3a06e4197a6b5059ab11a451a035c34dfc/src/translations/en.json)).
- PrusaLink `printer_state::cancelling` och `printer_state::pausing`: äldre `Cancelling`/`Pausing` → `Avbryter`/`Pausar`. Aktuell HA Core är låst till `pyprusalink==3.0.0`, vars `PrinterState`-enum saknar båda värdena. De är historiska arkivkandidater, inte aktuella Core-översättningsluckor ([enum source](https://github.com/home-assistant-libs/pyprusalink/blob/3.0.0/pyprusalink/types.py#L99-L110)).
- `rfxtrx`, `config::error`, `config::step` samt resterande `config/options::step/...::data` är parent-/dataobjekt och inte terminala engelsk-svenska strängar. Ingen text ska uppfinnas i dessa nycklar.
