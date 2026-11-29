# Home Assistant Core, batch 101: position 12758–12877

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 94 direkta källmatchningar, 24 referenser och två äldre Plex-nycklar utan aktiv källväg. De två Plex-nycklarna och 34 aktiva Profiler-rader var tidigare fullnyckelrapporterade. Inga tidigare granskningar upprepades utan kontroll; samtliga rapportreferenser kontrollerades.

22 översättningar ändrades i Lokalise och API-lästes tillbaka. 96 aktiva värden behölls. Alla 24 aliasreferenser matchar efter livekontroll sina sju ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-sv kompletterades med tappvarmvatten-, GPIO-, rumsenhets-, LRU-, Pi-hole-, Pilight- och Prosegur-termer samt giltiga sammansättningar. Hunspell-sv-testsviten passerade 20/20 och ordlisteändringarna pushades i commit `58c4c0f`. En konflikt mellan äldre Lokalise-nyckel-ID och flyttat översättnings-ID gav dubbla TMX-poster; TMX-appendverktyget rättades och regressionstesterna passerade 27/27 i commit `eb24e7ba`. Ingen paketrelease gjordes.

## Aktiva källnycklar

### 12758. `component::opentherm_gw::services::set_clock::fields::date::description`
- Engelska: Optional date from which the day of the week will be extracted. Defaults to today.
- Befintlig svenska: Valfritt datum som veckodagen hämtas från. Standardvärdet är i dag.
- Granskad svenska: Valfritt datum som veckodagen hämtas från. Om inget anges används dagens datum.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör reservvärdet idiomatiskt och tydligt.

### 12759. `component::opentherm_gw::services::set_clock::fields::date::name`
- Engelska: Date
- Befintlig svenska: Datum
- Granskad svenska: Datum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12760. `component::opentherm_gw::services::set_clock::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12761. `component::opentherm_gw::services::set_clock::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12762. `component::opentherm_gw::services::set_clock::fields::time::description`
- Engelska: Optional time in 24h format which will be provided to the thermostat. Defaults to the current time.
- Befintlig svenska: Valfri tid i 24-timmarsformat som skickas till termostaten. Standardvärdet är den aktuella tiden.
- Granskad svenska: Valfri tid i 24-timmarsformat som skickas till termostaten. Om inget anges används den aktuella tiden.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att tiden skickas till termostaten och uttrycker standardbeteendet idiomatiskt.

### 12763. `component::opentherm_gw::services::set_clock::fields::time::name`
- Engelska: Time
- Befintlig svenska: Tid
- Granskad svenska: Tid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12764. `component::opentherm_gw::services::set_clock::name`
- Engelska: Set clock
- Befintlig svenska: Ställ in klockan
- Granskad svenska: Ställ in klockan
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12765. `component::opentherm_gw::services::set_control_setpoint::description`
- Engelska: Sets the central heating control setpoint override on the gateway. You will only need this if you are writing your own software thermostat.
- Befintlig svenska: Ställer in åsidosättning av centralvärmens styrbörvärde på gatewayen. Du behöver bara använda detta om du skriver din egen mjukvarutermostat.
- Granskad svenska: Ställer in åsidosättningen av centralvärmens styrbörvärde på gatewayen. Detta behövs bara om du skriver en egen programvarutermostat.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör sammansättningen kring centralvärmens styrbörvärde tydlig.

### 12766. `component::opentherm_gw::services::set_control_setpoint::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12767. `component::opentherm_gw::services::set_control_setpoint::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12768. `component::opentherm_gw::services::set_control_setpoint::fields::temperature::description`
- Engelska: The central heating setpoint to set on the gateway. Values between 0 and 90 are accepted, but not all boilers support this range. A value of 0 disables the central heating setpoint override.
- Befintlig svenska: Styrbörvärdet för centralvärmen som ska ställas in på gatewayen. Värden mellan 0 och 90 accepteras, men inte alla värmepannor stöder detta intervall. Värdet 0 inaktiverar åsidosättningen av centralvärmens styrbörvärde.
- Granskad svenska: Centralvärmens styrbörvärde som ska ställas in på gatewayen. Värden från 0 till 90 godtas, men alla värmepannor stöder inte hela intervallet. Värdet 0 inaktiverar åsidosättningen av styrbörvärdet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att värdet 0 inaktiverar styrbörvärdets åsidosättning och förenklar intervallbeskrivningen.

### 12769. `component::opentherm_gw::services::set_control_setpoint::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12770. `component::opentherm_gw::services::set_control_setpoint::name`
- Engelska: Set control setpoint
- Befintlig svenska: Ställ in styrbörvärde
- Granskad svenska: Ställ in styrbörvärde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12771. `component::opentherm_gw::services::set_gpio_mode::description`
- Engelska: Changes the function of the GPIO pins of the gateway.
- Befintlig svenska: Ändrar funktionen för gatewayens GPIO-stift.
- Granskad svenska: Ändrar funktionen för gatewayens GPIO-pinnar.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den naturliga svenska termen GPIO-pinnar.

### 12772. `component::opentherm_gw::services::set_gpio_mode::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12773. `component::opentherm_gw::services::set_gpio_mode::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12774. `component::opentherm_gw::services::set_gpio_mode::fields::id::description`
- Engelska: The ID of the GPIO pin.
- Befintlig svenska: ID för GPIO-stiftet.
- Granskad svenska: GPIO-pinnens ID.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att ID:t gäller själva GPIO-pinnen.

### 12775. `component::opentherm_gw::services::set_gpio_mode::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12776. `component::opentherm_gw::services::set_gpio_mode::fields::mode::description`
- Engelska: Mode to set on the GPIO pin. Values 0 through 6 are accepted for both GPIOs, 7 is only accepted for GPIO "B". See {gpio_modes_documentation_url} for an explanation of the values.
- Befintlig svenska: Läge som ska ställas in på GPIO-stiftet. Värdena 0 till 6 accepteras för båda GPIO-stiften, medan 7 endast accepteras för GPIO "B". Se {gpio_modes_documentation_url} för en förklaring av värdena.
- Granskad svenska: Läget som ska ställas in för GPIO-pinnen. Värdena 0–6 godtas för båda GPIO-pinnarna, medan 7 bara godtas för GPIO-pinne B. Se {gpio_modes_documentation_url} för en förklaring av värdena.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar värdeintervallen och vilken pinne som godtar värde 7; platshållaren är oförändrad.

### 12777. `component::opentherm_gw::services::set_gpio_mode::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12778. `component::opentherm_gw::services::set_gpio_mode::name`
- Engelska: Set gpio mode
- Befintlig svenska: Ställ in GPIO-läge
- Granskad svenska: Ställ in GPIO-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12779. `component::opentherm_gw::services::set_hot_water_ovrd::description`
- Engelska: Sets the domestic hot water enable option on the gateway.
- Befintlig svenska: Ställer in alternativet för aktivering av varmvatten på gatewayen.
- Granskad svenska: Ställer in om tappvarmvattnet ska aktiveras på gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återger enable option som inställning av om tappvarmvattnet ska aktiveras.

### 12780. `component::opentherm_gw::services::set_hot_water_ovrd::fields::dhw_override::description`
- Engelska: Control the domestic hot water enable option. If the boiler has been configured to let the room unit control when to keep a small amount of water preheated, this command can influence that. Value should be 0 or 1 to enable the override in off or on state, or "A" to disable the override.
- Befintlig svenska: Kontrollera aktiveringsalternativet för varmvatten. Om värmepannan har konfigurerats för att låta rumsenheten styra när en liten mängd vatten ska förvärmas, kan detta kommando påverka detta. Värdet ska vara 0 eller 1 för att aktivera åsidosättning i av- eller påläge, eller "A" för att inaktivera åsidosättningen.
- Granskad svenska: Styr aktiveringen av tappvarmvattnet. Om värmepannan är konfigurerad så att rumsenheten styr när en liten mängd vatten ska hållas förvärmd kan kommandot påverka detta. Ange 0 för att aktivera åsidosättningen när varmvattenfunktionen är avstängd, 1 när den är på, eller A för att inaktivera åsidosättningen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar den tekniska termen tappvarmvatten och betydelsen av värdena 0, 1 och A.

### 12781. `component::opentherm_gw::services::set_hot_water_ovrd::fields::dhw_override::name`
- Engelska: Domestic hot water override
- Befintlig svenska: Åsidosättning av varmvatten
- Granskad svenska: Åsidosättning av tappvarmvatten
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma tydliga term som beskrivningen.

### 12782. `component::opentherm_gw::services::set_hot_water_ovrd::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12783. `component::opentherm_gw::services::set_hot_water_ovrd::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12784. `component::opentherm_gw::services::set_hot_water_ovrd::name`
- Engelska: Set hot water override
- Befintlig svenska: Ställ in åsidosättning av varmvatten
- Granskad svenska: Ställ in åsidosättning av tappvarmvatten
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma tydliga term som beskrivningen.

### 12785. `component::opentherm_gw::services::set_hot_water_setpoint::description`
- Engelska: Sets the domestic hot water setpoint on the gateway.
- Befintlig svenska: Ställer in börvärdet för varmvatten på gatewayen.
- Granskad svenska: Ställer in tappvarmvattnets börvärde på gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den svenska facktermen tappvarmvatten.

### 12786. `component::opentherm_gw::services::set_hot_water_setpoint::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12787. `component::opentherm_gw::services::set_hot_water_setpoint::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12788. `component::opentherm_gw::services::set_hot_water_setpoint::fields::temperature::description`
- Engelska: The domestic hot water setpoint to set on the gateway. Not all boilers support this feature. Values between 0 and 90 are accepted, but not all boilers support this range. Check the values of the slave_dhw_min_setp and slave_dhw_max_setp sensors to see the supported range on your boiler.
- Befintlig svenska: Det börvärde för varmvatten som ska ställas in på gatewayen. Alla värmepannor stöder inte denna funktion. Värden mellan 0 och 90 accepteras, men inte alla värmepannor stöder detta intervall. Kontrollera värdena för sensorerna slave_dhw_min_setp och slave_dhw_max_setp för att se vilket intervall som stöds av din värmepanna.
- Granskad svenska: Börvärde för tappvarmvatten som ska ställas in på gatewayen. Alla värmepannor stöder inte funktionen. Värden från 0 till 90 godtas, men alla pannor stöder inte hela intervallet. Kontrollera sensorvärdena slave_dhw_min_setp och slave_dhw_max_setp för att se vilket intervall din värmepanna stöder.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar tappvarmvattenbörvärdet och jämförelsen av pannornas stöd.

### 12789. `component::opentherm_gw::services::set_hot_water_setpoint::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12790. `component::opentherm_gw::services::set_hot_water_setpoint::name`
- Engelska: Set hot water setpoint
- Befintlig svenska: Ställ in börvärde för varmvatten
- Granskad svenska: Ställ in börvärde för varmvatten
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12791. `component::opentherm_gw::services::set_led_mode::description`
- Engelska: Changes the function of the LEDs of the gateway.
- Befintlig svenska: Ändrar funktionen för gatewayens lysdioder.
- Granskad svenska: Ändrar funktionen för gatewayens lysdioder.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att LED här avser gatewayens lysdioder.

### 12792. `component::opentherm_gw::services::set_led_mode::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12793. `component::opentherm_gw::services::set_led_mode::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12794. `component::opentherm_gw::services::set_led_mode::fields::id::description`
- Engelska: The ID of the LED.
- Befintlig svenska: ID:t för lysdioden.
- Granskad svenska: ID:t för lysdioden.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12795. `component::opentherm_gw::services::set_led_mode::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12796. `component::opentherm_gw::services::set_led_mode::fields::mode::description`
- Engelska: The function to assign to the LED. See {led_modes_documentation_url} for an explanation of the values.
- Befintlig svenska: Den funktion som ska tilldelas lysdioden. Se {led_modes_documentation_url} för en förklaring av värdena.
- Granskad svenska: Funktionen som ska tilldelas lysdioden. Se {led_modes_documentation_url} för en förklaring av värdena.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder lysdiod i stället för en direkt förkortningsöversättning; behåller URL-platshållaren.

### 12797. `component::opentherm_gw::services::set_led_mode::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12798. `component::opentherm_gw::services::set_led_mode::name`
- Engelska: Set LED mode
- Befintlig svenska: Ställ in läge för lysdiod
- Granskad svenska: Ställ in lysdiodläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör etiketten kortare och idiomatisk.

### 12799. `component::opentherm_gw::services::set_max_modulation::description`
- Engelska: Overrides the maximum relative modulation level. You will only need this if you are writing your own software thermostat.
- Befintlig svenska: Åsidosätter den maximala relativa moduleringsnivån. Du behöver bara detta om du skriver din egen mjukvarutermostat.
- Granskad svenska: Åsidosätter den högsta relativa moduleringsnivån. Du behöver bara göra detta om du skriver en egen programvarutermostat.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar högsta/maximal och gör instruktionen mer naturlig.

### 12800. `component::opentherm_gw::services::set_max_modulation::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12801. `component::opentherm_gw::services::set_max_modulation::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12802. `component::opentherm_gw::services::set_max_modulation::fields::level::description`
- Engelska: The modulation level to provide to the gateway. Provide a value of -1 to clear the override and forward the value from the thermostat again.
- Befintlig svenska: Moduleringsnivån som ska skickas till gatewayen. Ange ett värde på -1 för att ta bort åsidosättningen och vidarebefordra värdet från termostaten igen.
- Granskad svenska: Moduleringsnivån som ska skickas till gatewayen. Ange -1 för att ta bort åsidosättningen och åter låta termostaten styra värdet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar följden av värdet -1.

### 12803. `component::opentherm_gw::services::set_max_modulation::fields::level::name`
- Engelska: Level
- Befintlig svenska: Nivå
- Granskad svenska: Nivå
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12804. `component::opentherm_gw::services::set_max_modulation::name`
- Engelska: Set max modulation
- Befintlig svenska: Ställ in maximal modulering
- Granskad svenska: Ställ in maximal modulering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12805. `component::opentherm_gw::services::set_outside_temperature::description`
- Engelska: Provides an outside temperature to the thermostat. If your thermostat is unable to display an outside temperature and does not support OTC (Outside Temperature Correction), this has no effect.
- Befintlig svenska: Tillhandahåller en utetemperatur till termostaten. Om din termostat inte kan visa en utetemperatur och inte stöder OTC (Outside Temperature Correction), har detta ingen effekt.
- Granskad svenska: Skickar utetemperaturen till termostaten. Om termostaten inte kan visa utetemperaturen och saknar stöd för OTC (utetemperaturkorrigering) har åtgärden ingen effekt.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Översätter förklaringen av OTC och klargör när åtgärden saknar effekt.

### 12806. `component::opentherm_gw::services::set_outside_temperature::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12807. `component::opentherm_gw::services::set_outside_temperature::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12808. `component::opentherm_gw::services::set_outside_temperature::fields::temperature::description`
- Engelska: The temperature to provide to the thermostat. Values between -40.0 and 64.0 will be accepted, but not all thermostats can display the full range. Any value above 64.0 will clear a previously configured value (suggestion: 99).
- Befintlig svenska: Den temperatur som ska anges till termostaten. Värden mellan -40,0 och 64,0 accepteras, men det är inte alla termostater som kan visa hela intervallet. Alla värden över 64,0 kommer att radera det tidigare konfigurerade värdet (förslag: 99).
- Granskad svenska: Temperaturen som ska skickas till termostaten. Värden mellan -40,0 och 64,0 godtas, men alla termostater kan inte visa hela intervallet. Ett värde över 64,0 tar bort ett tidigare inställt värde (förslag: 99).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder svenska decimaltecken och klargör att värden över gränsen tar bort tidigare värde.

### 12809. `component::opentherm_gw::services::set_outside_temperature::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12810. `component::opentherm_gw::services::set_outside_temperature::name`
- Engelska: Set outside temperature
- Befintlig svenska: Ställ in utetemperatur
- Granskad svenska: Ställ in utetemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12811. `component::opentherm_gw::services::set_setback_temperature::description`
- Engelska: Configures the setback temperature to be used with the GPIO away mode function.
- Befintlig svenska: Konfigurerar sänkningstemperaturen som ska användas med GPIO-funktionen för bortaläge.
- Granskad svenska: Konfigurerar sänkningstemperaturen för GPIO-funktionen för bortaläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör GPIO-bortalägets funktion tydlig på svenska.

### 12812. `component::opentherm_gw::services::set_setback_temperature::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12813. `component::opentherm_gw::services::set_setback_temperature::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12814. `component::opentherm_gw::services::set_setback_temperature::fields::temperature::description`
- Engelska: The setback temperature to configure on the gateway.
- Befintlig svenska: Sänkningstemperaturen som ska konfigureras på gatewayen.
- Granskad svenska: Sänkningstemperaturen som ska konfigureras på gatewayen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder en tydligare bestämd form.

### 12815. `component::opentherm_gw::services::set_setback_temperature::fields::temperature::name`
- Engelska: Temperature
- Befintlig svenska: Temperatur
- Granskad svenska: Temperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12816. `component::opentherm_gw::services::set_setback_temperature::name`
- Engelska: Set setback temperature
- Befintlig svenska: Ställ in sänkningstemperatur
- Granskad svenska: Ställ in sänkningstemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12817. `component::pi_hole::services::disable::description`
- Engelska: Disables configured Pi-hole(s) for an amount of time.
- Befintlig svenska: Inaktiverar konfigurerade Pi-hole-instanser under en viss tid.
- Granskad svenska: Inaktiverar konfigurerade Pi-hole-instanser under en viss tid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12818. `component::pi_hole::services::disable::fields::duration::description`
- Engelska: Time that the Pi-hole should be disabled for.
- Befintlig svenska: Hur länge Pi-hole ska vara inaktiverad.
- Granskad svenska: Hur länge Pi-hole ska vara inaktiverad.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12819. `component::pi_hole::services::disable::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12820. `component::pi_hole::services::disable::name`
- Engelska: Disable
- Befintlig svenska: Inaktivera
- Granskad svenska: Inaktivera
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12821. `component::picnic::services::add_product::description`
- Engelska: Adds a product to the cart using a product ID, product name, or GTIN. Provide only one of these identifiers.
- Befintlig svenska: Lägger till en produkt i varukorgen med produkt-ID, produktnamn eller GTIN. Ange endast en av dessa identifierare.
- Granskad svenska: Lägger till en produkt i varukorgen med produkt-ID, produktnamn eller GTIN. Ange endast en av dessa identifierare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12822. `component::picnic::services::add_product::fields::amount::description`
- Engelska: Amount to add of the selected product.
- Befintlig svenska: Antal att lägga till av den valda produkten.
- Granskad svenska: Antal att lägga till av den valda produkten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12823. `component::picnic::services::add_product::fields::amount::name`
- Engelska: Amount
- Befintlig svenska: Antal
- Granskad svenska: Antal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12824. `component::picnic::services::add_product::fields::config_entry_id::description`
- Engelska: The product will be added to the selected service.
- Befintlig svenska: Produkten kommer att läggas till i den valda tjänsten.
- Granskad svenska: Produkten kommer att läggas till i den valda tjänsten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12825. `component::picnic::services::add_product::fields::config_entry_id::name`
- Engelska: Picnic service
- Befintlig svenska: Picnic-tjänst
- Granskad svenska: Picnic-tjänst
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12826. `component::picnic::services::add_product::fields::product_id::description`
- Engelska: The product ID of a Picnic product.
- Befintlig svenska: Produkt-ID för en Picnic-produkt.
- Granskad svenska: Produkt-ID för en Picnic-produkt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12827. `component::picnic::services::add_product::fields::product_id::name`
- Engelska: Product ID
- Befintlig svenska: Produkt-ID
- Granskad svenska: Produkt-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12828. `component::picnic::services::add_product::fields::product_name::description`
- Engelska: Search for a product and add the first result.
- Befintlig svenska: Sök efter en produkt och lägg till det första resultatet.
- Granskad svenska: Sök efter en produkt och lägg till det första resultatet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12829. `component::picnic::services::add_product::fields::product_name::name`
- Engelska: Product name
- Befintlig svenska: Produktnamn
- Granskad svenska: Produktnamn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12830. `component::picnic::services::add_product::name`
- Engelska: Add a product to the cart
- Befintlig svenska: Lägg till produkt i varukorgen
- Granskad svenska: Lägg till produkt i varukorgen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12831. `component::pilight::services::send::description`
- Engelska: Sends RF code to Pilight device.
- Befintlig svenska: Skickar RF-kod till Pilight-enheten.
- Granskad svenska: Skickar RF-kod till Pilight-enheten.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12832. `component::pilight::services::send::fields::protocol::description`
- Engelska: Protocol that Pilight recognizes. See {pilight_protocols_docs_url} for supported protocols and additional parameters that each protocol supports.
- Befintlig svenska: Protokoll som Pilight känner igen. Se {pilight_protocols_docs_url} för en lista över protokoll som stöds samt ytterligare parametrar som varje protokoll stöder.
- Granskad svenska: Protokoll som Pilight känner igen. Se {pilight_protocols_docs_url} för en lista över protokoll som stöds samt ytterligare parametrar som varje protokoll stöder.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12833. `component::pilight::services::send::fields::protocol::name`
- Engelska: Protocol
- Befintlig svenska: Protokoll
- Granskad svenska: Protokoll
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12834. `component::pilight::services::send::name`
- Engelska: Send
- Befintlig svenska: Skicka
- Granskad svenska: Skicka
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12835. `component::plex::services::refresh_library::description`
- Engelska: Refreshes a Plex library to scan for new and updated media.
- Befintlig svenska: Uppdaterar ett Plex-bibliotek för att söka efter nya och uppdaterade mediefiler.
- Granskad svenska: Uppdaterar ett Plex-bibliotek för att söka efter nya och uppdaterade mediefiler.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12836. `component::plex::services::refresh_library::fields::library_name::description`
- Engelska: Name of the Plex library to refresh.
- Befintlig svenska: Namn på det Plex-bibliotek som ska uppdateras.
- Granskad svenska: Namn på det Plex-bibliotek som ska uppdateras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12837. `component::plex::services::refresh_library::fields::library_name::name`
- Engelska: Library name
- Befintlig svenska: Bibliotekets namn
- Granskad svenska: Bibliotekets namn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12838. `component::plex::services::refresh_library::fields::server_name::description`
- Engelska: Name of a Plex server if multiple Plex servers configured.
- Befintlig svenska: Namn på en Plex-server om flera Plex-servrar är konfigurerade.
- Granskad svenska: Namn på en Plex-server om flera Plex-servrar är konfigurerade.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12839. `component::plex::services::refresh_library::fields::server_name::name`
- Engelska: Server name
- Befintlig svenska: Serverns namn
- Granskad svenska: Serverns namn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12840. `component::plex::services::refresh_library::name`
- Engelska: Refresh library
- Befintlig svenska: Uppdatera biblioteket
- Granskad svenska: Uppdatera biblioteket
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12843. `component::profiler::services::dump_log_objects::description`
- Engelska: Lets the Profiler dump the repr of all matching objects to the log.
- Befintlig svenska: Låter Profiler dumpa 'repr' för alla matchande objekt till loggen.
- Granskad svenska: Låter Profiler dumpa 'repr' för alla matchande objekt till loggen.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12844. `component::profiler::services::dump_log_objects::fields::type::description`
- Engelska: The type of objects to dump to the log.
- Befintlig svenska: Vilken typ av objekt som ska dumpas till loggen.
- Granskad svenska: Vilken typ av objekt som ska dumpas till loggen.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12845. `component::profiler::services::dump_log_objects::fields::type::name`
- Engelska: Type
- Befintlig svenska: Typ
- Granskad svenska: Typ
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12846. `component::profiler::services::dump_log_objects::name`
- Engelska: Dump log objects
- Befintlig svenska: Dumpa loggobjekt
- Granskad svenska: Dumpa loggobjekt
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12847. `component::profiler::services::log_event_loop_scheduled::description`
- Engelska: Lets the Profiler log what is scheduled in the event loop.
- Befintlig svenska: Låter Profiler logga vad som är schemalagt i händelseloopen.
- Granskad svenska: Låter Profiler logga vad som är schemalagt i händelseloopen.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12848. `component::profiler::services::log_event_loop_scheduled::name`
- Engelska: Log event loop scheduled
- Befintlig svenska: Logga vad som är schemalagt i händelseloopen
- Granskad svenska: Logga vad som är schemalagt i händelseloopen
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12849. `component::profiler::services::log_thread_frames::description`
- Engelska: Lets the Profiler log the current frames for all threads.
- Befintlig svenska: Låter Profiler logga aktuella stackramar för alla trådar.
- Granskad svenska: Låter Profiler logga aktuella stackramar för alla trådar.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12850. `component::profiler::services::log_thread_frames::name`
- Engelska: Log thread frames
- Befintlig svenska: Logga stackramar för alla trådar
- Granskad svenska: Logga stackramar för alla trådar
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12851. `component::profiler::services::lru_stats::description`
- Engelska: Lets the Profiler log the stats of all LRU caches.
- Befintlig svenska: Låter Profiler logga statistiken för alla LRU-cacher.
- Granskad svenska: Låter Profiler logga statistiken för alla LRU-cacher.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12852. `component::profiler::services::lru_stats::name`
- Engelska: Log LRU stats
- Befintlig svenska: Logga LRU-statistik
- Granskad svenska: Logga LRU-statistik
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12853. `component::profiler::services::memory::description`
- Engelska: Lets the Profiler create a memory profile for a specified number of seconds.
- Befintlig svenska: Låter Profiler skapa en minnesprofil under ett angivet antal sekunder.
- Granskad svenska: Låter Profiler skapa en minnesprofil under ett angivet antal sekunder.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12854. `component::profiler::services::memory::fields::seconds::description`
- Engelska: The number of seconds to run the Profiler.
- Befintlig svenska: Antal sekunder som Profiler ska köras.
- Granskad svenska: Antal sekunder som Profiler ska köras.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12855. `component::profiler::services::memory::fields::seconds::name`
- Engelska: Seconds
- Befintlig svenska: Sekunder
- Granskad svenska: Sekunder
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12856. `component::profiler::services::memory::name`
- Engelska: Create memory profile
- Befintlig svenska: Skapa minnesprofil
- Granskad svenska: Skapa minnesprofil
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12857. `component::profiler::services::start::description`
- Engelska: Lets the Profiler create a system profile for a specified number of seconds.
- Befintlig svenska: Låter Profiler skapa en systemprofil under ett angivet antal sekunder.
- Granskad svenska: Låter Profiler skapa en systemprofil under ett angivet antal sekunder.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12858. `component::profiler::services::start::fields::seconds::description`
- Engelska: The number of seconds to run the Profiler.
- Befintlig svenska: Antal sekunder som Profiler ska köras.
- Granskad svenska: Antal sekunder som Profiler ska köras.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12859. `component::profiler::services::start::fields::seconds::name`
- Engelska: Seconds
- Befintlig svenska: Sekunder
- Granskad svenska: Sekunder
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12860. `component::profiler::services::start::name`
- Engelska: Create system profile
- Befintlig svenska: Skapa systemprofil
- Granskad svenska: Skapa systemprofil
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12861. `component::profiler::services::start_log_object_sources::description`
- Engelska: Starts the Profiler logging sources of new objects in memory.
- Befintlig svenska: Startar Profiler-loggning av källorna till nya objekt i minnet.
- Granskad svenska: Startar Profiler-loggning av källorna till nya objekt i minnet.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12862. `component::profiler::services::start_log_object_sources::fields::max_objects::description`
- Engelska: The maximum number of objects to log.
- Befintlig svenska: Maximalt antal objekt som ska loggas.
- Granskad svenska: Maximalt antal objekt som ska loggas.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12863. `component::profiler::services::start_log_object_sources::fields::max_objects::name`
- Engelska: Maximum objects
- Befintlig svenska: Maximalt antal objekt
- Granskad svenska: Maximalt antal objekt
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12864. `component::profiler::services::start_log_object_sources::fields::scan_interval::description`
- Engelska: The number of seconds between logging objects.
- Befintlig svenska: Antalet sekunder mellan loggning av objekt.
- Granskad svenska: Antalet sekunder mellan loggning av objekt.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12865. `component::profiler::services::start_log_object_sources::fields::scan_interval::name`
- Engelska: Scan interval
- Befintlig svenska: Skanningsintervall
- Granskad svenska: Skanningsintervall
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12866. `component::profiler::services::start_log_object_sources::name`
- Engelska: Start logging object sources
- Befintlig svenska: Börja logga objektkällor
- Granskad svenska: Börja logga objektkällor
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12867. `component::profiler::services::start_log_objects::description`
- Engelska: Starts the Profiler logging growth of objects in memory.
- Befintlig svenska: Startar Profiler-loggning av objektökningar i minnet.
- Granskad svenska: Startar Profiler-loggning av objektökningar i minnet.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12868. `component::profiler::services::start_log_objects::fields::scan_interval::description`
- Engelska: The number of seconds between logging objects.
- Befintlig svenska: Antalet sekunder mellan loggning av objekt.
- Granskad svenska: Antalet sekunder mellan loggning av objekt.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12869. `component::profiler::services::start_log_objects::fields::scan_interval::name`
- Engelska: Scan interval
- Befintlig svenska: Skanningsintervall
- Granskad svenska: Skanningsintervall
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12870. `component::profiler::services::start_log_objects::name`
- Engelska: Start logging objects
- Befintlig svenska: Börja logga objekt
- Granskad svenska: Börja logga objekt
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12871. `component::profiler::services::stop_log_object_sources::description`
- Engelska: Stops the Profiler logging sources of new objects in memory.
- Befintlig svenska: Stoppar Profiler-loggning av källorna till nya objekt i minnet.
- Granskad svenska: Stoppar Profiler-loggning av källorna till nya objekt i minnet.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12872. `component::profiler::services::stop_log_object_sources::name`
- Engelska: Stop logging object sources
- Befintlig svenska: Sluta logga objektkällor
- Granskad svenska: Sluta logga objektkällor
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12873. `component::profiler::services::stop_log_objects::description`
- Engelska: Stops the Profiler logging growth of objects in memory.
- Befintlig svenska: Stoppar Profiler-loggning av objektökningar i minnet.
- Granskad svenska: Stoppar Profiler-loggning av objektökningar i minnet.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12874. `component::profiler::services::stop_log_objects::name`
- Engelska: Stop logging objects
- Befintlig svenska: Sluta logga objekt
- Granskad svenska: Sluta logga objekt
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 12875. `component::prosegur::services::request_image::description`
- Engelska: Requests a new image from a Prosegur camera.
- Befintlig svenska: Begär en ny bild från en Prosegur-kamera.
- Granskad svenska: Begär en ny bild från en Prosegur-kamera.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12876. `component::prosegur::services::request_image::name`
- Engelska: Request camera image
- Befintlig svenska: Begär kamerabild
- Granskad svenska: Begär kamerabild
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12877. `component::ps4::services::send_command::description`
- Engelska: Emulates button press for PlayStation 4.
- Befintlig svenska: Emulerar knapptryckning för PlayStation 4.
- Granskad svenska: Emulerar knapptryckning för PlayStation 4.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 12841: `component::plex::services::scan_for_clients::description` — `Scans for available clients from the Plex server(s), local network, and plex.tv.` → `Söker efter tillgängliga klienter från Plex-servrar, det lokala nätverket och plex.tv.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 12842: `component::plex::services::scan_for_clients::name` — `Scan for clients` → `Sök efter klienter`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## TMX och fortsatt status

TMX: 53056 poster (65 nya och 55 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `ce4073d5638ab72d9baee47f512de09aede869e0ff812efd38aaf1fa105cecab`.

Nästa position: **12878**. Core-granskningen fortsätter; omfattningen är inte färdig.
