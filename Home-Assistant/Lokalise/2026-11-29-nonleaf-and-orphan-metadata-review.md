# HA Core: metadata poster utan aktuell källsträng – 2026-11-29

Kontrollerat mot aktuell upstream d196f8e1c81f381e13aff5c16173a065e4d63d8a och Lokalise-indexet från 2026-11-29. Det här är metadata-/livscykelposter, inte översättningsbara strängblad. Ingen svensk måltext har gissats.

- 18 nyckelvägar pekar på containerobjekt i strings.json, inte en textsträng.
- 14 nyckelvägar finns inte i aktuell Core-källa.
- 24 mål är tomma. Åtta har kvar gamla Tom/Tomma-testvärden på en tom eller ej aktuell källväg.
- Åtgärd kräver att Lokalise-administratör kontrollerar historik och arkiverar eller rättar nyckelmetadata.

| Key ID | Fullständig Lokalise-nyckel | Källstatus | Befintligt SV | Granskningsnotering |
|---:|---|---|---|---|
| 47617056 | component::arcam_fmj::config::error | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 51117063 | component::firmata::config::step | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 53172166 | component::rfxtrx | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 53177741 | component::rfxtrx::config::error | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 53177742 | component::rfxtrx::config::step | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 56140725 | component::dsmr::config::error | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 56140726 | component::dsmr::config::step | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 70588913 | component::roku::config::step::discovery_confirm::data | key path absent from current source | {"one":"","other":""} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 90914990 | component::kraken::config::error | key path absent from current source | {"one":"","other":""} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 90914991 | component::kraken::config::step::user::data | key path absent from current source | {"one":"","other":""} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 114851247 | component::switchbot::config::error | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 155095490 | component::onewire::options::step::ack_no_options::data | key path absent from current source | {"one":"Tom","other":"Tomma"} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 167250841 | component::roon::config::step::user | current source path is a container, not a string leaf | {"one":"Tom","other":"Tomma"} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 169802377 | component::slimproto::config::step::user | current source path is a container, not a string leaf | {"one":"Tom","other":"Tomma"} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 243435748 | component::demo::issues::cold_tea::fix_flow::step | key path absent from current source | {"one":"Tom","other":"Tomma"} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 420674188 | component::cloud::config::step | key path absent from current source | {"one":"Tom","other":"Tomma"} | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 448847378 | component::homeassistant::config::step | current source path is a container, not a string leaf | {"one":"Tom","other":"Tomma"} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 497080706 | component::kitchen_sink::options::step::init::data | current source path is a container, not a string leaf | {"one":"Tom","other":"Tomma"} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |
| 538279366 | component::sensor::issues::units_changed::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 538279368 | component::sensor::issues::unsupported_state_class::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 539885575 | component::sensor::issues::state_class_removed::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 583783856 | component::roborock::services::set_vacuum_goto_position::fields::x_coord::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 583783858 | component::roborock::services::set_vacuum_goto_position::fields::y_coord::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 625224017 | component::sensor::issues::mean_type_changed::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 738636767 | component::actron_air::config::step::connection_error::data | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 738636770 | component::actron_air::config::step::timeout::data | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 803789213 | component::vacuum::issues::segments_changed::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 807016177 | component::vacuum::issues::segments_mapping_not_configured::description | key path absent from current source |  | Nyckelvägen finns inte i aktuell Core-källa; kontrollera historiskt ursprung innan eventuell arkivering. |
| 839758710 | component::github::config::step | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 870971048 | component::klik_aan_klik_uit::config::error | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 900413154 | component::monzo::config::step::approval_timeout::data | current source path is a container, not a string leaf | {"one":"","other":""} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. |
| 900413157 | component::monzo::config::step::connection_error::data | current source path is a container, not a string leaf | {"one":"Tom","other":"Tom"} | Källvägen är ett objekt, inte en textbladnyckel; ingen svensk sträng kan mappas direkt. Befintlig måltext är ett testvärde (Tom/Tomma) och ska inte återanvändas utan källtext. |

## Källserialisering som såg ut som källdrift

Tre råa engelska fält skiljde sig endast mellan escaped newline (\\n) och ett faktiskt radbrytningstecken. Alla tre blev identiska efter normalisering; semantisk källdrift: **0**. Nycklarna är listade i 2026-11-29-current-core-source-key-coverage.json.
