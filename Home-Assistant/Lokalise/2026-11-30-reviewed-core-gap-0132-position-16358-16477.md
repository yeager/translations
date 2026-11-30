# Home Assistant Core, batch 132: position 16358–16477

## Omfattning och kontroll

120 Lokalise-poster granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 106 källmatchningar, 6 aliasreferenser och 8 tidigare rapporterade poster utan aktiv källväg. Alla alias matchar sina ägare. 42 översättningar ändrades och lästes tillbaka via API. Tomma 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` utan fynd; Hunspell 20/20 tester.

## Ändringar sparade i Lokalise

### `component::tuya::entity::switch::time_watermark::name`
- Engelska: Time watermark
- Före: Tid vattenstämpel
- Efter: Tidsstämpel
- Kommentar: Time watermark i Tuya-kamerans OSD är en tidsstämpel, inte en vattenstämpel.

### `component::tuya::entity::switch::water_pump_reset::name`
- Engelska: Water pump reset
- Före: Återställning av vattenpump
- Efter: Återställ vattenpumpen
- Kommentar: Gör switchåtgärden tydlig och naturlig.

### `component::shelly::issues::push_update_failure::description`
- Engelska: Home Assistant is not receiving push updates from the Shelly device {device_name} with IP address {ip_address}. Check the CoIoT configuration in the web panel of the device and your network configuration.
- Före: Home Assistant tar inte emot push-uppdateringar från Shelly-enheten {device_name} med IP-adressen {ip_address}. Kontrollera CoIoT-konfigurationen i enhetens webbpanel och din nätverkskonfiguration.
- Efter: Home Assistant tar inte emot push-uppdateringar från Shelly-enheten {device_name} med IP-adressen {ip_address}. Kontrollera CoIoT-inställningarna i enhetens webbpanel och nätverkskonfigurationen.
- Kommentar: Rättar direkt tilltal som felaktigt antyder användarens privata nätverk och jämnar ut sammansättningen.

### `component::shelly::issues::push_update_failure::title`
- Engelska: Shelly device {device_name} push update failure
- Före: Shelly-enhet {device_name} push-uppdatering misslyckades
- Efter: Push-uppdateringar från Shelly-enheten {device_name} misslyckas
- Kommentar: Rättar ordföljden i felrubriken.

### `component::daikin::entity::sensor::compressor_estimated_power_consumption::name`
- Engelska: Compressor estimated power consumption
- Före: Kompressorns estimerade strömförbrukning
- Efter: Kompressorns uppskattade effektförbrukning
- Kommentar: Power consumption är effektförbrukning, inte strömförbrukning; ersätter det oidiomatiska låneordet estimerad.

### `component::daikin::entity::sensor::target_humidity::name`
- Engelska: Target humidity
- Före: Mål för luftfuktighet
- Efter: Målfuktighet
- Kommentar: Kort och idiomatisk sensoretikett för Daikins mål för luftfuktighet.

### `component::shelly::issues::device_not_calibrated::description`
- Engelska: Shelly device {device_name} with IP address {ip_address} requires calibration. To calibrate the device, it must be rebooted after proper installation on the valve. You can reboot the device in its web panel, go to 'Settings' > 'Device Reboot'.
- Före: Shelly-enheten {device_name} med IP-adress {ip_address} kräver kalibrering. För att kalibrera enheten måste den startas om efter korrekt installation på ventilen. Du kan starta om enheten i dess webbpanel, gå till "Inställningar" > "Starta om enheten".
- Efter: Shelly-enheten {device_name} med IP-adressen {ip_address} behöver kalibreras. Enheten måste startas om efter att den har monterats korrekt på ventilen. Starta om enheten från webbpanelen under Inställningar > Starta om enheten.
- Kommentar: Rättar svårbegriplig satsfogning och gör omstartssteget till en tydlig instruktion.

### `component::youtube::entity::sensor::latest_upload::state_attributes::published_at::name`
- Engelska: Published at
- Före: Publicerad på
- Efter: Publiceringstid
- Kommentar: Published at anger tidpunkten då videon publicerades, inte platsen.

### `component::modern_forms::entity::binary_sensor::fan_sleep_timer_active::name`
- Engelska: Fan sleep timer active
- Före: Fläktens sovtimer aktiv
- Efter: Fläktens insomningstimer är aktiv
- Kommentar: Gör den binära statusen till en fullständig och naturlig svensk fras.

### `component::modern_forms::entity::binary_sensor::light_sleep_timer_active::name`
- Engelska: Light sleep timer active
- Före: Lampans sovtimer aktiv
- Efter: Lampans insomningstimer är aktiv
- Kommentar: Gör den binära statusen till en fullständig och naturlig svensk fras.

### `component::modern_forms::entity::sensor::fan_timer_remaining_time::name`
- Engelska: Fan sleep time
- Före: Fläktens insomningstid
- Efter: Fläktens insomningstid
- Kommentar: Rättar tvetydiga sammansättningen sovtid.

### `component::modern_forms::entity::sensor::light_timer_remaining_time::name`
- Engelska: Light sleep time
- Före: Lampans insomningstid
- Efter: Lampans insomningstid
- Kommentar: Rättar tvetydiga sammansättningen sovtid.

### `component::ondilo_ico::entity::sensor::oxydo_reduction_potential::name`
- Engelska: Oxydo reduction potential
- Före: Oxydo-reduktionspotential
- Efter: Redoxpotential
- Kommentar: Korrekt svensk fackterm för oxidation-reduction potential; rättar felstavningen oxydo.

### `component::wiz::entity::number::dual_head_ratio::name`
- Engelska: Dual head ratio
- Före: Dual head-förhållande
- Efter: Förhållande mellan ljuskällorna
- Kommentar: WiZ `dual_head_ratio` är en procentinställning som anger förhållandet mellan en dubbelarmad lampas ljuskällor.

### `component::wiz::entity::number::effect_speed::name`
- Engelska: Effect speed
- Före: Effekthastighet
- Efter: Ljuseffektens hastighet
- Kommentar: Gör tydligt att inställningen avser hastigheten på ljuseffekten, inte effekthastighet.

### `component::intellifire::entity::binary_sensor::accessory_error::name`
- Engelska: Accessory error
- Före: Fel på tillbehör
- Efter: Tillbehörsfel
- Kommentar: Kort och naturlig svensk felstatus.

### `component::intellifire::entity::binary_sensor::disabled_error::name`
- Engelska: Disabled error
- Före: Fel inaktiverad
- Efter: Inaktiveringsfel
- Kommentar: Rättar den felaktiga konstruktionen fel inaktiverad.

### `component::intellifire::entity::binary_sensor::ecm_offline_error::name`
- Engelska: ECM offline error
- Före: Fel ECM offline
- Efter: ECM är frånkopplad
- Kommentar: Gör statusen begriplig och grammatisk.

### `component::intellifire::entity::binary_sensor::fan_delay_error::name`
- Engelska: Fan delay error
- Före: Fel vid fläktfördröjning
- Efter: Fläktfördröjningsfel
- Kommentar: Rättar ordställningen och bildar en naturlig teknisk sammansättning.

### `component::intellifire::entity::binary_sensor::fan_error::name`
- Engelska: Fan error
- Före: Fel på fläkt
- Efter: Fläktfel
- Kommentar: Kort och etablerad svensk felstatus.

### `component::intellifire::entity::binary_sensor::flame_error::name`
- Engelska: Flame error
- Före: Fel på låga
- Efter: Flamlarm
- Kommentar: Rättar den oidiomatiska frasen fel på låga.

### `component::intellifire::entity::binary_sensor::lights_error::name`
- Engelska: Lights error
- Före: Fel på lampor
- Efter: Lampfel
- Kommentar: Rättar den oidiomatiska konstruktionen fel på lampor.

### `component::intellifire::entity::binary_sensor::maintenance_error::name`
- Engelska: Maintenance error
- Före: Fel vid underhåll
- Efter: Underhållsfel
- Kommentar: Gör felstatusen kort och idiomatisk.

### `component::intellifire::entity::binary_sensor::offline_error::name`
- Engelska: Offline error
- Före: Fel offline
- Efter: Enheten är frånkopplad
- Kommentar: Rättar ordagranna fel offline till begriplig svensk status.

### `component::intellifire::entity::binary_sensor::pilot_flame_error::name`
- Engelska: Pilot flame error
- Före: Fel på pilotlågan
- Efter: Pilotlågfel
- Kommentar: Rättar den oidiomatiska frasen fel på pilotlågan.

### `component::intellifire::entity::binary_sensor::pilot_light_on::name`
- Engelska: Pilot light on
- Före: Pilotljus på
- Efter: Pilotlåga tänd
- Kommentar: Pilot light avser här gasapparatens pilotlåga, inte ett elektriskt pilotljus.

### `component::intellifire::entity::binary_sensor::soft_lock_out_error::name`
- Engelska: Soft lock out error
- Före: Fel vid mjuk låsning
- Efter: Fel: säkerhetsavstängning
- Kommentar: Soft lockout är en säkerhetsavstängning av eldstaden; nuvarande mjuk låsning är obegripligt.

### `component::intellifire::entity::binary_sensor::thermostat_on::name`
- Engelska: Thermostat on
- Före: Termostat på
- Efter: Termostaten är på
- Kommentar: Gör statusen till en fullständig svensk fras.

### `component::intellifire::entity::binary_sensor::timer_on::name`
- Engelska: Timer on
- Före: Timer på
- Efter: Timern är aktiv
- Kommentar: Gör statusen naturlig och tydlig.

### `component::intellifire::entity::number::flame_control::name`
- Engelska: Flame control
- Före: Kontroll av lågan
- Efter: Flamstyrning
- Kommentar: Rättar den oidiomatiska ordgruppen kontroll av lågan.

### `component::intellifire::entity::sensor::connection_quality::name`
- Engelska: Connection quality
- Före: Kvalitet på anslutningen
- Efter: Anslutningskvalitet
- Kommentar: Använder naturlig svensk sammansättning.

### `component::intellifire::entity::sensor::ecm_latency::name`
- Engelska: ECM latency
- Före: ECM-fördröjning
- Efter: ECM-latens
- Kommentar: Behåller etablerad teknisk term latency som latens.

### `component::intellifire::entity::sensor::timer_end_timestamp::name`
- Engelska: Timer end
- Före: Timer slut
- Efter: Timerns sluttid
- Kommentar: Rättar den oidiomatiska ordgruppen timer slut.

### `component::intellifire::entity::switch::pilot_light::name`
- Engelska: Pilot light
- Före: Pilotljus
- Efter: Pilotlåga
- Kommentar: Rättar pilotljus; komponenten avser brännarens pilotlåga.

### `component::subaru::entity::sensor::ev_time_to_full_charge::name`
- Engelska: EV time to full charge
- Före: EV-tid till full laddning
- Efter: Tid tills EV-batteriet är fulladdat
- Kommentar: Rättar ordagranna EV-tid och gör målet tydligt.

### `component::subaru::entity::sensor::tire_pressure_front_left::name`
- Engelska: Tire pressure front left
- Före: Luftryck vänster fram
- Efter: Däcktryck vänster fram
- Kommentar: Tire pressure är däcktryck; luftryck är bredare och missar sammanhanget.

### `component::subaru::entity::sensor::tire_pressure_front_right::name`
- Engelska: Tire pressure front right
- Före: Lufttryck höger fram
- Efter: Däcktryck höger fram
- Kommentar: Tire pressure är däcktryck; rättar dessutom inkonsekvent stavning.

### `component::subaru::entity::sensor::tire_pressure_rear_left::name`
- Engelska: Tire pressure rear left
- Före: Lufttryck vänster bak
- Efter: Däcktryck vänster bak
- Kommentar: Tire pressure är däcktryck; luftryck är bredare och missar sammanhanget.

### `component::subaru::entity::sensor::tire_pressure_rear_right::name`
- Engelska: Tire pressure rear right
- Före: Lufttryck höger bak
- Efter: Däcktryck höger bak
- Kommentar: Tire pressure är däcktryck; rättar dessutom inkonsekvent stavning.

### `component::tolo::entity::binary_sensor::water_in_valve::name`
- Engelska: Water in valve
- Före: Ventil vatten in
- Efter: Vatteninloppsventil
- Kommentar: Källkodens `flow_in` och docstring anger ventil för inkommande vatten.

### `component::tolo::entity::binary_sensor::water_out_valve::name`
- Engelska: Water out valve
- Före: Ventil vatten ut
- Efter: Vattenutloppsventil
- Kommentar: Källkodens `flow_out` anger ventil för utgående vatten.

### `component::tolo::entity::number::fan_timer::name`
- Engelska: Fan timer
- Före: Fläkttimer
- Efter: Fläkttimer
- Kommentar: Kort och korrekt sammansatt svenskt namn.

## Oförändrat och uppföljning

Övriga källmatchande strängar kontrollerades och behölls; sex alias har jämförts med sina ägare. De åtta poster som saknar källväg har redan rapporterats och finns i `*-source-absent.json`. Ingen ny release av Hunspell-paketet skapades.
