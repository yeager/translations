# Home Assistant Core, batch 114: position 14318–14437

## Omfattning och kontroller

Granskade samtliga 120 Lokalise-positioner mot aktuell Core-källrevision `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 55 direkta källmatchningar, 7 referenser och 58 äldre poster utan aktiv källväg. Alla 58 poster utan aktiv källväg fanns i tidigare rapporter. Samtliga 62 aktiva strängar är nygranskade.

Alla 120 poster klarade platshållarkontrollen; tomma mål 0 och pluralposter 0. Samtliga sju referenser stämmer mot sina sju live-ägare. Två CEC-fältnamn ändrades och sparades; 60 aktiva texter behölls.

## Ändringar sparade i Lokalise

### `component::hdmi_cec::services::send_command::fields::att::name`
- Engelska: Att
- Före: Attribut
- Efter: Parametrar
- Motivering: Fältet innehåller en lista med valfria CEC-kommandoparametrar; Parametrar beskriver funktionen bättre än den allmänna termen Attribut.
- Sparad och återläst via Lokalise-API.

### `component::hdmi_cec::services::send_command::fields::raw::name`
- Engelska: Raw
- Före: Rådata
- Efter: Råkommando
- Motivering: Fältet innehåller ett helt CEC-kommando i rått format, inte godtyckliga rådata.
- Sparad och återläst via Lokalise-API.

## Granskade aktiva nycklar utan ändring

- `component::harmony::services::change_channel::description` — `Sends a change channel command to the Harmony Hub.` → `Skickar ett kommando för kanalbyte till Harmony Hub.`
- `component::harmony::services::change_channel::fields::channel::description` — `Channel number to change to.` → `Kanalnumret att byta till.`
- `component::harmony::services::change_channel::fields::channel::name` — `Channel` → `Kanal`
- `component::harmony::services::change_channel::name` — `Change channel` → `Byt kanal`
- `component::harmony::services::sync::description` — `Syncs the remote's configuration.` → `Synkroniserar fjärrkontrollens konfiguration.`
- `component::harmony::services::sync::name` — `Sync` → `Synkronisera`
- `component::hdmi_cec::services::power_on::description` — `Powers on all devices which support this function.` → `Slår på alla enheter som stöder denna funktion.`
- `component::hdmi_cec::services::power_on::name` — `Power on` → `Slå på`
- `component::hdmi_cec::services::select_device::description` — `Selects an HDMI device.` → `Väljer en HDMI-enhet.`
- `component::hdmi_cec::services::select_device::fields::device::description` — `Address of device to select. Can be an entity ID, physical address or alias from configuration.` → `Adress till den enhet som ska väljas. Kan vara ett entitets-ID, fysisk adress eller alias från konfigurationen.`
- `component::hdmi_cec::services::select_device::fields::device::name` — `Device` → `Enhet`
- `component::hdmi_cec::services::select_device::name` — `Select device` → `Välj enhet`
- `component::hdmi_cec::services::send_command::description` — `Sends CEC command into HDMI CEC capable adapter.` → `Skickar ett CEC-kommando till en HDMI CEC-kompatibel adapter.`
- `component::hdmi_cec::services::send_command::fields::att::description` — `Optional parameters.` → `Valfria parametrar.`
- `component::hdmi_cec::services::send_command::fields::cmd::description` — `Command itself. Could be decimal number or string with hexadecimal notation: "0x10".` → `Själva kommandot. Kan vara ett decimaltal eller en sträng med hexadecimal notation: "0x10".`
- `component::hdmi_cec::services::send_command::fields::cmd::name` — `Command` → `Kommando`
- `component::hdmi_cec::services::send_command::fields::dst::description` — `Destination for command. Could be decimal number or string with hexadecimal notation: "0x10".` → `Destination för kommandot. Kan vara ett decimaltal eller en sträng med hexadecimal notation: "0x10".`
- `component::hdmi_cec::services::send_command::fields::dst::name` — `Destination` → `Destination`
- `component::hdmi_cec::services::send_command::fields::raw::description` — `Raw CEC command in format "00:00:00:00" where first two digits are source and destination, second byte is command and optional other bytes are command parameters. If raw command specified, other params are ignored.` → `Rått CEC-kommando i formatet "00:00:00:00", där de två första siffrorna anger källa respektive destination. Den andra byten är kommandot och eventuella återstående byte är kommandoparametrar. Om ett rått kommando anges ignoreras övriga parametrar.`
- `component::hdmi_cec::services::send_command::fields::src::description` — `Source of command. Could be decimal number or string with hexadecimal notation: "0x10".` → `Kommandots källa. Kan vara ett decimaltal eller en sträng med hexadecimal notation: "0x10".`
- `component::hdmi_cec::services::send_command::fields::src::name` — `Source` → `Källa`
- `component::hdmi_cec::services::send_command::name` — `Send command` → `Skicka kommando`
- `component::hdmi_cec::services::standby::description` — `Places in standby all devices which support this function.` → `Sätter alla enheter som stöder denna funktion i vänteläge.`
- `component::hdmi_cec::services::standby::name` — `Standby` → `Viloläge`
- `component::hdmi_cec::services::update::description` — `Updates devices state from network.` → `Uppdaterar enheternas tillstånd från nätverket.`
- `component::hdmi_cec::services::update::name` — `Update` → `Uppdatera`
- `component::hdmi_cec::services::volume::description` — `Increases or decreases the system volume.` → `Ökar eller minskar systemets volym.`
- `component::hdmi_cec::services::volume::fields::down::description` — `Decreases the volume x levels.` → `Minskar volymen med x steg.`
- `component::hdmi_cec::services::volume::fields::down::name` — `Down` → `Ner`
- `component::hdmi_cec::services::volume::fields::mute::description` — `Mutes the audio system.` → `Tystar ljudsystemet.`
- `component::hdmi_cec::services::volume::fields::mute::name` — `Mute` → `Tysta`
- `component::hdmi_cec::services::volume::fields::up::description` — `Increases the volume x levels.` → `Ökar volymen med x steg.`
- `component::hdmi_cec::services::volume::fields::up::name` — `Up` → `Upp`
- `component::hdmi_cec::services::volume::name` — `Volume` → `Volym`
- `component::hive::services::boost_heating_off::description` — `Sets the boost mode OFF.` → `Stänger av boostläget.`
- `component::hive::services::boost_heating_off::fields::entity_id::description` — `The entity ID to turn boost off.` → `Entitets-ID:t vars boostläge ska stängas av.`
- `component::hive::services::boost_heating_off::fields::entity_id::name` — `Entity ID` → `Entitets-ID`
- `component::hive::services::boost_heating_off::name` — `Boost heating off` → `Stäng av boostläget`
- `component::hive::services::boost_heating_on::description` — `Sets the boost mode ON, defining the period of time and the desired target temperature for the boost.` → `Aktiverar boostläget och anger varaktighet och önskad måltemperatur.`
- `component::hive::services::boost_heating_on::fields::temperature::description` — `The target temperature for the boost period.` → `Måltemperatur för boostperioden.`
- `component::hive::services::boost_heating_on::fields::temperature::name` — `Temperature` → `Temperatur`
- `component::hive::services::boost_heating_on::fields::time_period::description` — `The time period for the boost.` → `Varaktigheten för boostperioden.`
- `component::hive::services::boost_heating_on::fields::time_period::name` — `Time period` → `Tidsperiod`
- `component::hive::services::boost_heating_on::name` — `Boost heating on` → `Aktivera boostläget`
- `component::hive::services::boost_hot_water::description` — `Sets the boost mode ON or OFF, defining the period of time for the boost.` → `Slår på eller av boostläget och anger boostperioden.`
- `component::hive::services::boost_hot_water::fields::entity_id::description` — `The entity ID to boost.` → `Entitets-ID:t vars boostläge ska aktiveras.`
- `component::hive::services::boost_hot_water::fields::entity_id::name` — `Entity ID` → `Entitets-ID`
- `component::hive::services::boost_hot_water::fields::on_off::description` — `Set the boost function on or off.` → `Slå på eller av boostfunktionen.`
- `component::hive::services::boost_hot_water::fields::on_off::name` — `Mode` → `Läge`
- `component::hive::services::boost_hot_water::fields::time_period::description` — `The time period for the boost.` → `Varaktigheten för boostperioden.`
- `component::hive::services::boost_hot_water::fields::time_period::name` — `Time period` → `Tidsperiod`
- `component::hive::services::boost_hot_water::name` — `Boost hotwater` → `Boostläge för varmvatten`
- `component::home_connect::services::change_setting::description` — `Changes a setting.` → `Ändrar en inställning.`
- `component::home_connect::services::change_setting::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`
- `component::home_connect::services::change_setting::fields::device_id::name` — `Device ID` → `Enhets-ID`
- `component::home_connect::services::change_setting::fields::key::description` — `Key of the setting.` → `Nyckel för inställningen.`
- `component::home_connect::services::change_setting::fields::key::name` — `Key` → `Nyckel`
- `component::home_connect::services::change_setting::fields::value::description` — `Value of the setting.` → `Inställningens värde.`
- `component::home_connect::services::change_setting::fields::value::name` — `Value` → `Värde`
- `component::home_connect::services::change_setting::name` — `Change setting` → `Ändra inställning`

## Äldre poster utan aktiv källväg

- Position 14318: `component::habitica::services::api_call::fields::path::name` — `Path` → `Sökväg`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14319: `component::habitica::services::api_call::name` — `API name` → `API-namn`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14356: `component::heos::services::sign_in::description` — `Signs in to a HEOS account.` → `Loggar in på ett HEOS-konto.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14357: `component::heos::services::sign_in::fields::password::description` — `The password of the HEOS account.` → `Lösenordet för HEOS-kontot.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14358: `component::heos::services::sign_in::fields::password::name` — `Password` → `Lösenord`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14359: `component::heos::services::sign_in::fields::username::description` — `The username or email of the HEOS account.` → `Användarnamn eller e-postadress för HEOS-kontot.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14360: `component::heos::services::sign_in::fields::username::name` — `Username` → `Användarnamn`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14361: `component::heos::services::sign_in::name` — `Sign in` → `Logga in`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14362: `component::heos::services::sign_out::description` — `Signs out of the HEOS account.` → `Loggar ut från HEOS-kontot.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14363: `component::heos::services::sign_out::name` — `Sign out` → `Logga ut`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14390: `component::home_connect::services::pause_program::description` — `Pauses the current running program.` → `Pausar det aktuella programmet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14391: `component::home_connect::services::pause_program::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14392: `component::home_connect::services::pause_program::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14393: `component::home_connect::services::pause_program::name` — `Pause program` → `Pausa programmet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14394: `component::home_connect::services::resume_program::description` — `Resumes a paused program.` → `Återupptar ett pausat program.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14395: `component::home_connect::services::resume_program::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14396: `component::home_connect::services::resume_program::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14397: `component::home_connect::services::resume_program::name` — `Resume program` → `Återuppta programmet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14398: `component::home_connect::services::select_program::description` — `Selects a program without starting it.` → `Väljer ett program utan att starta det.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14399: `component::home_connect::services::select_program::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14400: `component::home_connect::services::select_program::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14401: `component::home_connect::services::select_program::fields::key::description` — `Key of the option.` → `Nyckel för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14402: `component::home_connect::services::select_program::fields::key::name` — `Option key` → `Alternativnyckel`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14403: `component::home_connect::services::select_program::fields::program::description` — `Program to select.` → `Program att välja.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14404: `component::home_connect::services::select_program::fields::program::name` — `Program` → `Program`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14405: `component::home_connect::services::select_program::fields::unit::description` — `Unit for the option.` → `Enhet för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14406: `component::home_connect::services::select_program::fields::unit::name` — `Option unit` → `Alternativets enhet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14407: `component::home_connect::services::select_program::fields::value::description` — `Value of the option.` → `Värdet på alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14408: `component::home_connect::services::select_program::fields::value::name` — `Option value` → `Alternativvärde`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14409: `component::home_connect::services::select_program::name` — `Select program` → `Välj program`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14410: `component::home_connect::services::set_option_active::description` — `Sets an option for the active program.` → `Ställer in ett alternativ för det aktiva programmet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14411: `component::home_connect::services::set_option_active::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14412: `component::home_connect::services::set_option_active::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14413: `component::home_connect::services::set_option_active::fields::key::description` — `Key of the option.` → `Nyckel för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14414: `component::home_connect::services::set_option_active::fields::key::name` — `Key` → `Nyckel`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14415: `component::home_connect::services::set_option_active::fields::value::description` — `Value of the option.` → `Värdet på alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14416: `component::home_connect::services::set_option_active::fields::value::name` — `Value` → `Värde`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14417: `component::home_connect::services::set_option_active::name` — `Set active program option` → `Ställ in alternativ för det aktiva programmet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14418: `component::home_connect::services::set_option_selected::description` — `Sets options for the selected program.` → `Ställer in alternativ för det valda programmet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14419: `component::home_connect::services::set_option_selected::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14420: `component::home_connect::services::set_option_selected::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14421: `component::home_connect::services::set_option_selected::fields::key::description` — `Key of the option.` → `Nyckel för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14422: `component::home_connect::services::set_option_selected::fields::key::name` — `Option key` → `Alternativnyckel`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14423: `component::home_connect::services::set_option_selected::fields::value::description` — `Value of the option.` → `Värdet på alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14424: `component::home_connect::services::set_option_selected::fields::value::name` — `Option value` → `Alternativvärde`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14425: `component::home_connect::services::set_option_selected::name` — `Set selected program option` → `Ställ in alternativ för det valda programmet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14426: `component::home_connect::services::start_program::description` — `Selects a program and starts it.` → `Väljer ett program och startar det.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14427: `component::home_connect::services::start_program::fields::device_id::description` — `ID of the device.` → `Enhetens ID.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14428: `component::home_connect::services::start_program::fields::device_id::name` — `Device ID` → `Enhets-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14429: `component::home_connect::services::start_program::fields::key::description` — `Key of the option.` → `Nyckel för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14430: `component::home_connect::services::start_program::fields::key::name` — `Option key` → `Alternativnyckel`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14431: `component::home_connect::services::start_program::fields::program::description` — `Program to select.` → `Program att välja.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14432: `component::home_connect::services::start_program::fields::program::name` — `Program` → `Program`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14433: `component::home_connect::services::start_program::fields::unit::description` — `Unit for the option.` → `Enhet för alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14434: `component::home_connect::services::start_program::fields::unit::name` — `Option unit` → `Alternativets enhet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14435: `component::home_connect::services::start_program::fields::value::description` — `Value of the option.` → `Värdet på alternativet.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14436: `component::home_connect::services::start_program::fields::value::name` — `Option value` → `Alternativvärde`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.
- Position 14437: `component::home_connect::services::start_program::name` — `Start program` → `Starta programmet`. Tidigare rapporterad; ingen aktiv motsvarande leaf i Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`.

## Verktyg och terminologi

svlang gav 10,0/10 i naturlighet och inga skrivregelträffar. Hunspell-SV kompletterades med `Harmony`, `HEOS` och HEOS-kontoböjningar, `råkommando` med böjningar samt `boostperiod` och `boostfunktion` med böjningar. Källans literal `0x10` är avsiktligt kvar som kodvärde och inte inlagt i lexikonet. Hunspell-repo commit `58b716d`; alla 20 tester passerade.

## TMX och kvarstående hinder

Kanonisk TMX före append validerades med 54130 poster, SHA-256 `6b0f0c1cfef74c26a02088ebf958583a0b7806b660a52e07877de6942242cfb9`. TMX efter append och validering: 54223 poster, 93 nya och 27 uppdaterade/återverifierade; SHA-256 `de67eb85cfe6af6622269945499da9e7d329075b64459f872003ee6f0f0c545a`. Lokalise-API:t nekar `is_reviewed`-statusändringar med HTTP 403; textändringarna är sparade och API-lästa tillbaka.

Nästa position: **14438**. Core-granskningen fortsätter; omfattningen är inte färdig.
