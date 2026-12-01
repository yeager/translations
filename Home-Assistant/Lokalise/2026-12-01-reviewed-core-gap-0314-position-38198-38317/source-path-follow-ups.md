# Källsökvägar att följa upp – batch 0314

Källrevision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

## Position 38 198 — `component::amberelectric::exceptions::not_loaded::message`

Ingen `not_loaded`-sträng med denna nyckel finns i aktuell Amber Electric-källkod. Behåll som historisk Lokalise-post tills runtime-användning verifierats.

## Position 38 301 — `component::zwave_js::entity::sensor::signal_strength::name`

Uppföljningen gäller en källkodslucka: [sensor.py](../../../../sources/home-assistant-core-upstream-current/homeassistant/components/zwave_js/sensor.py) och `const.py` använder nyckeln `signal_strength`, men aktuell `zwave_js/strings.json` saknar `entity.sensor.signal_strength.name`. Se [källkodsuppföljning](source-code-followups.md).
