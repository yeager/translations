# Radgranskning · nya nycklar 77 970–77 990

## 77970. `component::vesync::exceptions::auto_stop_not_supported::message`

- Källtext: Device does not support toggling automatic stop
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte automatisk avstängning.
- Motivering: ”Automatic stop” är VeSync-enhetens automatiska avstängningsfunktion.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77971. `component::vesync::exceptions::child_lock_not_supported::message`

- Källtext: Device does not support toggling child lock
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte barnlåset.
- Motivering: Återger switch-funktionen för att aktivera/inaktivera barnlåset.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77972. `component::vesync::exceptions::display_not_supported::message`

- Källtext: Device does not support toggling display
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte att displayen slås på eller av.
- Motivering: Syftar på enhetens display, som kan slås på eller av.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77973. `component::vesync::exceptions::drying_mode_not_supported::message`

- Källtext: Device does not support toggling drying mode
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte torkningsläget.
- Motivering: Behåller VeSyncs funktionsnamn för torkningsläget.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77974. `component::vesync::exceptions::entry_not_found::message`

- Källtext: No VeSync integration entry found
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Ingen VeSync-konfigurationspost hittades.
- Motivering: ”Entry” är en konfigurationspost i Home Assistant.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77975. `component::vesync::exceptions::entry_not_loaded::message`

- Källtext: The VeSync integration entry is not loaded
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: VeSync-konfigurationsposten har inte lästs in.
- Motivering: ”Entry” är en konfigurationspost i Home Assistant.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77976. `component::vesync::exceptions::invalid_mode::message`

- Källtext: Invalid mode {mode}. Available modes: {available_modes}
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Ogiltigt läge {mode}. Tillgängliga lägen: {available_modes}
- Motivering: Platshållarna {mode} och {available_modes} bevaras.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77977. `component::vesync::exceptions::light_detection_not_supported::message`

- Källtext: Device does not support toggling light detection
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte ljusavkänning.
- Motivering: Beskriver funktionen för att aktivera/inaktivera ljusavkänning.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77978. `component::vesync::exceptions::mute_not_supported::message`

- Källtext: Device does not support toggling mute
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte ljudavstängning.
- Motivering: ”Mute” är en ljudavstängningsfunktion.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77979. `component::vesync::exceptions::nightlight_not_supported::message`

- Källtext: Device does not support toggling nightlight
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte nattlampan.
- Motivering: ”Nightlight” återges konsekvent som nattlampa.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77980. `component::vesync::exceptions::oscillation_not_supported::message`

- Källtext: Device does not support oscillation
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte svängning.
- Motivering: Home Assistant-TM använder ”svängning” för oscillation.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77981. `component::vesync::exceptions::power_not_supported::message`

- Källtext: Device does not support toggling power
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Enheten stöder inte att strömmen slås på eller av.
- Motivering: Avser att slå på eller av enheten.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77982. `component::vesync::exceptions::update_failed::message`

- Källtext: Failed to update VeSync devices
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Det gick inte att uppdatera VeSync-enheterna.
- Motivering: Rakt felmeddelande med produktnamnet bevarat.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77983. `component::homeassistant::issues::config_entry_unique_id_collisions_removed::fix_flow::step::confirm::description`

- Källtext: Some config entries had the same unique ID as another config entry of the same integration. This is not supported, so only one config entry of each group was kept. The following config entries were removed:
{entries}

Check that the remaining config entry of each listed integration still works as expected, and reconfigure it or set it up again if it does not.

The removed config entries were backed up to `{backup_path}`. Set up the integration again if you need a removed config entry.

Select **Submit** below to confirm you have noted this.
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Vissa konfigurationsposter hade samma unika ID som en annan konfigurationspost för samma integration. Detta stöds inte, så endast en konfigurationspost i varje grupp behölls. Följande konfigurationsposter togs bort:
{entries}

Kontrollera att den kvarvarande konfigurationsposten för varje listad integration fortfarande fungerar som förväntat. Om den inte gör det, konfigurera om den eller lägg till den på nytt.

Säkerhetskopior av de borttagna konfigurationsposterna sparades i `{backup_path}`. Lägg till integrationen på nytt om du behöver en borttagen konfigurationspost.

Välj **Skicka** nedan för att bekräfta att du har läst detta.
- Motivering: Beskriver borttagning av dubblerade konfigurationsposter; strukturella radbrytningar, kod och platshållare bevaras.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77984. `component::homeassistant::issues::config_entry_unique_id_collisions_removed::fix_flow::step::confirm::title`

- Källtext: Config entries with duplicate unique IDs were removed
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Konfigurationsposter med dubbla unika ID:n togs bort
- Motivering: Refererar till titelnyckeln 77985; samma måltext används för referensen och ägaren.
- Källkontroll: referens till `component::homeassistant::issues::config_entry_unique_id_collisions_removed::title`; liveägare och mål matchar.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77985. `component::homeassistant::issues::config_entry_unique_id_collisions_removed::title`

- Källtext: Config entries with duplicate unique IDs were removed
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Konfigurationsposter med dubbla unika ID:n togs bort
- Motivering: Ägarnyckel för referensen vid 77984.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77986. `component::mqtt::issues::deprecated_device_tracker_state_topic::description`

- Källtext: The manually configured MQTT device tracker `{entity_id}` uses the deprecated option(s) {options}. Setting the location of a device tracker through a state topic is deprecated and will stop working in Home Assistant {breaks_in_ha_version}.

Publish the location as coordinates or as an `in_zones` list of zone entity IDs through `json_attributes_topic` instead. Then remove {options} from the YAML configuration and [reload](/config/tools/yaml) the manually configured MQTT items or restart Home Assistant to fix this issue.
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Den manuellt konfigurerade MQTT-enhetsspåraren `{entity_id}` använder de föråldrade alternativen {options}. Att ange en enhetsspårarens plats via ett tillståndsämne är föråldrat och slutar fungera i Home Assistant {breaks_in_ha_version}.

Publicera i stället platsen som koordinater eller som en lista `in_zones` med zonernas entitets-ID:n via `json_attributes_topic`. Ta sedan bort {options} från YAML-konfigurationen och [ladda om](/config/tools/yaml) de manuellt konfigurerade MQTT-objekten eller starta om Home Assistant för att åtgärda problemet.
- Motivering: State topic återges som tillståndsämne; YAML, konfigurationsalternativ, entity-ID:n och länk bevaras.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77987. `component::mqtt::issues::deprecated_device_tracker_state_topic::title`

- Källtext: MQTT device tracker uses a deprecated state topic
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: MQTT-enhetsspåraren använder ett föråldrat tillståndsämne
- Motivering: Kort titel för den manuella MQTT-enhetsspåraren.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77988. `component::telegram_bot::issues::deprecated_verify_ssl_default::description`

- Källtext: A Telegram bot action tried to download a file from {url}, but the SSL certificate of that server could not be verified.

The action does not set the **Verify SSL** option, so Home Assistant tried the download again without verifying the certificate. This fallback will be removed in a future release, and the action will then fail.

To resolve this, fix the SSL certificate of the server. Without verification, anyone who can intercept the connection can pretend to be the server, read the credentials set in the action and replace the file. If you accept that risk, for example for a server on your own network, set `verify_ssl: false` in the actions that download from it instead (under **URL options** in the UI). Then restart Home Assistant to clear this issue.
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: En åtgärd för Telegram-boten försökte ladda ned en fil från {url}, men serverns SSL-certifikat kunde inte verifieras.

Åtgärden anger inte alternativet **Verifiera SSL**, så Home Assistant försökte hämta filen igen utan att verifiera certifikatet. Den här reservlösningen tas bort i en framtida version, och åtgärden kommer då att misslyckas.

Lös problemet genom att åtgärda serverns SSL-certifikat. Utan verifiering kan den som avlyssnar anslutningen utge sig för att vara servern, läsa autentiseringsuppgifterna i åtgärden och ersätta filen. Om du accepterar den risken, till exempel för en server i ditt eget nätverk, anger du i stället `verify_ssl: false` i åtgärderna som hämtar filer från den (under **URL-alternativ** i gränssnittet). Starta sedan om Home Assistant så att problemet försvinner.
- Motivering: SSL-varningen återger säkerhetsriskerna, UI-termerna, kodvärdet och URL-platshållaren.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77989. `component::telegram_bot::issues::deprecated_verify_ssl_default::title`

- Källtext: Telegram bot action downloads from a server with an unverified SSL certificate
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Telegram-boten hämtar en fil från en server med ett overifierat SSL-certifikat
- Motivering: Kort titel som beskriver Telegram-botens åtgärd och certifikatproblemet.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.

## 77990. `component::openai_conversation::selector::service_tier::options::ultrafast`

- Källtext: Ultrafast
- Befintlig svenska: *(tom)*
- Föreslagen och sparad text: Ultrasnabb
- Motivering: Översätter tjänstenivån som ett kompakt svenskt alternativnamn.
- Källkontroll: matchar Home Assistant Core-källan.
- QA: platshållare=OK; plural=False; API `is_unverified=False`.
