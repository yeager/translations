# Home Assistant Core, batch 100: position 12638–12757

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 104 direkta källmatchningar och 16 referenser. Ingen sträng saknade aktiv källväg. Alla 120 aktiva rader saknade tidigare fullnyckelrapport.

21 översättningar ändrades i Lokalise och API-lästes tillbaka. 99 aktiva värden behölls. Alla 16 aliasreferenser matchar efter livekontroll sina 10 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. Hunspell-sv har fått saknade svenska former för förbikoppla och Nuki Opener. Testsviten passerade 20/20; Hunspell-ändringen pushades i commit `d26b999`. Ingen paketrelease gjordes.

## Aktuella nycklar

### 12638. `component::netatmo::services::unregister_webhook::name`
- Engelska: Unregister webhook
- Befintlig svenska: Avregistrera webhook
- Granskad svenska: Avregistrera webhook
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12639. `component::netgear_lte::services::connect_lte::description`
- Engelska: Asks the modem to establish the LTE connection.
- Befintlig svenska: Ber modemet att upprätta LTE-anslutningen.
- Granskad svenska: Ber modemet att upprätta LTE-anslutningen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Asks” återges som en begäran, inte som ett påstående om att anslutningen redan upprättas.

### 12640. `component::netgear_lte::services::connect_lte::fields::host::description`
- Engelska: The modem that should connect.
- Befintlig svenska: Modemet som ska ansluta.
- Granskad svenska: Modemet som ska ansluta.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12641. `component::netgear_lte::services::connect_lte::fields::host::name`
- Engelska: Host
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12642. `component::netgear_lte::services::connect_lte::name`
- Engelska: Connect LTE
- Befintlig svenska: Anslut LTE
- Granskad svenska: Anslut LTE
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12643. `component::netgear_lte::services::delete_sms::description`
- Engelska: Deletes messages from the modem inbox.
- Befintlig svenska: Tar bort meddelanden från modemets inkorg.
- Granskad svenska: Tar bort meddelanden från modemets inkorg.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12644. `component::netgear_lte::services::delete_sms::fields::host::description`
- Engelska: The modem that should have a message deleted.
- Befintlig svenska: Modemet där ett meddelande ska tas bort.
- Granskad svenska: Modemet där ett meddelande ska tas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12645. `component::netgear_lte::services::delete_sms::fields::host::name`
- Engelska: Host
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12646. `component::netgear_lte::services::delete_sms::fields::sms_id::description`
- Engelska: Integer or list of integers with inbox IDs of messages to delete.
- Befintlig svenska: Heltal eller lista över heltal med inkorgs-ID för meddelanden som ska tas bort.
- Granskad svenska: Heltal eller lista över heltal med inkorgs-ID för meddelanden som ska tas bort.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att heltalen anger meddelandenas inkorgs-ID:n.

### 12647. `component::netgear_lte::services::delete_sms::fields::sms_id::name`
- Engelska: SMS ID
- Befintlig svenska: SMS-ID
- Granskad svenska: SMS-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12648. `component::netgear_lte::services::delete_sms::name`
- Engelska: Delete SMS
- Befintlig svenska: Ta bort SMS
- Granskad svenska: Ta bort SMS
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12649. `component::netgear_lte::services::disconnect_lte::description`
- Engelska: Asks the modem to close the LTE connection.
- Befintlig svenska: Ber modemet att stänga LTE-anslutningen.
- Granskad svenska: Ber modemet att stänga LTE-anslutningen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12650. `component::netgear_lte::services::disconnect_lte::fields::host::description`
- Engelska: The modem that should disconnect.
- Befintlig svenska: Modemet som ska kopplas bort.
- Granskad svenska: Modemet som ska kopplas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12651. `component::netgear_lte::services::disconnect_lte::fields::host::name`
- Engelska: Host
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12652. `component::netgear_lte::services::disconnect_lte::name`
- Engelska: Disconnect LTE
- Befintlig svenska: Koppla bort LTE
- Granskad svenska: Koppla bort LTE
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12653. `component::netgear_lte::services::set_option::description`
- Engelska: Sets options on the modem.
- Befintlig svenska: Ställer in alternativen på modemet.
- Granskad svenska: Ställer in alternativen på modemet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12654. `component::netgear_lte::services::set_option::fields::autoconnect::description`
- Engelska: Auto-connect mode.
- Befintlig svenska: Läge för automatisk anslutning.
- Granskad svenska: Läge för automatisk anslutning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12655. `component::netgear_lte::services::set_option::fields::autoconnect::name`
- Engelska: Auto-connect
- Befintlig svenska: Automatisk anslutning
- Granskad svenska: Automatisk anslutning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12656. `component::netgear_lte::services::set_option::fields::failover::description`
- Engelska: Failover mode.
- Befintlig svenska: Läge för redundansväxling.
- Granskad svenska: Läge för redundansväxling.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den tekniska calquen redundansväxling med begripligt svenskt funktionsnamn.

### 12657. `component::netgear_lte::services::set_option::fields::failover::name`
- Engelska: Failover
- Befintlig svenska: Redundansväxling
- Granskad svenska: Redundansväxling
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma svenska benämning för funktionen.

### 12658. `component::netgear_lte::services::set_option::fields::host::description`
- Engelska: The modem to set options on.
- Befintlig svenska: Modemet som alternativen ska ställas in på.
- Granskad svenska: Modemet som alternativen ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12659. `component::netgear_lte::services::set_option::fields::host::name`
- Engelska: Host
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12660. `component::netgear_lte::services::set_option::name`
- Engelska: Set option
- Befintlig svenska: Ställ in alternativ
- Granskad svenska: Ställ in alternativ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12661. `component::nexia::services::set_aircleaner_mode::description`
- Engelska: Sets the air cleaner mode.
- Befintlig svenska: Ställer in läge för luftrenare.
- Granskad svenska: Ställer in läge för luftrenare.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör beskrivningen idiomatisk och tydlig.

### 12662. `component::nexia::services::set_aircleaner_mode::fields::aircleaner_mode::description`
- Engelska: The air cleaner mode to set.
- Befintlig svenska: Luftrenarens läge som ska ställas in.
- Granskad svenska: Luftrenarens läge som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12663. `component::nexia::services::set_aircleaner_mode::fields::aircleaner_mode::name`
- Engelska: Air cleaner mode
- Befintlig svenska: Läge för luftrenare
- Granskad svenska: Läge för luftrenare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kortar fältetiketten utan att tappa betydelsen.

### 12664. `component::nexia::services::set_aircleaner_mode::name`
- Engelska: Set air cleaner mode
- Befintlig svenska: Ställ in läge för luftrenare
- Granskad svenska: Ställ in läge för luftrenare
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12665. `component::nexia::services::set_humidify_setpoint::description`
- Engelska: Sets the target humidity for heating.
- Befintlig svenska: Ställer in målfuktigheten för uppvärmning.
- Granskad svenska: Ställer in målfuktigheten för uppvärmning.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återger target humidity som luftfuktighetens börvärde.

### 12666. `component::nexia::services::set_humidify_setpoint::fields::humidity::description`
- Engelska: The setpoint for humidification when heating.
- Befintlig svenska: Börvärdet för luftfuktning vid uppvärmning.
- Granskad svenska: Börvärdet för luftfuktning vid uppvärmning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12667. `component::nexia::services::set_humidify_setpoint::fields::humidity::name`
- Engelska: Humidity
- Befintlig svenska: Luftfuktighet
- Granskad svenska: Luftfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12668. `component::nexia::services::set_humidify_setpoint::name`
- Engelska: Set humidify setpoint
- Befintlig svenska: Ställ in börvärde för luftfuktning
- Granskad svenska: Ställ in börvärde för luftfuktning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12669. `component::nexia::services::set_hvac_run_mode::description`
- Engelska: Sets the run and/or operation mode of the HVAC system.
- Befintlig svenska: Ställer in kör- och/eller driftläge för HVAC-systemet.
- Granskad svenska: Ställer in kör- och/eller driftläge för HVAC-systemet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den etablerade svenska förkortningen VVS i stället för HVAC.

### 12670. `component::nexia::services::set_hvac_run_mode::fields::hvac_mode::description`
- Engelska: The HVAC mode to use for the schedule or hold. If not specified, the current HVAC mode will be used.
- Befintlig svenska: HVAC-läge som ska användas för schemat eller den tillfälliga inställningen. Om inget anges används det aktuella HVAC-läget.
- Granskad svenska: HVAC-läge som ska användas för schemat eller den tillfälliga inställningen. Om inget anges används det aktuella HVAC-läget.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder VVS konsekvent och uttrycker hold som tillfällig inställning.

### 12671. `component::nexia::services::set_hvac_run_mode::fields::hvac_mode::name`
- Engelska: HVAC mode
- Befintlig svenska: HVAC-läge
- Granskad svenska: HVAC-läge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder svensk term för HVAC mode.

### 12672. `component::nexia::services::set_hvac_run_mode::fields::run_mode::description`
- Engelska: Run the schedule or hold. If not specified, the current run mode will be used.
- Befintlig svenska: Kör schemat eller den tillfälliga inställningen. Om inget anges används aktuellt körläge.
- Granskad svenska: Kör schemat eller den tillfälliga inställningen. Om inget anges används aktuellt körläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12673. `component::nexia::services::set_hvac_run_mode::fields::run_mode::name`
- Engelska: Run mode
- Befintlig svenska: Driftläge
- Granskad svenska: Driftläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12674. `component::nexia::services::set_hvac_run_mode::name`
- Engelska: Set HVAC run mode
- Befintlig svenska: Ställ in driftläge för HVAC
- Granskad svenska: Ställ in driftläge för HVAC
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänsteetiketten svensk och tydlig.

### 12675. `component::nissan_leaf::services::start_charge::description`
- Engelska: Starts the vehicle charging. It must be plugged in first!
- Befintlig svenska: Startar fordonets laddning. Fordonet måste först anslutas.
- Granskad svenska: Startar fordonets laddning. Fordonet måste först anslutas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12676. `component::nissan_leaf::services::start_charge::fields::vin::description`
- Engelska: The vehicle identification number (VIN) of the vehicle, 17 characters.
- Befintlig svenska: Fordonets 17 tecken långa identifieringsnummer (VIN).
- Granskad svenska: Fordonets 17 tecken långa identifieringsnummer (VIN).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12677. `component::nissan_leaf::services::start_charge::fields::vin::name`
- Engelska: VIN
- Befintlig svenska: VIN
- Granskad svenska: VIN
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12678. `component::nissan_leaf::services::start_charge::name`
- Engelska: Start charge
- Befintlig svenska: Starta laddning
- Granskad svenska: Starta laddning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12679. `component::nissan_leaf::services::update::description`
- Engelska: Fetches the last state of the vehicle of all your accounts, requesting an update from of the state from the car if possible.
- Befintlig svenska: Hämtar fordonets senaste status för alla dina konton och begär en uppdatering av statusen från bilen om möjligt.
- Granskad svenska: Hämtar fordonets senaste status för alla dina konton och begär en uppdatering av statusen från bilen om möjligt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12680. `component::nissan_leaf::services::update::fields::vin::description`
- Engelska: The vehicle identification number (VIN) of the vehicle, 17 characters.
- Befintlig svenska: Fordonets 17 tecken långa identifieringsnummer (VIN).
- Granskad svenska: Fordonets 17 tecken långa identifieringsnummer (VIN).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12681. `component::nissan_leaf::services::update::fields::vin::name`
- Engelska: VIN
- Befintlig svenska: VIN
- Granskad svenska: VIN
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12682. `component::nissan_leaf::services::update::name`
- Engelska: Update
- Befintlig svenska: Uppdatera
- Granskad svenska: Uppdatera
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12683. `component::nuki::services::lock_n_go::description`
- Engelska: Unlocks the door, waits a few seconds then re-locks. The wait period can be customized through the app.
- Befintlig svenska: Låser upp dörren, väntar några sekunder och låser sedan igen. Väntetiden kan anpassas via appen.
- Granskad svenska: Låser upp dörren, väntar några sekunder och låser sedan igen. Väntetiden kan anpassas via appen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12684. `component::nuki::services::lock_n_go::fields::unlatch::description`
- Engelska: Whether to also unlatch the door when unlocking it.
- Befintlig svenska: Anger om dörrens fallkolv också ska dras in när dörren låses upp.
- Granskad svenska: Anger om dörrens fallkolv också ska dras in när dörren låses upp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12685. `component::nuki::services::lock_n_go::fields::unlatch::name`
- Engelska: Unlatch
- Befintlig svenska: Dra in fallkolv
- Granskad svenska: Dra in fallkolv
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12686. `component::nuki::services::lock_n_go::name`
- Engelska: Lock 'n' Go
- Befintlig svenska: Lock 'n' Go
- Granskad svenska: Lock 'n' Go
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12687. `component::nuki::services::set_continuous_mode::description`
- Engelska: Enables or disables continuous mode on Nuki Opener.
- Befintlig svenska: Aktiverar eller inaktiverar kontinuerligt läge för Nuki-öppnaren.
- Granskad svenska: Aktiverar eller inaktiverar kontinuerligt läge för Nuki-öppnaren.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Återställer produktens officiella namn Nuki Opener i stället för en egen översättning.

### 12688. `component::nuki::services::set_continuous_mode::fields::enable::description`
- Engelska: Whether to enable or disable the feature.
- Befintlig svenska: Om funktionen ska aktiveras eller inaktiveras.
- Granskad svenska: Om funktionen ska aktiveras eller inaktiveras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12689. `component::nuki::services::set_continuous_mode::fields::enable::name`
- Engelska: Enable
- Befintlig svenska: Aktivera
- Granskad svenska: Aktivera
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12690. `component::nuki::services::set_continuous_mode::name`
- Engelska: Set continuous mode
- Befintlig svenska: Ställ in kontinuerligt läge
- Granskad svenska: Ställ in kontinuerligt läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12691. `component::nx584::services::bypass_zone::description`
- Engelska: Bypasses a zone.
- Befintlig svenska: Förbikopplar en zon.
- Granskad svenska: Förbikopplar en zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12692. `component::nx584::services::bypass_zone::fields::zone::description`
- Engelska: The number of the zone to be bypassed.
- Befintlig svenska: Numret på den zon som ska förbikopplas.
- Granskad svenska: Numret på den zon som ska förbikopplas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12693. `component::nx584::services::bypass_zone::fields::zone::name`
- Engelska: Zone
- Befintlig svenska: Zon
- Granskad svenska: Zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12694. `component::nx584::services::bypass_zone::name`
- Engelska: Bypass zone
- Befintlig svenska: Förbikoppla zon
- Granskad svenska: Förbikoppla zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12695. `component::nx584::services::unbypass_zone::description`
- Engelska: Un-Bypasses a zone.
- Befintlig svenska: Tar bort förbikopplingen av en zon.
- Granskad svenska: Tar bort förbikopplingen av en zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12696. `component::nx584::services::unbypass_zone::fields::zone::description`
- Engelska: The number of the zone to be un-bypassed.
- Befintlig svenska: Numret på den zon vars förbikoppling ska tas bort.
- Granskad svenska: Numret på den zon vars förbikoppling ska tas bort.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12697. `component::nx584::services::unbypass_zone::fields::zone::name`
- Engelska: Zone
- Befintlig svenska: Zon
- Granskad svenska: Zon
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12698. `component::nx584::services::unbypass_zone::name`
- Engelska: Un-bypass zone
- Befintlig svenska: Ta bort zonens förbikoppling
- Granskad svenska: Ta bort zonens förbikoppling
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12699. `component::nzbget::services::pause::description`
- Engelska: Pauses download queue.
- Befintlig svenska: Pausar nedladdningskön.
- Granskad svenska: Pausar nedladdningskön.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12700. `component::nzbget::services::pause::name`
- Engelska: Pause
- Befintlig svenska: Pausa
- Granskad svenska: Pausa
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12701. `component::nzbget::services::resume::description`
- Engelska: Resumes download queue.
- Befintlig svenska: Återupptar nedladdningskön.
- Granskad svenska: Återupptar nedladdningskön.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12702. `component::nzbget::services::resume::name`
- Engelska: Resume
- Befintlig svenska: Återuppta
- Granskad svenska: Återuppta
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12703. `component::nzbget::services::set_speed::description`
- Engelska: Sets download speed limit.
- Befintlig svenska: Ställer in begränsning för nedladdningshastighet.
- Granskad svenska: Ställer in begränsning för nedladdningshastighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12704. `component::nzbget::services::set_speed::fields::speed::description`
- Engelska: Speed limit. 0 is unlimited.
- Befintlig svenska: Hastighetsbegränsning. 0 är obegränsat.
- Granskad svenska: Hastighetsbegränsning. 0 är obegränsat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12705. `component::nzbget::services::set_speed::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12706. `component::nzbget::services::set_speed::name`
- Engelska: Set speed
- Befintlig svenska: Ställ in hastighet
- Granskad svenska: Ställ in hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12707. `component::ombi::services::submit_movie_request::description`
- Engelska: Searches for a movie and requests the first result.
- Befintlig svenska: Söker efter en film och begär det första resultatet.
- Granskad svenska: Söker efter en film och begär det första resultatet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12708. `component::ombi::services::submit_movie_request::fields::name::description`
- Engelska: Search parameter.
- Befintlig svenska: Sökparameter.
- Granskad svenska: Sökparameter.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Sökterm är den naturliga svenska etiketten.

### 12709. `component::ombi::services::submit_movie_request::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12710. `component::ombi::services::submit_movie_request::name`
- Engelska: Submit movie request
- Befintlig svenska: Skicka filmförfrågan
- Granskad svenska: Skicka filmförfrågan
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12711. `component::ombi::services::submit_music_request::description`
- Engelska: Searches for a music album and requests the first result.
- Befintlig svenska: Söker efter ett musikalbum och begär det första resultatet.
- Granskad svenska: Söker efter ett musikalbum och begär det första resultatet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12712. `component::ombi::services::submit_music_request::fields::name::description`
- Engelska: Search parameter.
- Befintlig svenska: Sökparameter.
- Granskad svenska: Sökterm.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12713. `component::ombi::services::submit_music_request::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12714. `component::ombi::services::submit_music_request::name`
- Engelska: Submit music request
- Befintlig svenska: Skicka musikförfrågan
- Granskad svenska: Skicka musikförfrågan
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12715. `component::ombi::services::submit_tv_request::description`
- Engelska: Searches for a TV show and requests the first result.
- Befintlig svenska: Söker efter en TV-serie och begär det första resultatet.
- Granskad svenska: Söker efter en TV-serie och begär det första resultatet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer svensk gemenstil för tv och använder tv-serie.

### 12716. `component::ombi::services::submit_tv_request::fields::name::description`
- Engelska: Search parameter.
- Befintlig svenska: Sökparameter.
- Granskad svenska: Sökterm.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12717. `component::ombi::services::submit_tv_request::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12718. `component::ombi::services::submit_tv_request::fields::season::description`
- Engelska: Which season(s) to request.
- Befintlig svenska: Vilka säsonger som ska begäras.
- Granskad svenska: Vilka säsonger som ska begäras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12719. `component::ombi::services::submit_tv_request::fields::season::name`
- Engelska: Season
- Befintlig svenska: Säsong
- Granskad svenska: Säsong
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12720. `component::ombi::services::submit_tv_request::name`
- Engelska: Submit TV request
- Befintlig svenska: Skicka TV-förfrågan
- Granskad svenska: Skicka TV-förfrågan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer svensk gemenstil för tv.

### 12721. `component::omnilogic::services::set_pump_speed::description`
- Engelska: Sets the run speed of a variable speed pump.
- Befintlig svenska: Ställer in körhastigheten för en pump med variabel hastighet.
- Granskad svenska: Ställer in körhastigheten för en pump med variabel hastighet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den onaturliga sammansättningen körhastighet.

### 12722. `component::omnilogic::services::set_pump_speed::fields::speed::description`
- Engelska: Speed for the pump between min and max speed.
- Befintlig svenska: Hastighet för pumpen mellan min- och maxhastighet.
- Granskad svenska: Hastighet för pumpen mellan min- och maxhastighet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uttrycker gränserna naturligt på svenska.

### 12723. `component::omnilogic::services::set_pump_speed::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12724. `component::omnilogic::services::set_pump_speed::name`
- Engelska: Set pump speed
- Befintlig svenska: Ställ in pumphastighet
- Granskad svenska: Ställ in pumphastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12725. `component::onvif::services::ptz::description`
- Engelska: If your ONVIF camera supports PTZ, you will be able to pan, tilt or zoom your camera.
- Befintlig svenska: Om din ONVIF-kamera har stöd för PTZ kan du panorera, luta eller zooma kameran.
- Granskad svenska: Om din ONVIF-kamera har stöd för PTZ kan du panorera, luta eller zooma kameran.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12726. `component::onvif::services::ptz::fields::continuous_duration::description`
- Engelska: Set ContinuousMove delay in seconds before stopping the move.
- Befintlig svenska: Ställ in fördröjningen för ContinuousMove i sekunder innan rörelsen stoppas.
- Granskad svenska: Ställ in fördröjningen för ContinuousMove i sekunder innan rörelsen stoppas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12727. `component::onvif::services::ptz::fields::continuous_duration::name`
- Engelska: Continuous duration
- Befintlig svenska: Varaktighet för kontinuerlig rörelse
- Granskad svenska: Varaktighet för kontinuerlig rörelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12728. `component::onvif::services::ptz::fields::distance::description`
- Engelska: Distance coefficient. Sets how much PTZ should be executed in one request.
- Befintlig svenska: Avståndskoefficient. Ställer in hur mycket PTZ som ska utföras i en begäran.
- Granskad svenska: Avståndskoefficient. Ställer in hur mycket PTZ som ska utföras i en begäran.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Klargör att koefficienten styr hur mycket kamerarörelse som görs per anrop.

### 12729. `component::onvif::services::ptz::fields::distance::name`
- Engelska: Distance
- Befintlig svenska: Avstånd
- Granskad svenska: Avstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12730. `component::onvif::services::ptz::fields::move_mode::description`
- Engelska: PTZ moving mode.
- Befintlig svenska: Läge för PTZ-förflyttning.
- Granskad svenska: Läge för PTZ-förflyttning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12731. `component::onvif::services::ptz::fields::move_mode::name`
- Engelska: Move Mode
- Befintlig svenska: Förflyttningsläge
- Granskad svenska: Förflyttningsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12732. `component::onvif::services::ptz::fields::pan::description`
- Engelska: Pan direction.
- Befintlig svenska: Panoreringsriktning.
- Granskad svenska: Panoreringsriktning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12733. `component::onvif::services::ptz::fields::pan::name`
- Engelska: Pan
- Befintlig svenska: Panorering
- Granskad svenska: Panorering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12734. `component::onvif::services::ptz::fields::preset::description`
- Engelska: PTZ preset profile token. Sets the preset profile token which is executed with GotoPreset.
- Befintlig svenska: Profiltoken för PTZ-förinställningen. Anger förinställningens profiltoken som används med GotoPreset.
- Granskad svenska: Profiltoken för PTZ-förinställningen. Anger förinställningens profiltoken som används med GotoPreset.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort upprepningen av profiltoken och preciserar den funktionella profilen.

### 12735. `component::onvif::services::ptz::fields::preset::name`
- Engelska: Preset
- Befintlig svenska: Förinställning
- Granskad svenska: Förinställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12736. `component::onvif::services::ptz::fields::speed::description`
- Engelska: Speed coefficient. Sets how fast PTZ will be executed.
- Befintlig svenska: Hastighetskoefficient. Ställer in hur snabbt PTZ ska köras.
- Granskad svenska: Hastighetskoefficient. Ställer in hur snabbt PTZ ska köras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12737. `component::onvif::services::ptz::fields::speed::name`
- Engelska: Speed
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12738. `component::onvif::services::ptz::fields::tilt::description`
- Engelska: Tilt direction.
- Befintlig svenska: Lutningsriktning.
- Granskad svenska: Lutningsriktning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12739. `component::onvif::services::ptz::fields::tilt::name`
- Engelska: Tilt
- Befintlig svenska: Lutning
- Granskad svenska: Lutning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12740. `component::onvif::services::ptz::fields::zoom::description`
- Engelska: Zoom.
- Befintlig svenska: Zoom.
- Granskad svenska: Zoom.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12741. `component::onvif::services::ptz::fields::zoom::name`
- Engelska: Zoom
- Befintlig svenska: Zoom
- Granskad svenska: Zoom
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12742. `component::onvif::services::ptz::name`
- Engelska: PTZ
- Befintlig svenska: PTZ
- Granskad svenska: PTZ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12743. `component::openhome::services::invoke_pin::description`
- Engelska: Starts playing content pinned on the specified device.
- Befintlig svenska: Startar uppspelning av innehåll som har fästs på den angivna enheten.
- Granskad svenska: Startar uppspelning av innehåll som har fästs på den angivna enheten.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Korrigerar svenska verbval för innehåll som är pin:at i OpenHome.

### 12744. `component::openhome::services::invoke_pin::fields::pin::description`
- Engelska: ID of the pinned content.
- Befintlig svenska: ID för det fästa innehållet.
- Granskad svenska: ID för det fästa innehållet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12745. `component::openhome::services::invoke_pin::fields::pin::name`
- Engelska: Pin ID
- Befintlig svenska: Pin-ID
- Granskad svenska: Pin-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12746. `component::openhome::services::invoke_pin::name`
- Engelska: Play pin
- Befintlig svenska: Spela upp fäst innehåll
- Granskad svenska: Spela upp fäst innehåll
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12747. `component::opentherm_gw::services::reset_gateway::description`
- Engelska: Resets the OpenTherm Gateway.
- Befintlig svenska: Återställer OpenTherm-gatewayen.
- Granskad svenska: Återställer OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12748. `component::opentherm_gw::services::reset_gateway::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12749. `component::opentherm_gw::services::reset_gateway::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12750. `component::opentherm_gw::services::reset_gateway::name`
- Engelska: Reset gateway
- Befintlig svenska: Återställ gateway
- Granskad svenska: Återställ gateway
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12751. `component::opentherm_gw::services::set_central_heating_ovrd::description`
- Engelska: Sets the central heating override option on the gateway. When overriding the control setpoint (via a 'Set control setpoint' action with a value other than 0), the gateway automatically enables the central heating override to start heating. This action can then be used to control the central heating override status. To return control of the central heating to the thermostat, use the 'Set control setpoint' action with temperature value 0. You will only need this if you are writing your own software thermostat.
- Befintlig svenska: Ställer in alternativet för åsidosättning av centralvärme på gatewayen. Vid åsidosättande av börvärdet (via en 'Set control set point'-åtgärd med ett värde annat än 0) aktiverar gatewayen automatiskt åsidosättandet av centralvärmen för att starta uppvärmningen. Denna tjänst kan sedan användas för att styra statusen för centralvärmens åsidosättning. För att återföra kontrollen av centralvärmen till termostaten, anropa 'Set control set point'-tjänsten med temperaturvärdet 0. Du behöver bara använda detta läge om du skriver din egen mjukvarutermostat.
- Granskad svenska: Ställer in alternativet för åsidosättning av centralvärme på gatewayen. Vid åsidosättande av börvärdet (via en 'Set control set point'-åtgärd med ett värde annat än 0) aktiverar gatewayen automatiskt åsidosättandet av centralvärmen för att starta uppvärmningen. Denna tjänst kan sedan användas för att styra statusen för centralvärmens åsidosättning. För att återföra kontrollen av centralvärmen till termostaten, anropa 'Set control set point'-tjänsten med temperaturvärdet 0. Du behöver bara använda detta läge om du skriver din egen mjukvarutermostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12752. `component::opentherm_gw::services::set_central_heating_ovrd::fields::ch_override::description`
- Engelska: Whether to enable or disable the override.
- Befintlig svenska: Anger om du vill aktivera eller inaktivera åsidosättningen.
- Granskad svenska: Anger om du vill aktivera eller inaktivera åsidosättningen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12753. `component::opentherm_gw::services::set_central_heating_ovrd::fields::ch_override::name`
- Engelska: Central heating override
- Befintlig svenska: Åsidosättning av centralvärme
- Granskad svenska: Åsidosättning av centralvärme
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder imperativ som åtgärdsetikett.

### 12754. `component::opentherm_gw::services::set_central_heating_ovrd::fields::gateway_id::description`
- Engelska: The ID of the OpenTherm Gateway.
- Befintlig svenska: ID:t för OpenTherm-gatewayen.
- Granskad svenska: ID:t för OpenTherm-gatewayen.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12755. `component::opentherm_gw::services::set_central_heating_ovrd::fields::gateway_id::name`
- Engelska: Gateway ID
- Befintlig svenska: Gateway-ID
- Granskad svenska: Gateway-ID
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 12756. `component::opentherm_gw::services::set_central_heating_ovrd::name`
- Engelska: Set central heating override
- Befintlig svenska: Ställ in åsidosättning av centralvärme
- Granskad svenska: Ställ in åsidosättning av centralvärme
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 12757. `component::opentherm_gw::services::set_clock::description`
- Engelska: Sets the clock and day of the week on the connected thermostat.
- Befintlig svenska: Ställer in klockan och veckodagen på den anslutna termostaten.
- Granskad svenska: Ställer in klockan och veckodagen på den anslutna termostaten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## TMX och fortsatt status

TMX: 52991 poster (92 nya och 28 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `9f54ffd337c2d5decf5bcc8adf7fdf6bec020915b358e99b33ddec7394408a7b`.

Nästa position: **12758**. Core-granskningen fortsätter; omfattningen är inte färdig.
