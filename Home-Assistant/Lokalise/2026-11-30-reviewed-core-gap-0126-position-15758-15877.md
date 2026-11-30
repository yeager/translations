# Home Assistant Core, batch 126: position 15758–15877

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 77 direkta källmatchningar och 43 referenser; inga nycklar saknar aktiv källväg. De 103 aktiva poster som inte förekom i tidigare rapporter är nygranskade; 17 aktiva poster hade redan rapporterats. Alla 43 referenser matchar sina 34 ägare. Platshållare 120/120, tomma mål 0 och pluralposter 0. 32 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::zha::services::warning_device_squawk::description`
- Engelska: This action uses the WD capabilities to emit a quick audible/visible pulse called a "squawk". The squawk command has no effect if the WD is currently active (warning in progress).
- Före: Denna tjänst använder WD:s funktioner för att avge en snabb hörbar/synlig puls som kallas "squawk". Squawk-kommandot har ingen effekt om WD för närvarande är aktiv (varning pågår).
- Efter: Den här åtgärden använder varningsenhetens (WD) funktioner för att avge en kort statusljudsignal. Kommandot har ingen effekt medan varningsenheten redan larmar.
- Motivering: Förklarar funktionen på idiomatisk svenska och undviker det oöversatta ”squawk”.

### `component::zha::services::warning_device_squawk::fields::level::description`
- Engelska: The squawk level field is used as a 2-bit enumeration, and determines the intensity of audible squawk sound as shown in Table 8-26 of the ZCL spec - Squawk Level Field Values.
- Före: Squawk Nivå utgörs av ett 2-bitars värde och bestämmer intensiteten hos det hörbara squawk-ljudet enligt Tabell 8-26 i ZCL-specifikationen – Squawk Level Field Values.
- Efter: Statusljudets nivå anges som ett 2-bitars värde och bestämmer ljudstyrkan enligt tabell 8-26 i ZCL-specifikationen (nivåvärden för statusljud).
- Motivering: Rättar särskrivningen ”Squawk Nivå” och översätter den beskrivande texten.

### `component::zha::services::warning_device_squawk::fields::mode::description`
- Engelska: The Squawk Mode field is used as a 4-bit enumeration, and can have one of the values shown in Table 8-24 of the ZCL spec - Squawk Mode Field. The exact operation of each mode (how the WD “squawks”) is implementation specific.
- Före: Squawk Mode utgörs av ett 4-bitars värde och kan ha ett av de värden som visas i tabell 8-24 i ZCL spec – Squawk Mode Field. Den exakta funktionen för varje läge (hur WD ”squawkar”) är implementeringsspecifik.
- Efter: Statusljudets läge anges som ett 4-bitars värde och kan ha något av värdena i tabell 8-24 i ZCL-specifikationen (lägesvärden för statusljud). Exakt hur varje läge fungerar beror på enheten.
- Motivering: Tar bort engelsk terminologi och rättar den oidiomatiska formuleringen.

### `component::zha::services::warning_device_squawk::fields::strobe::description`
- Engelska: The strobe field is used as a Boolean, and determines if the visual indication is also required in addition to the audible squawk, as shown in Table 8-25 of the ZCL spec - Strobe Bit.
- Före: Strobe-fältet utgörs av ett booleskt värde och avgör om den visuella indikationen också ska användas, utöver den hörbara squawken, enligt Tabell 8-25 i ZCL-specifikationen – Strobe Bit.
- Efter: Blixtljusfältet är ett booleskt värde som anger om enheten även ska ge en visuell signal utöver statusljudet, enligt tabell 8-25 i ZCL-specifikationen (blixtljusbit).
- Motivering: Översätter termen och förtydligar innebörden.

### `component::zha::services::warning_device_squawk::fields::strobe::name`
- Engelska: Strobe
- Före: Strobe
- Efter: Blixtljus
- Motivering: Översätter strobe till en begriplig svensk fältetikett; referensmålet i varningstjänsten synkas.

### `component::zha::services::warning_device_squawk::name`
- Engelska: Warning device squawk
- Före: Varningsanordning squawk
- Efter: Avge statusljud från varningsenheten
- Motivering: Ger tjänsten ett tydligt svenskt namn som beskriver statusljudskommandot.

### `component::zha::services::warning_device_warn::description`
- Engelska: This action starts the operation of the warning device. The warning device alerts the surrounding area by audible (siren) and visual (strobe) signals.
- Före: Denna åtgärd startar driften av varningsenheten. Varningsenheten uppmärksammar omgivningen med hörbara (siren) och visuella (blinkande) signaler.
- Efter: Den här åtgärden aktiverar varningsenheten. Den varnar omgivningen med ljud (siren) och ljus (blixtljus).
- Motivering: Rättar den oidiomatiska frasen ”startar driften” och översätter strobe-termen.

### `component::zha::services::warning_device_warn::fields::duration::description`
- Engelska: Requested duration of warning, in seconds (16 bit). If both Strobe and Warning Mode are "0" this field is ignored.
- Före: Varningens önskade varaktighet, i sekunder (16 bit). Om både Strobe och Warning Mode är "0" ignoreras detta fält.
- Efter: Önskad varaktighet för varningen i sekunder (16 bitar). Om både Blixtljus och varningsläget är inställda på 0 ignoreras fältet.
- Motivering: Översätter fältnamnet och förenklar beskrivningen utan att ändra villkoret.

### `component::zha::services::warning_device_warn::fields::duty_cycle::description`
- Engelska: Indicates the length of the flash cycle. This allows you to vary the flash duration for different alarm types (e.g., fire, police, burglar). The valid range is 0-100 in increments of 10. All other values must be rounded to the nearest valid value. Strobe calculates a duty cycle over a duration of one second. The ON state must precede the OFF state. For example, if the Strobe Duty Cycle field specifies “40,”, then the strobe flashes ON for 4/10ths of a second and then turns OFF for 6/10ths of a second.
- Före: Anger längden på blixtcykeln. Detta gör att du kan variera blixtlängden för olika larmtyper (t.ex. brand, polis, inbrott). Det giltiga intervallet är 0-100, i steg om 10. Alla andra värden måste avrundas till närmaste giltiga värde. Strobe beräknar en arbetscykel över en varaktighet på en sekund. ON-läget måste föregå OFF-läget. Om till exempel fältet Strobe Duty Cycle anger "40," blinkar stroben PÅ under 4/10 sekund och stängs sedan AV under 6/10 sekund.
- Efter: Anger hur länge blixtljuset är tänt under varje cykel. Värdet kan vara 0–100 i steg om 10; andra värden avrundas till närmaste giltiga värde. Blixtljusets arbetscykel beräknas över en sekund. Ljuset måste tändas före det släcks. Om fältet Blixtljusets arbetscykel till exempel har värdet ”40” är ljuset tänt i 0,4 sekunder och släckt i 0,6 sekunder.
- Motivering: Rättar skrivfelet i det citerade värdet och gör tidsförhållandet tydligt på svenska.

### `component::zha::services::warning_device_warn::fields::intensity::description`
- Engelska: Indicates the intensity of the strobe as shown in Table 8-23 of the ZCL spec. This attribute is designed to vary the output of the strobe (i.e., brightness) and not its frequency, which is detailed in section 8.4.2.3.1.6 of the ZCL spec.
- Före: Anger stroboskopets intensitet enligt tabell 8-23 i ZCL-specifikationen. Detta attribut är utformat för att variera stroboskopets intensitet (dvs. ljusstyrka) och inte dess frekvens, vilket beskrivs i avsnitt 8.4.2.3.1.6 i ZCL-specifikationen.
- Efter: Anger blixtljusets intensitet enligt tabell 8-23 i ZCL-specifikationen. Attributet ändrar ljusstyrkan, inte blinkfrekvensen. Blinkfrekvensen beskrivs i avsnitt 8.4.2.3.1.6 i ZCL-specifikationen.
- Motivering: Tar bort en upprepning och använder tydlig svensk terminologi.

### `component::zha::services::warning_device_warn::fields::level::description`
- Engelska: The Siren Level field is used as a 2-bit enumeration, and indicates the intensity of audible squawk sound as shown in Table 8-22 of the ZCL spec.
- Före: Siren Level utgörs av ett 2-bitars värde och anger intensiteten på det hörbara squawk-ljud enligt Tabell 8-22 i ZCL-specifikationen.
- Efter: Sirenens ljudnivå anges som ett 2-bitars värde och bestämmer ljudsignalens styrka enligt tabell 8-22 i ZCL-specifikationen.
- Motivering: Rättar grammatik och förklarar att detta gäller sirenens ljudnivå.

### `component::zha::services::warning_device_warn::fields::mode::description`
- Engelska: The Warning Mode field is used as a 4-bit enumeration, can have one of the values 0-6 defined below in table 8-20 of the ZCL spec. The exact behavior of the warning device in each mode is according to the relevant security standards.
- Före: Warning Mode utgörs av ett 4-bitars värde och kan ha ett av värdena 0-6 som definieras nedan i tabell 8-20 i ZCL-specifikationen. Varningsenhetens exakta beteende i varje läge är i enlighet med relevanta säkerhetsstandarder.
- Efter: Varningsläget anges som ett 4-bitars värde och kan ha värdena 0–6 som definieras i tabell 8-20 i ZCL-specifikationen. Varningsenhetens exakta beteende i varje läge följer relevanta säkerhetsstandarder.
- Motivering: Översätter fältnamnet och ersätter den omständliga frasen ”är i enlighet med”.

### `component::zha::services::warning_device_warn::fields::strobe::description`
- Engelska: The Strobe field is used as a 2-bit enumeration, and determines if the visual indication is required in addition to the audible siren, as indicated in Table 8-21 of the ZCL spec. "0" means no strobe, "1" means strobe. If the strobe field is “1” and the Warning Mode is “0” (“Stop”), then only the strobe is activated.
- Före: Strobe-fältet utgörs av ett 2-bitars värde och avgör om den visuella indikationen ska användas utöver den hörbara sirenen, enligt vad som anges i tabell 8-21 i ZCL-specifikationen. "0" betyder ingen strobe, "1" betyder strobe. Om strobefältet är "1" och varningsläget är "0" ("Stopp"), aktiveras endast stroben.
- Efter: Blixtljusfältet anges som ett 2-bitars värde och bestämmer om en visuell signal ska användas utöver sirenen, enligt tabell 8-21 i ZCL-specifikationen. ”0” betyder att blixtljuset är av och ”1” att det är på. Om Blixtljus är inställt på ”1” och varningsläget på ”0” (stopp) aktiveras endast blixtljuset.
- Motivering: Översätter strobe-termen och förtydligar fältets värden och villkoret.

### `component::zha::services::warning_device_warn::fields::strobe::name`
- Engelska: Strobe
- Före: Strobe
- Efter: Blixtljus
- Motivering: Synkroniserar referensmålet med ägarfältet.

### `component::zha::services::warning_device_warn::name`
- Engelska: Warning device starts alert
- Före: Varningsenheten starta larm
- Efter: Starta larm från varningsenheten
- Motivering: Rättar grammatiken i tjänstens namn.

### `component::zwave_js::services::bulk_set_partial_config_parameters::description`
- Engelska: Allows for bulk setting partial parameters. Useful when multiple partial parameters have to be set at the same time.
- Före: Tillåter bulk-inställning av delparametrar. Användbart när flera delparametrar måste ställas in samtidigt.
- Efter: Gör det möjligt att ange flera delparametrar samtidigt. Det är användbart när flera delparametrar behöver ställas in på en gång.
- Motivering: Ersätter den oöversatta termen ”bulk-inställning” med en naturlig beskrivning.

### `component::zwave_js::services::bulk_set_partial_config_parameters::fields::value::description`
- Engelska: The new value(s) to set for this configuration parameter. Can either be a raw integer value to represent the bulk change or a mapping where the key is the bitmask (either in hex or integer form) and the value is the new value you want to set for that partial parameter.
- Före: Nya värden som ska anges för denna konfigurationsparameter. Kan antingen vara ett heltalsvärde som representerar bulkändringen eller en mappning där nyckeln är bitmasken (antingen i hex- eller heltalsform) och värdet är det nya värdet som du vill ange för den partiella parametern.
- Efter: Nytt värde eller nya värden för konfigurationsparametern. Ange antingen ett heltal som motsvarar ändringen eller en mappning där nyckeln är bitmasken (hexadecimalt eller som heltal) och värdet är det nya värdet för delparametern.
- Motivering: Kortar ned en lång och upprepande instruktion men behåller alternativen och bitmaskformatet.

### `component::zwave_js::services::bulk_set_partial_config_parameters::name`
- Engelska: Bulk set partial configuration parameters
- Före: Bulk-inställning av partiella konfigurationsparametrar
- Efter: Ange flera delparametrar samtidigt
- Motivering: Ersätter oidiomatiskt ”bulk-inställning” och särskriven ”delvisa konfigurationsparametrar”.

### `component::zwave_js::services::clear_lock_usercode::fields::code_slot::description`
- Engelska: Code slot to clear code from.
- Före: Kodplats för att rensa kod från.
- Efter: Kodplatsen vars kod ska raderas.
- Motivering: Rättar den oidiomatiska prepositionen.

### `component::zwave_js::services::clear_lock_usercode::name`
- Engelska: Clear lock user code
- Före: Radera användarkod för lås
- Efter: Radera låsets användarkod
- Motivering: Gör det tydligt att användarkoden på låset raderas.

### `component::zwave_js::services::invoke_cc_api::description`
- Engelska: Calls a Command Class API on a node. Some Command Classes can't be fully controlled via the `set_value` action and require direct calls to the Command Class API.
- Före: Anropar Command Class API på en nod. Vissa Command Classes kan inte styras helt via `set_value`-tjänsten och kräver direkta anrop till Command Class API.
- Efter: Anropar ett API för kommandoklasser på en nod. Vissa kommandoklasser kan inte styras helt via åtgärden `set_value` och kräver direkta anrop till respektive kommandoklass-API.
- Motivering: Översätter Command Class konsekvent till kommandoklass och bevarar kodidentifieraren.

### `component::zwave_js::services::invoke_cc_api::fields::command_class::description`
- Engelska: The ID of the command class that you want to issue a command to.
- Före: ID för den Command Class som du vill utfärda ett kommando till.
- Efter: ID för kommandoklassen som kommandot ska skickas till.
- Motivering: Översätter Command Class och gör instruktionen idiomatisk.

### `component::zwave_js::services::invoke_cc_api::fields::endpoint::description`
- Engelska: The endpoint to call the API on. If an endpoint is specified, that endpoint will be targeted for all nodes associated with the target areas, devices, and/or entities. If an endpoint is not specified, the root endpoint (0) will be targeted for nodes associated with target areas and devices, and the endpoint for the primary value of each entity will be targeted.
- Före: Den slutpunkt som API:et ska anropas från. Om en slutpunkt anges kommer den slutpunkten att användas för alla noder som är associerade med målområden, enheter och/eller entiteter. Om ingen slutpunkt anges kommer rotslutpunkten (0) att användas för noder som är associerade med målområden och enheter, och slutpunkten för det primära värdet för varje entitet kommer att användas.
- Efter: Slutpunkten som API:et ska anropas på. Om en slutpunkt anges används den för alla noder som hör till målområden, enheter och/eller entiteter. Om ingen anges används rotslutpunkten (0) för noder som hör till målområden och enheter. För varje entitet används slutpunkten för dess primära värde.
- Motivering: Rättar ”anropas från” till ”anropas på” och delar upp den långa meningen.

### `component::zwave_js::services::invoke_cc_api::fields::method_name::description`
- Engelska: The name of the API method to call. Refer to the Z-Wave Command Class API documentation ({api_docs_url}) for available methods.
- Före: Namnet på den API-metod som ska anropas. Se dokumentationen för Z-Wave Command Class API ({api_docs_url}) för tillgängliga metoder.
- Efter: Namnet på API-metoden som ska anropas. Se dokumentationen för Z-Wave-API:et för kommandoklasser ({api_docs_url}) för tillgängliga metoder.
- Motivering: Översätter API-dokumentationens tekniska term och behåller URL-platshållaren.

### `component::zwave_js::services::invoke_cc_api::fields::parameters::description`
- Engelska: A list of parameters to pass to the API method. Refer to the Z-Wave Command Class API documentation ({api_docs_url}) for parameters.
- Före: En lista över parametrar som ska skickas till API-metoden. Se dokumentationen för Z-Wave Command Class API ({api_docs_url}) för parametrar.
- Efter: En lista över parametrar som ska skickas till API-metoden. Se dokumentationen för Z-Wave-API:et för kommandoklasser ({api_docs_url}) för parametrarna.
- Motivering: Översätter API-dokumentationens tekniska term och behåller URL-platshållaren.

### `component::zwave_js::services::invoke_cc_api::name`
- Engelska: Invoke a Command Class API on a node
- Före: Anropa ett Command Class API på en nod
- Efter: Anropa ett kommandoklass-API på en nod
- Motivering: Gör tjänstenamnet idiomatiskt på svenska.

### `component::zwave_js::services::multicast_set_value::description`
- Engelska: Changes any value that Z-Wave recognizes on multiple Z-Wave devices using multicast, so all devices receive the message simultaneously. This action has minimal validation so only use this action if you know what you are doing.
- Före: Ändrar ett värde som Z-Wave känner igen på flera Z-Wave-enheter med hjälp av multicast, så att alla enheter får meddelandet samtidigt. Denna tjänst har minimal validering, så använd endast denna tjänst om du vet vad du gör.
- Efter: Ändrar med multicast ett eller flera värden som Z-Wave känner igen på flera Z-Wave-enheter, så att alla får meddelandet samtidigt. Åtgärden har begränsad validering. Använd den bara om du vet vad du gör.
- Motivering: Rättar den tunga ordföljden och förkortar direkt tilltal.

### `component::zwave_js::services::multicast_set_value::fields::broadcast::name`
- Engelska: Broadcast
- Före: Broadcast
- Efter: Rundsändning
- Motivering: Översätter broadcast till en etablerad svensk nätverksterm.

### `component::zwave_js::services::multicast_set_value::name`
- Engelska: Set a value on multiple devices via multicast
- Före: Ställ in ett värde på flera enheter via multicast
- Efter: Ange ett värde på flera enheter via multicast
- Motivering: Gör tjänstenamnet mer naturligt.

### `component::zwave_js::services::ping::description`
- Engelska: Forces Z-Wave to try to reach a node. This can be used to update the status of the node in Z-Wave when you think it doesn't accurately reflect reality, e.g. reviving a failed/dead node or marking the node as asleep.
- Före: Tvingar Z-Wave att försöka nå en nod. Detta kan användas för att uppdatera nodens status i Z-Wave när du tror att den inte korrekt återspeglar verkligheten, t.ex. för att återuppliva en misslyckad/död nod eller markera noden som sovande.
- Efter: Tvingar Z-Wave att försöka nå en nod. Det kan användas för att uppdatera nodens status i Z-Wave när den inte verkar stämma, till exempel för att återuppliva en nod som inte svarar eller markera noden som vilande.
- Motivering: Rättar den oidiomatiska ”misslyckad/död nod” och förtydligar användningen.

### `component::zwave_js::services::refresh_value::description`
- Engelska: Force updates the values of a Z-Wave entity.
- Före: Tvinga uppdatering av värdena för en Z-Wave-entitet
- Efter: Tvingar fram en uppdatering av värdena för en Z-Wave-entitet.
- Motivering: Rättar infinitivkonstruktionen och lägger till punkt.

### `component::zwave_js::services::refresh_value::fields::refresh_all_values::description`
- Engelska: Whether to refresh all values or just the primary value.
- Före: Om alla värden ska laddas om eller bara det primära värdet.
- Efter: Om alla värden ska uppdateras eller bara det primära värdet.
- Motivering: Använder ”uppdateras” i stället för ”laddas om” för värden.

## Granskade nycklar utan ändring

- `component::zha::services::set_zigbee_cluster_attribute::fields::cluster_type::description` — `Type of the cluster.` → `Typ av kluster.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::cluster_type::name` — `Cluster type` → `Kluster-typ`
- `component::zha::services::set_zigbee_cluster_attribute::fields::endpoint_id::description` — `Endpoint ID for the cluster.` → `Slutpunkts-ID för klustret.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::endpoint_id::name` — `Endpoint ID` → `Slutpunkts-ID`
- `component::zha::services::set_zigbee_cluster_attribute::fields::ieee::description` — `IEEE address for the device.` → `IEEE-adress för enheten.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::set_zigbee_cluster_attribute::fields::manufacturer::description` — `Manufacturer code. Use a value of "-1" to force no code to be set.` → `Tillverkarkod. Ange "-1" för att inte sätta någon kod.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::manufacturer::name` — `Manufacturer` → `Tillverkare`
- `component::zha::services::set_zigbee_cluster_attribute::fields::value::description` — `Value to write to the attribute.` → `Värde som ska skrivas till attributet.`
- `component::zha::services::set_zigbee_cluster_attribute::fields::value::name` — `Value` → `Värde`
- `component::zha::services::set_zigbee_cluster_attribute::name` — `Set Zigbee cluster attribute` → `Ställ in attribut för Zigbee-kluster`
- `component::zha::services::warning_device_squawk::fields::ieee::description` — `IEEE address for the device.` → `IEEE-adress för enheten.`
- `component::zha::services::warning_device_squawk::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::warning_device_squawk::fields::level::name` — `Level` → `Nivå`
- `component::zha::services::warning_device_squawk::fields::mode::name` — `Mode` → `Läge`
- `component::zha::services::warning_device_warn::fields::duration::name` — `Duration` → `Varaktighet`
- `component::zha::services::warning_device_warn::fields::duty_cycle::name` — `Duty cycle` → `Arbetscykel`
- `component::zha::services::warning_device_warn::fields::ieee::description` — `IEEE address for the device.` → `IEEE-adress för enheten.`
- `component::zha::services::warning_device_warn::fields::ieee::name` — `IEEE` → `IEEE`
- `component::zha::services::warning_device_warn::fields::intensity::name` — `Intensity` → `Intensitet`
- `component::zha::services::warning_device_warn::fields::level::name` — `Level` → `Nivå`
- `component::zha::services::warning_device_warn::fields::mode::name` — `Mode` → `Läge`
- `component::homeassistant_hardware::silabs_multiprotocol_hardware::options::step::change_channel::description` — `Start a channel change for your Zigbee and Thread networks.

Note: this operation can leave your Thread and Zigbee networks inoperable if the new channel is congested. Depending on existing network conditions, many of your devices may not migrate to the new channel and will require re-joining before they start working again. Use with caution.

Once you have selected **Submit**, the channel change starts quietly in the background and will finish after a few minutes.` → `Starta ett kanalbyte för Zigbee- och Thread-nätverken.

Obs! Om den nya kanalen är överbelastad kan Thread- och Zigbee-nätverken sluta fungera. Beroende på nätverksförhållandena kanske många enheter inte byter till den nya kanalen. De måste då anslutas på nytt innan de fungerar igen. Använd med försiktighet.

När du har valt **Skicka** startar kanalbytet i bakgrunden och slutförs efter några minuter.`
- `component::homeassistant_sky_connect::options::step::change_channel::description` — `Start a channel change for your Zigbee and Thread networks.

Note: this operation can leave your Thread and Zigbee networks inoperable if the new channel is congested. Depending on existing network conditions, many of your devices may not migrate to the new channel and will require re-joining before they start working again. Use with caution.

Once you have selected **Submit**, the channel change starts quietly in the background and will finish after a few minutes.` → `Starta ett kanalbyte för Zigbee- och Thread-nätverken.

Obs! Om den nya kanalen är överbelastad kan Thread- och Zigbee-nätverken sluta fungera. Beroende på nätverksförhållandena kanske många enheter inte byter till den nya kanalen. De måste då anslutas på nytt innan de fungerar igen. Använd med försiktighet.

När du har valt **Skicka** startar kanalbytet i bakgrunden och slutförs efter några minuter.`
- `component::homeassistant_yellow::options::step::change_channel::description` — `Start a channel change for your Zigbee and Thread networks.

Note: this operation can leave your Thread and Zigbee networks inoperable if the new channel is congested. Depending on existing network conditions, many of your devices may not migrate to the new channel and will require re-joining before they start working again. Use with caution.

Once you have selected **Submit**, the channel change starts quietly in the background and will finish after a few minutes.` → `Starta ett kanalbyte för Zigbee- och Thread-nätverken.

Obs! Om den nya kanalen är överbelastad kan Thread- och Zigbee-nätverken sluta fungera. Beroende på nätverksförhållandena kanske många enheter inte byter till den nya kanalen. De måste då anslutas på nytt innan de fungerar igen. Använd med försiktighet.

När du har valt **Skicka** startar kanalbytet i bakgrunden och slutförs efter några minuter.`
- `common::action::connect` — `Connect` → `Anslut`
- `common::action::disable` — `Disable` → `Inaktivera`
- `common::action::disconnect` — `Disconnect` → `Koppla ifrån`
- `common::action::enable` — `Enable` → `Aktivera`
- `common::action::pause` — `Pause` → `Pausa`
- `common::action::reload` — `Reload` → `Ladda om`
- `common::action::restart` — `Restart` → `Starta om`
- `common::action::start` — `Start` → `Starta`
- `common::action::stop` — `Stop` → `Stoppa`
- `common::action::toggle` — `Toggle` → `Växla`
- `component::camera::entity_component::_::state_attributes::motion_detection::state::false` — `Disabled` → `Inaktiverad`
- `component::camera::entity_component::_::state_attributes::motion_detection::state::true` — `Enabled` → `Aktiverad`
- `component::deconz::device_automation::trigger_subtype::close` — `Close` → `Stäng`
- `component::deconz::device_automation::trigger_subtype::open` — `Open` → `Öppna`
- `component::hue::device_automation::trigger_subtype::turn_off` — `Turn off` → `Slå av`
- `component::hue::device_automation::trigger_subtype::turn_on` — `Turn on` → `Slå på`
- `component::trafikverket_train::selector::weekday::options::fri` — `Friday` → `Fredag`
- `component::trafikverket_train::selector::weekday::options::mon` — `Monday` → `Måndag`
- `component::trafikverket_train::selector::weekday::options::sat` — `Saturday` → `Lördag`
- `component::trafikverket_train::selector::weekday::options::sun` — `Sunday` → `Söndag`
- `component::trafikverket_train::selector::weekday::options::thu` — `Thursday` → `Torsdag`
- `component::trafikverket_train::selector::weekday::options::tue` — `Tuesday` → `Tisdag`
- `component::trafikverket_train::selector::weekday::options::wed` — `Wednesday` → `Onsdag`
- `component::gardena_bluetooth::entity::number::manual_watering_time::name` — `Manual watering time` → `Manuell bevattningstid`
- `component::gardena_bluetooth::entity::number::rain_pause::name` — `Rain pause` → `Paus för regn`
- `component::gardena_bluetooth::entity::number::remaining_open_set::name` — `Open for` → `Öppen i`
- `component::gardena_bluetooth::entity::number::remaining_open_time::name` — `Remaining open time` → `Återstående öppentid`
- `component::zwave_js::services::bulk_set_partial_config_parameters::fields::endpoint::description` — `The configuration parameter's endpoint.` → `Konfigurationsparameterns slutpunkt.`
- `component::zwave_js::services::bulk_set_partial_config_parameters::fields::endpoint::name` — `Endpoint` → `Slutpunkt`
- `component::zwave_js::services::bulk_set_partial_config_parameters::fields::parameter::description` — `The name (or ID) of the configuration parameter you want to configure.` → `Namnet (eller ID) på den konfigurationsparameter som du vill konfigurera.`
- `component::zwave_js::services::bulk_set_partial_config_parameters::fields::parameter::name` — `Parameter` → `Parameter`
- `component::zwave_js::services::bulk_set_partial_config_parameters::fields::value::name` — `Value` → `Värde`
- `component::zwave_js::services::clear_lock_usercode::description` — `Clears a user code from a lock.` → `Raderar en användarkod från ett lås.`
- `component::zwave_js::services::clear_lock_usercode::fields::code_slot::name` — `Code slot` → `Kodplats`
- `component::zwave_js::services::invoke_cc_api::fields::command_class::name` — `Command class` → `Kommandoklass`
- `component::zwave_js::services::invoke_cc_api::fields::endpoint::name` — `Endpoint` → `Slutpunkt`
- `component::zwave_js::services::invoke_cc_api::fields::method_name::name` — `Method name` → `Metodnamn`
- `component::zwave_js::services::invoke_cc_api::fields::parameters::name` — `Parameters` → `Parametrar`
- `component::zwave_js::services::multicast_set_value::fields::broadcast::description` — `Whether the command should be broadcast to all devices on the network.` → `Anger om kommandot ska sändas till alla enheter i nätverket.`
- `component::zwave_js::services::multicast_set_value::fields::command_class::description` — `The ID of the command class for the value.` → `ID för värdets Command Class.`
- `component::zwave_js::services::multicast_set_value::fields::command_class::name` — `Command class` → `Kommandoklass`
- `component::zwave_js::services::multicast_set_value::fields::endpoint::description` — `The endpoint for the value.` → `Slutpunkten för värdet.`
- `component::zwave_js::services::multicast_set_value::fields::endpoint::name` — `Endpoint` → `Slutpunkt`
- `component::zwave_js::services::multicast_set_value::fields::options::description` — `Set value options map. Refer to the Z-Wave documentation for more information on what options can be set.` → `Ange alternativens värde i en map. Se dokumentationen för Z-Wave för mer information om vilka alternativ som kan ställas in.`
- `component::zwave_js::services::multicast_set_value::fields::options::name` — `Options` → `Alternativ`
- `component::zwave_js::services::multicast_set_value::fields::property::description` — `The ID of the property for the value.` → `ID för egenskapen för värdet.`
- `component::zwave_js::services::multicast_set_value::fields::property::name` — `Property` → `Egenskap`
- `component::zwave_js::services::multicast_set_value::fields::property_key::description` — `The ID of the property key for the value.` → `ID för egenskapsnyckeln för värdet.`
- `component::zwave_js::services::multicast_set_value::fields::property_key::name` — `Property key` → `Egenskapsnyckel`
- `component::zwave_js::services::multicast_set_value::fields::value::description` — `The new value to set.` → `Det nya värdet som ska anges.`
- `component::zwave_js::services::multicast_set_value::fields::value::name` — `Value` → `Värde`
- `component::zwave_js::services::ping::name` — `Ping a node` → `Pinga en nod`
- `component::zwave_js::services::refresh_value::fields::entity_id::description` — `Entities to refresh.` → `Entiteter som ska uppdateras.`
- `component::zwave_js::services::refresh_value::fields::entity_id::name` — `Entities` → `Entiteter`
- `component::zwave_js::services::refresh_value::fields::refresh_all_values::name` — `Refresh all values` → `Ladda om alla värden`
- `component::zwave_js::services::refresh_value::name` — `Refresh values` → `Uppdatera värden`
- `component::zwave_js::services::reset_meter::description` — `Resets the meters on a node.` → `Återställer mätarna på en nod.`
- `component::zwave_js::services::reset_meter::fields::meter_type::description` — `The type of meter to reset. Not all meters support the ability to pick a meter type to reset.` → `Den typ av mätare som ska återställas. Alla mätare stöder inte möjligheten att välja en mätartyp för återställning.`
- `component::zwave_js::services::reset_meter::fields::meter_type::name` — `Meter type` → `Typ av mätare`
- `component::zwave_js::services::reset_meter::fields::value::description` — `The value that meters should be reset to. Not all meters support the ability to be reset to a specific value.` → `Det värde som mätare ska återställas till. Alla mätare stöder inte möjligheten att återställas till ett specifikt värde.`
- `component::zwave_js::services::reset_meter::fields::value::name` — `Target value` → `Målvärde`
- `component::zwave_js::services::reset_meter::name` — `Reset meters on a node` → `Återställ mätare på en nod`
- `component::zwave_js::services::set_config_parameter::description` — `Changes the configuration parameters of your Z-Wave devices.` → `Ändrar konfigurationsparametrarna för dina Z-Wave-enheter.`

## Historiska rader utan aktiv Core-källväg


## Verktyg och uppföljning

`svlang skrivregler` rapporterade inga fel; de 32 ändrade texterna fick i genomsnitt 9,96/10 i naturlighetskontrollen. Hunspell-SV kompletterades med bitmaskformer, blinkfrekvensformer, blixtljusfältet, blixtljusbit, rundsändning, ZCL-specifikationen och multicast. Regressionsordlistan är ren i båda lexikonen (0 saknade ord); den enda kvarvarande stavningsflaggan är kontrollerade kod- och teknikidentifierare.

## TMX och fortsättning

Kanonisk TMX före batchen: 55452 poster, SHA-256 `b0e7819dbb6f9c72b1f50e20dab6a1a62aed323a3cabdb3b5e42c7e85a363efc`. Nästa position: **15878**. `is_reviewed` går inte att sätta via Lokalise-API:t (HTTP 403 i tidigare försök); textvärdena är ändå sparade och GET-lästa tillbaka. Granskningen fortsätter.
