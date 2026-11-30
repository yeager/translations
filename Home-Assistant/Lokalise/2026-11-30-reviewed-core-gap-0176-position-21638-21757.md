# Home Assistant Core – batch 176 (Lokalise-positioner 21 638–21 757)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källa, tidigare dokumentation, Home Assistant-TM och referensmål. 99 strängar matchar källan direkt och 21 är referenser. Alla 21 referenser stämmer mot liveägaren före och efter uppdatering. Inga tomma mål, pluralformer, platshållaravvikelser eller källskillnader hittades. En nyckel hade tidigare rapporterats och återkontrollerades.

43 poster ingick i ändrings-/aliaspaketet. 39 texter skrevs till Lokalise och lästes tillbaka; fyra Xiaomi-alias synkades automatiskt från sina ägare och bekräftades med API-avläsning. 77 övriga mål behölls. Alla nuvarande 120 poster uppdateras i aktiv TMX.

## Ändrade texter

### `component::xiaomi_ble::device_automation::trigger_subtype::turn_on_antilock`

- EN: Turn on antilock
- Före: Slå på antilock
- Efter: Aktivera antispärren
- Skäl: Rättar den oöversatta termen och bildar ett konsekvent motsatspar med Frigör antispärren; den exakta produktsvenska benämningen för funktionen är fortsatt osäker.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::device_automation::trigger_subtype::turn_on_child_lock`

- EN: Turn on child lock
- Före: Aktivera barnlås
- Efter: Aktivera barnlåset
- Skäl: Gör bestämdheten konsekvent med motsvarande etikett Stäng av barnlåset.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::device_automation::trigger_subtype::unlock_inside_the_door`

- EN: Unlock inside the door
- Före: Lås upp innanför dörren
- Efter: Lås upp från insidan
- Skäl: Händelsen beskriver att låset öppnas från dörrens insida; innanför dörren är onaturligt här.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::device_automation::trigger_subtype::unlock_outside_the_door`

- EN: Unlock outside the door
- Före: Lås upp utanför dörren
- Efter: Lås upp från utsidan
- Skäl: Händelsen beskriver att låset öppnas från utsidan, parallellt med upplåsning från insidan.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::failure_to_unlock_frequently_in_multiple_ways`

- EN: Failure to unlock frequently in multiple ways
- Före: Upplåsning misslyckas ofta på flera sätt
- Efter: Upprepade upplåsningsfel med olika metoder
- Skäl: Gör den upprepade misslyckade upplåsningen och variationen av metoder tydlig på svenska.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::frequent_unlocking_with_incorrect_password`

- EN: Frequent unlocking with incorrect password
- Före: Frekvent upplåsning med felaktigt lösenord
- Efter: Upprepade misslyckade upplåsningsförsök med fel lösenord
- Skäl: Återger felhändelsen som misslyckade försök, inte som lyckad upplåsning med fel lösenord.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::frequent_unlocking_with_wrong_fingerprints`

- EN: Frequent unlocking with wrong fingerprints
- Före: Frekvent upplåsning med fel fingeravtryck
- Efter: Upprepade misslyckade upplåsningsförsök med fel fingeravtryck
- Skäl: Återger felhändelsen som upprepade misslyckade försök.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::operation_timeout_password_input_timeout`

- EN: Operation timeout password input timeout
- Före: Timeout för drift timeout för lösenordsinmatning
- Efter: Tidsgränsen för lösenordsinmatning överskreds
- Skäl: Tar bort den dubblerade timeout-termen och återger händelsens innebörd idiomatiskt.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::palmprints_frequently_fail_to_unlock`

- EN: Palmprints frequently fail to unlock
- Före: Handavtryck misslyckas ofta med att låsa upp
- Efter: Upplåsning med handflateavtryck misslyckas ofta
- Skäl: Handflateavtryck är precisare än handavtryck i en fingeravtryckslåskontext.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::the_fingerprint_sensor_is_abnormal`

- EN: The fingerprint sensor is abnormal
- Före: Fingeravtryckssensorn är onormal
- Efter: Fingeravtryckssensorn fungerar inte som den ska
- Skäl: Onormal är en direktöversättning; den föreslagna texten beskriver avvikande funktion naturligt.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::the_wrong_key_is_frequently_unlocked`

- EN: The wrong key is frequently unlocked
- Före: Fel nyckel används ofta för upplåsning
- Efter: Upprepade upplåsningsförsök med fel nyckel
- Skäl: Rättar den engelska källans svårtolkade passivform till den avsedda felhändelsen; se enhetskontexten som en semantisk uppföljning.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::timeout_is_not_locked_as_required`

- EN: Timeout is not locked as required
- Före: Timeout är inte låst på det sätt som krävs
- Efter: Låset låstes inte som det skulle inom tidsgränsen
- Skäl: Gör den misslyckade låsningen och tidsgränsen tydliga utan att lämna timeout oöversatt.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::error::state_attributes::event_type::state::unlock_inside_the_door_after_arming`

- EN: Unlock inside the door after arming
- Före: Lås upp insidan av dörren efter tillkoppling
- Efter: Låset öppnades från insidan efter tillkoppling
- Skäl: Händelsen är ett faktiskt låstillstånd, inte en uppmaning; behåller larmtermen tillkoppling.
- Kontroll: sparad och API-avläst.

### `component::xiaomi_ble::entity::event::lock::state_attributes::event_type::state::turn_on_antilock`

- EN: Turn on antilock
- Före: Slå på antilock
- Efter: Aktivera antispärren
- Skäl: Synkar referensnyckeln med dess uppdaterade ägare.
- Kontroll: API-avläst efter ägarens automatiska referenssynkning.

### `component::xiaomi_ble::entity::event::lock::state_attributes::event_type::state::turn_on_child_lock`

- EN: Turn on child lock
- Före: Aktivera barnlås
- Efter: Aktivera barnlåset
- Skäl: Synkar referensnyckeln med dess uppdaterade ägare.
- Kontroll: API-avläst efter ägarens automatiska referenssynkning.

### `component::xiaomi_ble::entity::event::lock::state_attributes::event_type::state::unlock_inside_the_door`

- EN: Unlock inside the door
- Före: Lås upp innanför dörren
- Efter: Lås upp från insidan
- Skäl: Synkar referensnyckeln med dess uppdaterade ägare.
- Kontroll: API-avläst efter ägarens automatiska referenssynkning.

### `component::xiaomi_ble::entity::event::lock::state_attributes::event_type::state::unlock_outside_the_door`

- EN: Unlock outside the door
- Före: Lås upp utanför dörren
- Efter: Lås upp från utsidan
- Skäl: Synkar referensnyckeln med dess uppdaterade ägare.
- Kontroll: API-avläst efter ägarens automatiska referenssynkning.

### `component::apcupsd::entity::sensor::bad_batteries::name`

- EN: Bad batteries
- Före: Dåliga batterier
- Efter: Defekta batterier
- Skäl: Defekta är mer idiomatiskt och tekniskt precist än dåliga om batterifel.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::battery_replacement_date::name`

- EN: Battery replaced
- Före: Batteri utbytt
- Efter: Datum för batteribyte
- Skäl: Källan är en datumetikett och beskriver när batteriet byttes.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::humidity::name`

- EN: Ambient humidity
- Före: Omgivande luftfuktighet
- Efter: Luftfuktighet i omgivningen
- Skäl: Naturligare svensk formulering än Omgivande luftfuktighet.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::input_voltage_high::name`

- EN: Input voltage high
- Före: Hög ingångsspänning
- Efter: Högsta ingångsspänning
- Skäl: Sensorn visar det högsta uppmätta värdet sedan apcupsd startade, inte bara en hög spänning.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::input_voltage_low::name`

- EN: Input voltage low
- Före: Låg ingångsspänning
- Efter: Lägsta ingångsspänning
- Skäl: Sensorn visar det lägsta uppmätta värdet sedan apcupsd startade.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::internal_temperature::name`

- EN: Internal temperature
- Före: Intern temperatur
- Efter: Innertemperatur
- Skäl: Sammansatt svensk term för UPS-enhetens interna temperatur.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::last_transfer::name`

- EN: Last transfer
- Före: Senaste överföring
- Efter: Orsak till senaste batteriväxlingen
- Skäl: apcupsd beskriver LASTXFER som orsaken till den senaste övergången till batteridrift; nuvarande text är för vag.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::load_capacity::name`

- EN: Load
- Före: Last
- Efter: Belastning
- Skäl: LOADPCT är andelen av UPS:ens kapacitet som används; last blir missvisande som sensornamn.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::master_update::name`

- EN: Master update
- Före: Masteruppdatering
- Efter: Senaste uppdatering från master
- Skäl: Sensorn visar tidpunkten då master senast skickade en uppdatering till slaven.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::max_battery_charge::name`

- EN: Battery shutdown
- Före: Batteriavstängning
- Efter: Laddningsgräns för systemavstängning
- Skäl: MBATTCHG anger minsta batteriladdning som krävs innan systemavstängning; Batteriavstängning beskriver inte mätvärdet.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::max_time::name`

- EN: Battery timeout
- Före: Tidsgräns för batteri
- Efter: Maximal drifttid på batteri
- Skäl: MAXTIME anger maximal tid på batteri innan systemet stängs av.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::min_time::name`

- EN: Shutdown time
- Före: Tid för avstängning
- Efter: Minsta återstående batteritid vid avstängning
- Skäl: MINTIMEL anger minsta återstående batteritid som utlöser systemavstängning.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::register_1_fault::name`

- EN: Register 1 fault
- Före: Register 1 fel
- Efter: Fel i register 1
- Skäl: Naturligare svensk ordföljd för registervärdets felstatus.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::register_2_fault::name`

- EN: Register 2 fault
- Före: Register 2 fel
- Efter: Fel i register 2
- Skäl: Naturligare svensk ordföljd för registervärdets felstatus.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::register_3_fault::name`

- EN: Register 3 fault
- Före: Register 3 fel
- Efter: Fel i register 3
- Skäl: Naturligare svensk ordföljd för registervärdets felstatus.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::restore_capacity::name`

- EN: Restore requirement
- Före: Återställ krav
- Efter: Laddningsnivå före återinkoppling
- Skäl: RETPCT är batteriets laddningsnivå som krävs innan UPS:en återställer strömförsörjningen.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::shutdown_delay::name`

- EN: Shutdown delay
- Före: Fördröjning av avstängning
- Efter: Avstängningsfördröjning
- Skäl: Sammansatt svensk term för tiden innan UPS:en stängs av.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::time_on_battery::name`

- EN: Time on battery
- Före: Tid på batteri
- Efter: Drifttid på batteri
- Skäl: Sensorvärdet är den ackumulerade tiden som UPS:en har körts på batteri.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::total_time_on_battery::name`

- EN: Total time on battery
- Före: Total tid på batteri
- Efter: Total drifttid på batteri
- Skäl: Tydlig och naturlig etikett för den sammanlagda batteridrifttiden.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::transfer_count::name`

- EN: Transfer count
- Före: Antal överföringar
- Efter: Antal växlingar till batteridrift
- Skäl: Numret är antal övergångar till batteridrift, inte överföringar i allmänhet.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::transfer_from_battery::name`

- EN: Transfer from battery
- Före: Överför från batteri
- Efter: Senaste växling från batteridrift
- Skäl: XOFFBATT är tidpunkten då UPS:en senast gick tillbaka från batteridrift.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::transfer_high::name`

- EN: Transfer high
- Före: Överföring hög
- Efter: Övre ingångsspänningsgräns
- Skäl: HITRANS är den övre ingångsspänningsgräns vid vilken UPS:en växlar till batteridrift.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::transfer_low::name`

- EN: Transfer low
- Före: Överföring låg
- Efter: Undre ingångsspänningsgräns
- Skäl: LOTRANS är den undre ingångsspänningsgräns vid vilken UPS:en växlar till batteridrift.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::transfer_to_battery::name`

- EN: Transfer to battery
- Före: Överför till batteri
- Efter: Senaste växling till batteridrift
- Skäl: XONBATT är tidpunkten då UPS:en senast växlade till batteridrift.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::version::name`

- EN: Daemon version
- Före: Daemon-version
- Efter: Demonversion
- Skäl: Ersätter den oöversatta daemon-etiketten med etablerad svensk IT-term.
- Kontroll: sparad och API-avläst.

### `component::apcupsd::entity::sensor::wake_delay::name`

- EN: Wake delay
- Före: Väckningsfördröjning
- Efter: Fördröjning före återstart
- Skäl: DWAKE är väntetiden innan UPS:en återställer strömförsörjningen efter att strömmen kommit tillbaka.
- Kontroll: sparad och API-avläst.

## Oförändrade texter

76 aktuella mål behölls efter granskning. En fullständig lista per nyckel finns i `review.json` och `manifest.json`.

## Källor och osäkra fall

- APCUPSD fältbetydelser kontrollerades mot [apcaccess(8) i Debian Sources](https://sources.debian.org/src/apcupsd/3.14.14-7/doc/apcaccess.8/) och [Ubuntu Manpage för apcaccess](https://manpages.ubuntu.com/manpages/jammy/man8/apcaccess.8.html), bland annat LASTXFER, LOADPCT, MBATTCHG, MAXTIME, MINTIMEL, RETPCT, XOFFBATT, XONBATT, HITRANS och LOTRANS.
- Xiaomi-nycklarnas eventklass och referenser kontrollerades mot [Home Assistant Core strings.json](https://github.com/home-assistant/core/blob/dev/homeassistant/components/xiaomi_ble/strings.json) och `event.py`.
- Osäker term: `antilock` återges som `antispärr`; specifik svensk produktterm är inte belagd.
- Osäker källa: `The wrong key is frequently unlocked` är oidiomatisk engelska. Den svenska måltexten bygger på Xiaomi `error`-eventklass och bör jämföras mot faktisk enhetshändelse om sådan dokumentation hittas.
- Position 21695 (Status date → Statusdatum) hade redan en fullständig radgranskningsrapport och verifierades på nytt utan ändring.

## Kvalitetssäkring

- Platshållare: 120/120; 0 pluralposter; 0 tomma mål.
- Referenser: 21/21 ägare och 21/21 matchningar efter Lokalise-sparning.
- `svlang skrivregler`: inga fynd. Hunspell-scan av föreslagna mål: inga okända ord. Ingen ordboksuppdatering behövdes.
- Nästa Lokalise-position: 21 758.
