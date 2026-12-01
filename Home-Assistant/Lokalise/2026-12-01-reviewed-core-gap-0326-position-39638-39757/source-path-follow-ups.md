# Källvägar och uppföljningar – batch 0326

Aktuell Core-revision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 17 legacyvägar mappades mot aktuell Core-källa med exakt engelskt källvärde; källägarnas svenska lästes tillbaka via Lokalise. De omfattar Template `availability`, Home Assistant-sensorernas device-class-värden och EZVIZ-kamerans batteriarbetsläge, som nu finns som en select.
- 39 referenser förekommer i batchen; 43 unika referens-/aliasägare gav 56 jämförelser. Alla 56 ägarmål matchar efter EZVIZ-rättelsen.
- Följande sex nycklar saknar aktuell källa eller runtime-referens i den fastlåsta Core-revisionen. De sparade historiska värdena har inte gjorts om till påstådda aktuella källträffar:
  - `component::ezviz::entity::sensor::online_status::name`
  - `component::ezviz::entity::sensor::power_status::name`
  - `component::ezviz::entity::sensor::record_mode::name`
  - `component::template::issues::deprecated_battery_level::description`
  - `component::template::issues::deprecated_battery_level::title`
  - `component::mqtt::triggers::_::description_configured`
- De sex posterna är aktiva i Lokalise, men inte i den aktuella källan. De behålls i minnet med `historical-source-unresolved` och behöver följas upp mot nyckel-/arkivhistoriken innan de kan räknas som aktuellt Core-innehåll.
