# Active HA/MA Lokalise lint triage

Live inventory snapshot: 2026-12-23 02:15 UTC. The attached JSON is the API status inventory for HA Core, MA frontend, mobile, server, and desktop.

## Active project status

- HA Core: 81,178 keys, 5 fuzzy/unverified targets, 25 empty Swedish targets.
- MA frontend: 3,436 active keys; 0 fuzzy/unverified and 0 empty.
- MA mobile: 774 active keys; 0 fuzzy/unverified and 0 empty.
- MA server: 3,438 active keys; 0 fuzzy/unverified and 0 empty.
- MA desktop: 182 total, 180 active; 0 fuzzy/unverified and 0 empty.

The five HA fuzzy/unverified targets remain the four legacy System Monitor paths absent from current source and the empty `component::homeassistant::options::step` plural object. The 25 empty entries were previously checked individually; none has a nonempty direct source-text leaf.

## Lint candidates checked against source or domain meaning

- ZHA `stall_time`: retained `Tidsgräns för tillståndsändring`. The generated HA string gives no attribute-specific description; the same Zigbee attribute is documented as “Timeout for state transition” for PushOk valve devices in [Zigbee2MQTT POK001 documentation](https://www.zigbee2mqtt.io/devices/POK001.html). This supports the Swedish wording but is not evidence that every ZHA device uses the attribute identically. Live API readback is verified.
- IAMMETER `ExportGrid A`: retained `Exporterad energi till elnätet, fas A`. Current `sensor.py` defines this as an energy sensor in kWh (`UnitOfEnergy.KILO_WATT_HOUR`), so “energi” is correct. Live API readback is verified.
- Reolink `Play chime`: retained `Spela upp ringsignal på Reolink Chime`. The source description says the ringtone is played on a Reolink Chime; the extra device context is accurate. Live API readback is verified.
- UniFi Protect `API key only`: retained `Endast API-nyckel (begränsad funktionsuppsättning)`. The current source explains that the public API lacks features available with a local user. Live API readback is verified.
- Fressnapf GPS tracker wording: `spårare` refers to the physical GPS tracker, not an issue tracker; the lint terminology suggestion is a false positive in this context.
- Home Connect `i-Dos`: the repeated “i” warning is the Swedish preposition followed by the branded name `i-Dos`; retain it.
- Currency warnings: `USD` and `EUR` are currency codes in labels/instructions, not monetary values to reformat.
- URL warnings on translated examples and theben gateway placeholder were checked as translated technical examples. Ecovacs code markup was fixed and read back separately; do not rely on the older lint snapshot, which predates that update.

No new source-backed translation defect was confirmed in this triage. The active PO lint artifact is older than the latest camera and Ecovacs updates; those changes have their own targeted clean lint results and Lokalise readbacks.
