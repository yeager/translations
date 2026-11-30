# Home Assistant Core, batch 115: position 14438–14557

## Omfattning och kontroller

Granskade samtliga 120 Lokalise-positioner mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 95 direkta källmatchningar, 19 referenser och 6 äldre poster utan aktiv källväg. Alla sex poster utan aktiv källväg fanns i tidigare rapporter. Av 114 aktiva strängar hade 104 inte granskats tidigare och 10 fanns i tidigare rapportspår.

Alla 120 poster klarade platshållarkontrollen; tomma mål 0 och pluralposter 0. Samtliga 19 referenser stämmer mot sina 13 live-ägare. Tolv ändringar sparades och API-lästes tillbaka; en HomeMatic-fältreferens uppdaterades även hos sin ägare.

## Ändringar sparade i Lokalise

### `component::homekit::services::unpair::description`
- Engelska: Forcefully removes all pairings from an accessory to allow re-pairing. Use this action if the accessory is no longer responsive and you want to avoid deleting and re-adding the entry. Room locations and accessory preferences will be lost.
- Före: Tar med tvång bort alla parkopplingar från ett tillbehör för att möjliggöra ny parkoppling. Använd åtgärden om tillbehöret inte längre svarar och du vill undvika att ta bort och lägga till posten igen. Rumstilldelningar och tillbehörsinställningar går förlorade.
- Efter: Tvingar bort alla befintliga parkopplingar från tillbehöret så att det kan parkopplas på nytt. Använd åtgärden om tillbehöret inte längre svarar och du vill undvika att ta bort och lägga till posten igen. Tillbehörets rum och inställningar går förlorade.
- Motivering: Byter ett onödigt svårkontrollerat sammansatt ord mot en kort och idiomatisk formulering.
- Sparad och återläst via Lokalise-API.

### `component::homematic::services::put_paramset::fields::paramset::description`
- Engelska: A paramset dictionary.
- Före: En ordbok med parameteruppsättningar.
- Efter: En uppslagstabell med parametervärden.
- Motivering: Dictionary syftar här på en datastruktur med värden, inte en språklig ordbok.
- Sparad och återläst via Lokalise-API.

### `component::homematic::services::set_device_value::fields::channel::description`
- Engelska: Channel for calling a keypress.
- Före: Kanal för anrop av en knapptryckning.
- Efter: Kanalen som knapptryckningen ska skickas till.
- Motivering: Gör tydligt vilken funktion kanalen har.
- Sparad och återläst via Lokalise-API.

### `component::homematicip_cloud::services::activate_eco_mode_with_period::name`
- Engelska: Activate eco more with period
- Före: Aktivera ekoläget under en angiven tidsperiod
- Efter: Aktivera ekoläget fram till en viss tidpunkt
- Motivering: Källans beskrivning säger att läget är aktivt fram till en angiven sluttid, inte under en varaktighet.
- Sparad och återläst via Lokalise-API.

### `component::homematicip_cloud::services::dump_hap_config::fields::config_output_file_prefix::description`
- Engelska: Name of the config file. The SGTIN of the HAP will always be appended.
- Före: Namn på konfigurationsfilen. HAP:ns SGTIN kommer alltid att läggas till i slutet.
- Efter: Namn på konfigurationsfilen. HAP:s SGTIN läggs alltid till i slutet.
- Motivering: Korrigerar genitivformen för initialförkortningen HAP.
- Sparad och återläst via Lokalise-API.

### `component::homematicip_cloud::services::reset_energy_counter::name`
- Engelska: Reset energy counter
- Före: Återställ energimätare
- Efter: Återställ energiräknaren
- Motivering: Åtgärden återställer räknaren, inte själva mätaren.
- Sparad och återläst via Lokalise-API.

### `component::homematicip_cloud::services::reset_energy_counter::fields::entity_id::description`
- Engelska: The ID of the measuring entity. Use 'all' keyword to reset all energy counters.
- Före: Entitets-ID:t för mätentiteten. Använd nyckelordet 'all' för att återställa alla energimätare.
- Efter: Entitets-ID:t för entiteten vars energiräknare ska återställas. Använd nyckelordet ”all” för att återställa samtliga energiräknare.
- Motivering: Gör entiteten begriplig utan en onaturlig termbildning och klargör vad som återställs.
- Sparad och återläst via Lokalise-API.

### `component::homematicip_cloud::services::set_active_climate_profile::fields::entity_id::description`
- Engelska: The ID of the climate entity. Use 'all' keyword to switch the profile for all entities.
- Före: Klimatentitetens ID. Använd nyckelordet "all" för att byta profil för alla entiteter.
- Efter: Klimatentitetens ID. Använd nyckelordet ”all” för att byta profil för alla entiteter.
- Motivering: Använder svenska citattecken runt det bokstavliga nyckelordet.
- Sparad och återläst via Lokalise-API.

### `component::huawei_lte::services::suspend_integration::description`
- Engelska: Suspends integration. Suspending logs the integration out from the router, and stops accessing it. Useful e.g. if accessing the router web interface from another source such as a web browser is temporarily required. Invoke the 'Resume integration' action to resume.
- Före: Pausar integrationen. När integrationen pausas loggas den ut från routern och slutar använda den. Det är användbart om åtkomst till routerns webbgränssnitt tillfälligt behövs från en annan källa, till exempel en webbläsare. Anropa åtgärden ”Återuppta integrationen” för att återuppta den.
- Efter: Pausar integrationen. Då loggas den ut från routern och Home Assistant slutar ansluta till den. Det är användbart om du tillfälligt behöver komma åt routerns webbgränssnitt från en annan källa, till exempel en webbläsare. Anropa åtgärden ”Återuppta integration” för att återuppta den.
- Motivering: Ersätter ett onödigt anglicismliknande verb med en tydlig svensk beskrivning av att åtkomsten till routern upphör.
- Sparad och återläst via Lokalise-API.

### `component::homematic::services::put_paramset::fields::rx_mode::name`
- Engelska: RX mode
- Före: RX-läge
- Efter: Mottagningsläge
- Motivering: Översätter den engelska förkortningen till en tydlig svensk etikett.
- Sparad och återläst via Lokalise-API.

### `component::homematic::services::put_paramset::fields::paramset_key::name`
- Engelska: Paramset key
- Före: Paramset-nyckel
- Efter: Nyckel för parameteruppsättning
- Motivering: Undviker en onödig blandning av svensk text och en intern term; formuleringen passar källans fältnamn.
- Sparad och återläst via Lokalise-API.

### `component::homematic::services::virtualkey::fields::channel::description`
- Engelska: Channel for calling a keypress.
- Före: Kanal för anrop av en knapptryckning.
- Efter: Kanalen som knapptryckningen ska skickas till.
- Motivering: Uppdaterar ägarsträngen så att den matchar den förbättrade motsvarande fälttexten och bevarar alla Lokalise-/källreferenser.
- Sparad och återläst via Lokalise-API.

## Granskade aktiva nycklar utan ändring

- `component::homekit::services::reload::description` — `Reloads HomeKit and re-processes the YAML-configuration.` → `Laddar om HomeKit och bearbetar YAML-konfigurationen på nytt.`
- `component::homekit::services::reload::name` — `Reload` → `Ladda om`
- `component::homekit::services::reset_accessory::description` — `Resets a HomeKit accessory.` → `Återställer ett HomeKit-tillbehör.`
- `component::homekit::services::reset_accessory::name` — `Reset accessory` → `Återställ tillbehör`
- `component::homekit::services::unpair::name` — `Unpair an accessory or bridge` → `Ta bort parkopplingen för ett tillbehör eller en brygga`
- `component::homematic::services::put_paramset::description` — `Manually changes a device’s paramset. Equivalent to putParamset-method from XML-RPC.` → `Ändrar manuellt en enhets parameteruppsättning. Motsvarar putParamset-metoden från XML-RPC.`
- `component::homematic::services::put_paramset::fields::address::description` — `Address of Homematic device.` → `Adress till Homematic-enhet.`
- `component::homematic::services::put_paramset::fields::address::name` — `Address` → `Adress`
- `component::homematic::services::put_paramset::fields::interface::description` — `The interface's name from the config.` → `Gränssnittets namn från konfigurationen.`
- `component::homematic::services::put_paramset::fields::interface::name` — `Interface` → `Gränssnitt`
- `component::homematic::services::put_paramset::fields::paramset::name` — `Paramset` → `Parameteruppsättning`
- `component::homematic::services::put_paramset::fields::paramset_key::description` — `The paramset_key argument to putParamset.` → `Argumentet paramset_key till putParamset.`
- `component::homematic::services::put_paramset::fields::rx_mode::description` — `The receive mode used.` → `Mottagningsläget som används.`
- `component::homematic::services::put_paramset::name` — `Put paramset` → `Ange parameteruppsättning`
- `component::homematic::services::reconnect::description` — `Reconnects to all Homematic hubs.` → `Återansluter till alla Homematic-hubbar.`
- `component::homematic::services::reconnect::name` — `Reconnect` → `Återanslut`
- `component::homematic::services::set_device_value::description` — `Controls a device manually. Equivalent to setValue-method from XML-RPC.` → `Styr en enhet manuellt. Motsvarar setValue-metoden från XML-RPC.`
- `component::homematic::services::set_device_value::fields::address::description` — `Address of Homematic device or BidCoS-RF for virtual remote.` → `Adress till Homematic-enheten eller BidCoS-RF för den virtuella fjärrkontrollen.`
- `component::homematic::services::set_device_value::fields::address::name` — `Address` → `Adress`
- `component::homematic::services::set_device_value::fields::channel::name` — `Channel` → `Kanal`
- `component::homematic::services::set_device_value::fields::interface::description` — `Set an interface value.` → `Ställ in ett gränssnittsvärde.`
- `component::homematic::services::set_device_value::fields::interface::name` — `Interface` → `Gränssnitt`
- `component::homematic::services::set_device_value::fields::param::description` — `Event to send i.e. PRESS_LONG, PRESS_SHORT.` → `Händelse att skicka, t.ex. PRESS_LONG, PRESS_SHORT.`
- `component::homematic::services::set_device_value::fields::param::name` — `Param` → `Parameter`
- `component::homematic::services::set_device_value::fields::value::description` — `New value.` → `Nytt värde.`
- `component::homematic::services::set_device_value::fields::value::name` — `Value` → `Värde`
- `component::homematic::services::set_device_value::fields::value_type::description` — `Type for new value.` → `Typ av nytt värde.`
- `component::homematic::services::set_device_value::fields::value_type::name` — `Value type` → `Värdetyp`
- `component::homematic::services::set_device_value::name` — `Set device value` → `Ställ in enhetens värde`
- `component::homematic::services::set_install_mode::description` — `Sets a RPC XML interface into installation mode.` → `Ställer in ett XML-RPC-gränssnitt i installationsläge.`
- `component::homematic::services::set_install_mode::fields::address::description` — `Address of Homematic device or BidCoS-RF to learn.` → `Adress till den Homematic-enhet eller BidCoS-RF som ska läras in.`
- `component::homematic::services::set_install_mode::fields::address::name` — `Address` → `Adress`
- `component::homematic::services::set_install_mode::fields::interface::description` — `The interface to set into install mode.` → `Det gränssnitt som ska ställas in i installationsläge.`
- `component::homematic::services::set_install_mode::fields::interface::name` — `Interface` → `Gränssnitt`
- `component::homematic::services::set_install_mode::fields::mode::description` — `1= Normal mode / 2= Remove existing old links.` → `1 = normalt läge / 2 = ta bort befintliga länkar.`
- `component::homematic::services::set_install_mode::fields::mode::name` — `Mode` → `Läge`
- `component::homematic::services::set_install_mode::fields::time::description` — `Time to run in install mode.` → `Hur länge installationsläget ska vara aktivt.`
- `component::homematic::services::set_install_mode::fields::time::name` — `Time` → `Tid`
- `component::homematic::services::set_install_mode::name` — `Set install mode` → `Ställ in installationsläge`
- `component::homematic::services::set_variable_value::description` — `Sets the value of a system variable.` → `Ställer in värdet på en systemvariabel.`
- `component::homematic::services::set_variable_value::fields::entity_id::description` — `Name(s) of Homematic central to set value.` → `Namn på den eller de Homematic-centraler där värdet ska ställas in.`
- `component::homematic::services::set_variable_value::fields::entity_id::name` — `Entity` → `Entitet`
- `component::homematic::services::set_variable_value::fields::name::description` — `Name of the variable to set.` → `Namn på variabeln som ska ställas in.`
- `component::homematic::services::set_variable_value::fields::name::name` — `Name` → `Namn`
- `component::homematic::services::set_variable_value::fields::value::description` — `New value.` → `Nytt värde.`
- `component::homematic::services::set_variable_value::fields::value::name` — `Value` → `Värde`
- `component::homematic::services::set_variable_value::name` — `Set variable value` → `Ställ in variabelvärde`
- `component::homematic::services::virtualkey::description` — `Simulates a keypress (or other valid action) on CCU/Homegear with virtual or device keys.` → `Simulerar en knapptryckning (eller annan giltig åtgärd) på CCU/Homegear med virtuella knappar eller enhetsknappar.`
- `component::homematic::services::virtualkey::fields::address::description` — `Address of Homematic device or BidCoS-RF for virtual remote.` → `Adress till Homematic-enheten eller BidCoS-RF för den virtuella fjärrkontrollen.`
- `component::homematic::services::virtualkey::fields::address::name` — `Address` → `Adress`
- `component::homematic::services::virtualkey::fields::channel::name` — `Channel` → `Kanal`
- `component::homematic::services::virtualkey::fields::interface::description` — `Set an interface value.` → `Ställ in ett gränssnittsvärde.`
- `component::homematic::services::virtualkey::fields::interface::name` — `Interface` → `Gränssnitt`
- `component::homematic::services::virtualkey::fields::param::description` — `Event to send i.e. PRESS_LONG, PRESS_SHORT.` → `Händelse att skicka, t.ex. PRESS_LONG, PRESS_SHORT.`
- `component::homematic::services::virtualkey::fields::param::name` — `Param` → `Parameter`
- `component::homematic::services::virtualkey::name` — `Virtual key` → `Virtuell knapp`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::description` — `Activates the eco mode for a specified duration.` → `Aktiverar ekoläget under en angiven tidsperiod.`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::fields::accesspoint_id::description` — `The ID of the Homematic IP access point.` → `ID:t för Homematic IP-accesspunkten.`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::fields::accesspoint_id::name` — `Access point ID` → `Accesspunkts-ID`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::fields::duration::description` — `The duration of eco mode in minutes.` → `Varaktigheten för ekoläget i minuter.`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::fields::duration::name` — `Duration` → `Varaktighet`
- `component::homematicip_cloud::services::activate_eco_mode_with_duration::name` — `Activate eco mode with duration` → `Aktivera ekoläge under en tidsperiod`
- `component::homematicip_cloud::services::activate_eco_mode_with_period::description` — `Activates the eco mode until a given time.` → `Aktiverar ekoläget fram till en viss tidpunkt.`
- `component::homematicip_cloud::services::activate_eco_mode_with_period::fields::accesspoint_id::description` — `The ID of the Homematic IP access point.` → `ID:t för Homematic IP-accesspunkten.`
- `component::homematicip_cloud::services::activate_eco_mode_with_period::fields::accesspoint_id::name` — `Access point ID` → `Accesspunkts-ID`
- `component::homematicip_cloud::services::activate_eco_mode_with_period::fields::endtime::description` — `The time when the eco mode should automatically be disabled.` → `Tiden då ekoläget automatiskt ska inaktiveras.`
- `component::homematicip_cloud::services::activate_eco_mode_with_period::fields::endtime::name` — `Endtime` → `Sluttid`
- `component::homematicip_cloud::services::activate_vacation::description` — `Activates the vacation mode until a given time.` → `Aktiverar semesterläget fram till en viss tidpunkt.`
- `component::homematicip_cloud::services::activate_vacation::fields::accesspoint_id::description` — `The ID of the Homematic IP access point.` → `ID:t för Homematic IP-accesspunkten.`
- `component::homematicip_cloud::services::activate_vacation::fields::accesspoint_id::name` — `Access point ID` → `Accesspunkts-ID`
- `component::homematicip_cloud::services::activate_vacation::fields::endtime::description` — `The time when the vacation mode should automatically be disabled.` → `Tiden då semesterläget automatiskt ska inaktiveras.`
- `component::homematicip_cloud::services::activate_vacation::fields::endtime::name` — `Endtime` → `Sluttid`
- `component::homematicip_cloud::services::activate_vacation::fields::temperature::description` — `The set temperature during the vacation mode.` → `Inställd temperatur under semesterläget.`
- `component::homematicip_cloud::services::activate_vacation::fields::temperature::name` — `Temperature` → `Temperatur`
- `component::homematicip_cloud::services::activate_vacation::name` — `Activate vacation` → `Aktivera semesterläget`
- `component::homematicip_cloud::services::deactivate_eco_mode::description` — `Deactivates the eco mode immediately.` → `Inaktiverar ekoläget omedelbart.`
- `component::homematicip_cloud::services::deactivate_eco_mode::fields::accesspoint_id::description` — `The ID of the Homematic IP access point.` → `ID:t för Homematic IP-accesspunkten.`
- `component::homematicip_cloud::services::deactivate_eco_mode::fields::accesspoint_id::name` — `Access point ID` → `Accesspunkts-ID`
- `component::homematicip_cloud::services::deactivate_eco_mode::name` — `Deactivate eco mode` → `Inaktivera ekoläget`
- `component::homematicip_cloud::services::deactivate_vacation::description` — `Deactivates the vacation mode immediately.` → `Inaktiverar semesterläget omedelbart.`
- `component::homematicip_cloud::services::deactivate_vacation::fields::accesspoint_id::description` — `The ID of the Homematic IP access point.` → `ID:t för Homematic IP-accesspunkten.`
- `component::homematicip_cloud::services::deactivate_vacation::fields::accesspoint_id::name` — `Access point ID` → `Accesspunkts-ID`
- `component::homematicip_cloud::services::deactivate_vacation::name` — `Deactivate vacation` → `Inaktivera semesterläget`
- `component::homematicip_cloud::services::dump_hap_config::description` — `Dumps the configuration of the Homematic IP access point(s).` → `Exporterar konfigurationen för Homematic IP-accesspunkterna.`
- `component::homematicip_cloud::services::dump_hap_config::fields::anonymize::description` — `Should the configuration be anonymized?` → `Ska konfigurationen anonymiseras?`
- `component::homematicip_cloud::services::dump_hap_config::fields::anonymize::name` — `Anonymize` → `Anonymisera`
- `component::homematicip_cloud::services::dump_hap_config::fields::config_output_file_prefix::name` — `Config output file prefix` → `Konfigurationsfilens prefix`
- `component::homematicip_cloud::services::dump_hap_config::fields::config_output_path::description` — `Path where to store the config. Default is 'Your Home Assistant config directory'.` → `Sökväg där konfigurationen ska sparas. Standardvärdet är Home Assistant-konfigurationskatalogen.`
- `component::homematicip_cloud::services::dump_hap_config::fields::config_output_path::name` — `Config output path` → `Konfigurationsfilens sökväg`
- `component::homematicip_cloud::services::dump_hap_config::name` — `Dump HAP config` → `Exportera HAP-konfiguration`
- `component::homematicip_cloud::services::reset_energy_counter::description` — `Resets the energy counter of a measuring entity.` → `Återställer energimätaren för en entitet.`
- `component::homematicip_cloud::services::reset_energy_counter::fields::entity_id::name` — `Entity` → `Entitet`
- `component::homematicip_cloud::services::set_active_climate_profile::description` — `Sets the active climate profile index.` → `Ställer in den aktiva klimatprofilens index.`
- `component::homematicip_cloud::services::set_active_climate_profile::fields::climate_profile_index::description` — `The index of the climate profile.` → `Index för klimatprofilen.`
- `component::homematicip_cloud::services::set_active_climate_profile::fields::climate_profile_index::name` — `Climate profile index` → `Klimatprofilsindex`
- `component::homematicip_cloud::services::set_active_climate_profile::fields::entity_id::name` — `Entity` → `Entitet`
- `component::homematicip_cloud::services::set_active_climate_profile::name` — `Set active climate profile` → `Ställ in aktiv klimatprofil`
- `component::huawei_lte::services::resume_integration::description` — `Resumes suspended integration.` → `Återupptar den pausade integrationen.`
- `component::huawei_lte::services::resume_integration::fields::url::description` — `URL of router to resume integration for; optional when only one is configured.` → `URL till routern vars integration ska återupptas. Värdet är valfritt när endast en router är konfigurerad.`
- `component::huawei_lte::services::resume_integration::fields::url::name` — `URL` → `URL`
- `component::huawei_lte::services::resume_integration::name` — `Resume integration` → `Återuppta integration`
- `component::huawei_lte::services::suspend_integration::fields::url::description` — `URL of router to suspend integration for; optional when only one is configured.` → `URL till routern vars integration ska pausas. Värdet är valfritt när endast en router är konfigurerad.`

## Äldre poster utan aktiv källväg

- Position 14546: `component::html5::services::dismiss::description` — `Dismisses an HTML5 notification.` → `Avfärdar en HTML5-avisering.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14547: `component::html5::services::dismiss::fields::data::description` — `Extended information of notification. Supports tag.` → `Utökad information om aviseringen. Stöder tagg.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14548: `component::html5::services::dismiss::fields::data::name` — `Data` → `Data`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14549: `component::html5::services::dismiss::fields::target::description` — `An array of targets.` → `En matris med mål.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14550: `component::html5::services::dismiss::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14551: `component::html5::services::dismiss::name` — `Dismiss` → `Avfärda`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Verktyg och terminologi

svlang gav 10,0/10 i naturlighet och inga skrivregelträffar. Hunspell-SV kompletterades med HAP/SGTIN, HAP-konfiguration, BidCoS-RF, CCU, Homegear, XML-RPC och klimatprofilsindex. API-metoder och enumvärden som `putParamset`, `setValue`, `LONG` och `SHORT` lämnades som kodidentifierare. Hunspell-repo commit `c27b67b`; alla 20 tester passerade.

## TMX och kvarstående hinder

Kanonisk TMX före append hade 54223 poster och SHA-256 `de67eb85cfe6af6622269945499da9e7d329075b64459f872003ee6f0f0c545a`. TMX efter append och validering: 54314 poster, 91 nya och 29 uppdaterade/återverifierade; SHA-256 `6ad2b38c0ef31b19c7af8f43d0e25df4d78469a1e6d47ba0a476f37670b6db5a`. Lokalise-API:t nekar `is_reviewed`-statusändringar med HTTP 403; textändringarna är sparade och API-lästa tillbaka.

Nästa position: **14558**. Core-granskningen fortsätter; omfattningen är inte färdig.
