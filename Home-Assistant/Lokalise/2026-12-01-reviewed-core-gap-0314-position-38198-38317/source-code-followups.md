# Källkodsuppföljning – Z-Wave JS

Källrevision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

## Saknad översättningssträng: `component::zwave_js::entity::sensor::signal_strength::name`

[`homeassistant/components/zwave_js/const.py`](https://github.com/home-assistant/core/blob/caed1d35c8939e89e5a4431cb4e0efb5429eefca/homeassistant/components/zwave_js/const.py) definierar `ENTITY_DESC_KEY_SIGNAL_STRENGTH = "signal_strength"`. [`sensor.py`](https://github.com/home-assistant/core/blob/caed1d35c8939e89e5a4431cb4e0efb5429eefca/homeassistant/components/zwave_js/sensor.py) använder denna nyckel i `SensorEntityDescription` och i beskrivningsregistret. [`strings.json`](https://github.com/home-assistant/core/blob/caed1d35c8939e89e5a4431cb4e0efb5429eefca/homeassistant/components/zwave_js/strings.json) har `entity.sensor.avg_signal_noise` och `entity.sensor.signal_noise`, men saknar `entity.sensor.signal_strength`. Därför saknas engelsk källtext och svensk sträng för den exponerade sensorn.

Föreslagen källkodsåtgärd: lägg till `"signal_strength": {"name": "Signal strength"}` under `entity.sensor` i [`strings.json`](https://github.com/home-assistant/core/blob/caed1d35c8939e89e5a4431cb4e0efb5429eefca/homeassistant/components/zwave_js/strings.json), generera/följ upp Lokalise-nyckeln och därefter granska dess svenska översättning.
