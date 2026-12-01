# HA Core – 88 nya radgranskningar och fyra rättelser

Datum: 2026-12-01. Källrevision: `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`. Av de 120 kandidater som först hämtades live hade 32 redan dokumenterade radgranskningar; de har exkluderats och listas i `previously-reviewed-excluded.json`. Den här rapporten omfattar de återstående **88 tidigare ogranskade nycklarna**.

Alla 88 hämtades från Lokalise live. **4 texter ändrades och återlästes**, 84 befintliga texter behölls. Inga tomma mål, pluralnycklar, platshållarmismatchar eller `is_unverified=true`-mål. Inga osparade förslag skapades. Lokalise `is_reviewed` kunde inte ändras på grund av tidigare 403-behörighetsfel.

Ändringarna rättar utility meter-intervallet och Marketplace-termen för pre-release-programversioner.

## Per fullständig nyckel

| Fullständig nyckel | Befintlig text | Granskat resultat | Förslag | Motivering |
|---|---|---|---|---|
| component::utility_meter::selector::cycle::options::quarter-hourly | Kvartsvis | Var 15:e minut | Var 15:e minut | "Kvartsvis" kan uppfattas som en frekvens en gång per kvartal; källan anger uttryckligen var 15:e minut. |
| component::knx::config_panel::selectors::knx-payload-selector::raw_payload_base_label | Talbas | Talbas | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::marketplace::entity::switch::pre-release::name | Förhandsutgåva | Förhandsversion | Förhandsversion | I Home Assistant Marketplace avser detta en ännu inte slutlig programversion. |
| component::marketplace::entity::switch::pre-release::state::off | Inga förhandsutgåvor | Inga förhandsversioner | Inga förhandsversioner | Använder samma konsekventa programvaruterm som växlingsetiketten. |
| component::marketplace::entity::switch::pre-release::state::on | Föredra förhandsutgåvor | Förhandsversioner föredras | Förhandsversioner föredras | Återger att Marketplace prioriterar pre-release-programversioner. |
| component::overkiz::entity::climate::overkiz::state_attributes::preset_mode::state::comfort-1 | Komfort -1 °C | Komfort -1 °C | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::overkiz::entity::climate::overkiz::state_attributes::preset_mode::state::comfort-2 | Komfort -2 °C | Komfort -2 °C | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::adobe-rgb | Adobe RGB | Adobe RGB | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::adobe-ycc-601 | Adobe YCC 601 | Adobe YCC 601 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::bt-2020-constant-luminance | BT.2020 med konstant luminans | BT.2020 med konstant luminans | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::bt-2020-non-constant-luminance | BT.2020 utan konstant luminans | BT.2020 utan konstant luminans | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::bt-601 | BT.601 | BT.601 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::bt-709 | BT.709 | BT.709 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::dci-p3-d65 | DCI-P3 D65 | DCI-P3 D65 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::dci-p3-theater | DCI-P3 Theater | DCI-P3 Theater | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::no-data | Inga data | Inga data | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::sycc-601 | sYCC 601 | sYCC 601 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::xvycc-601 | xvYCC 601 | xvYCC 601 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::colorimetry::state::xvycc-709 | xvYCC 709 | xvYCC 709 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::link_rate::state::3-gbps-3-lanes | 3 Gbit/s, 3 banor | 3 Gbit/s, 3 banor | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::link_rate::state::6-gbps-3-lanes | 6 Gbit/s, 3 banor | 6 Gbit/s, 3 banor | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::link_rate::state::6-gbps-4-lanes | 6 Gbit/s, 4 banor | 6 Gbit/s, 4 banor | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::link_rate::state::8-gbps-4-lanes | 8 Gbit/s, 4 banor | 8 Gbit/s, 4 banor | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::link_rate::state::10-gbps-4-lanes | 10 Gbit/s, 4 banor | 10 Gbit/s, 4 banor | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-3840-24 | 4K 3840 24 Hz | 4K 3840 24 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-3840-25 | 4K 3840 25 Hz | 4K 3840 25 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-3840-30 | 4K 3840 30 Hz | 4K 3840 30 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-3840-50 | 4K 3840 50 Hz | 4K 3840 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-3840-60 | 4K 3840 60 Hz | 4K 3840 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-4096-24 | 4K 4096 24 Hz | 4K 4096 24 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-4096-25 | 4K 4096 25 Hz | 4K 4096 25 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-4096-30 | 4K 4096 30 Hz | 4K 4096 30 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-4096-50 | 4K 4096 50 Hz | 4K 4096 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4k-4096-60 | 4K 4096 60 Hz | 4K 4096 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-24 | 8K 7680x4320 24 Hz | 8K 7680x4320 24 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-25 | 8K 7680x4320 25 Hz | 8K 7680x4320 25 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-30 | 8K 7680x4320 30 Hz | 8K 7680x4320 30 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-48 | 8K 7680x4320 48 Hz | 8K 7680x4320 48 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-50 | 8K 7680x4320 50 Hz | 8K 7680x4320 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::8k-7680x4320-60 | 8K 7680x4320 60 Hz | 8K 7680x4320 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::720p-3d | 720p 3D | 720p 3D | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::720p-50 | 720p 50 Hz | 720p 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::720p-60 | 720p 60 Hz | 720p 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080i-3d | 1080i 3D | 1080i 3D | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080i-50 | 1080i 50 Hz | 1080i 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080i-60 | 1080i 60 Hz | 1080i 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-100 | 1080p 100 Hz | 1080p 100 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-120 | 1080p 120 Hz | 1080p 120 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-24 | 1080p 24 Hz | 1080p 24 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-25 | 1080p 25 Hz | 1080p 25 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-30 | 1080p 30 Hz | 1080p 30 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-3d | 1080p 3D | 1080p 3D | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-50 | 1080p 50 Hz | 1080p 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::1080p-60 | 1080p 60 Hz | 1080p 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::2048x1080-p24 | 2048x1080 24 Hz | 2048x1080 24 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::2048x1080-p25 | 2048x1080 25 Hz | 2048x1080 25 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::2048x1080-p30 | 2048x1080 30 Hz | 2048x1080 30 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::2048x1080-p50 | 2048x1080 50 Hz | 2048x1080 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::2048x1080-p60 | 2048x1080 60 Hz | 2048x1080 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::3840x1080-p50 | 3840x1080 50 Hz | 3840x1080 50 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::3840x1080-p60 | 3840x1080 60 Hz | 3840x1080 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::3840x2160-100hz | 3840x2160 100 Hz | 3840x2160 100 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::3840x2160-p120 | 3840x2160 120 Hz | 3840x2160 120 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4096x2160-100hz | 4096x2160 100 Hz | 4096x2160 100 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::4096x2160-p120 | 4096x2160 120 Hz | 4096x2160 120 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::fwxga-1366x768 | FWXGA 1366x768 | FWXGA 1366x768 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::no-signal | Ingen signal | Ingen signal | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::out-of-range | Utanför intervallet | Utanför intervallet | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::svga-800x600 | SVGA 800x600 | SVGA 800x600 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::sxga-1280x1024 | SXGA 1280x1024 | SXGA 1280x1024 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::uxga-1600x1200 | UXGA 1600x1200 | UXGA 1600x1200 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::vga-640x480 | VGA 640x480 | VGA 640x480 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::wqhd-120 | WQHD 120 Hz | WQHD 120 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::wqhd-60 | WQHD 60 Hz | WQHD 60 Hz | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::wuxga-1920x1200 | WUXGA 1920x1200 | WUXGA 1920x1200 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::wxga-1280x768 | WXGA 1280x768 | WXGA 1280x768 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::wxga-1280x800 | WXGA 1280x800 | WXGA 1280x800 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::jvc_projector::entity::sensor::resolution::state::xga-1024x768 | XGA 1024x768 | XGA 1024x768 | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::weather::entity_component::_::state::lightning-rainy | Åska och regn | Åska och regn | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::weather::entity_component::_::state::windy-variant | Blåsigt, molnigt | Blåsigt, molnigt | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::reolink::entity::binary_sensor::non-motor_vehicle::name | Cykel | Cykel | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::nfandroidtv::selector::position::options::bottom-left | Nere till vänster | Nere till vänster | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::nfandroidtv::selector::position::options::bottom-right | Nere till höger | Nere till höger | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::nfandroidtv::selector::position::options::top-left | Uppe till vänster | Uppe till vänster | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::nfandroidtv::selector::position::options::top-right | Uppe till höger | Uppe till höger | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::bring::entity::sensor::list_language::state::de-at | Österrike | Österrike | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::bring::entity::sensor::list_language::state::de-ch | Schweiz (tyska) | Schweiz (tyska) | — | Befintlig svenska bedömdes korrekt i sammanhanget. |
| component::bring::entity::sensor::list_language::state::de-de | Tyskland | Tyskland | — | Befintlig svenska bedömdes korrekt i sammanhanget. |

## QA och fortsättning

Källtexterna matchade Core `f640abd4fedef6e75a0e3f86777f3cbaa909cc65`; 0 tomma mål, 0 ogranskade målflaggor, 0 pluralnycklar, 0 platshållarfel. Före batchen saknade dessa 88 ett matchande granskningsspår. Granskningsräkningen fortsätter med en käll-/rapportmatchning som tar hänsyn till hyphen- och punkttecken i Lokalise-nycklar.

Fullständig live-readback för de 88 nycklarna finns i `live-readback.json`; de fyra API-sparningarna och återläsningarna finns i `changes-readback.json`.
