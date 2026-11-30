# Home Assistant Core, batch 130: position 16118–16237

## Omfattning och kontroll

120 Lokalise-poster kontrollerades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700`: 90 aktiva källmatchningar, 10 aliasreferenser och 20 historiskt rapporterade poster utan aktiv källväg. Aliasvärden jämfördes med alla tio ägare och matchar. 30 översättningar ändrades och sparades via API. Samtliga 44 granskningsförslag lästes tillbaka; 14 värden bedömdes korrekta och behölls. Tomma mål 0, pluralposter 0, platshållarmismatch 0. `svlang skrivregler` hittade inga fel. Hunspell-tester: 20/20; commit `eed0e76`.

## Ändringar sparade i Lokalise

### `component::islamic_prayer_times::entity::sensor::fajr::name`
- Engelska: Fajr prayer
- Före: Fajr-bönen
- Efter: Fajr-bönen
- Kommentar: Etablerad translitteration av bönetiden Fajr; behåller tydlig benämning.

### `component::islamic_prayer_times::entity::sensor::isha::name`
- Engelska: Isha prayer
- Före: Isha-bönen
- Efter: Isha-bönen
- Kommentar: Etablerad translitteration av bönetiden Isha.

### `component::islamic_prayer_times::entity::sensor::maghrib::name`
- Engelska: Maghrib prayer
- Före: Maghrib-bönen
- Efter: Maghrib-bönen
- Kommentar: Etablerad translitteration av bönetiden Maghrib.

### `component::islamic_prayer_times::entity::sensor::midnight::name`
- Engelska: Midnight time
- Före: Midnatt
- Efter: Midnatt
- Kommentar: Kort och idiomatisk sensoretikett.

### `component::islamic_prayer_times::entity::sensor::sunrise::name`
- Engelska: Sunrise time
- Före: Tid för soluppgång
- Efter: Tid för soluppgång
- Kommentar: Tydlig svensk sensoretikett.

### `component::starline::entity::binary_sensor::alarm::name`
- Engelska: Alarm
- Före: Larm
- Efter: Larm
- Kommentar: Korrekt kort etikett.

### `component::starline::entity::binary_sensor::doors::name`
- Engelska: Doors
- Före: Dörrar
- Efter: Dörrar
- Kommentar: Korrekt pluraletikett.

### `component::starline::entity::binary_sensor::hand_brake::name`
- Engelska: Hand brake
- Före: Parkeringsbroms
- Efter: Parkeringsbroms
- Kommentar: Etablerad svensk fordonsutrustningsterm.

### `component::starline::entity::binary_sensor::hood::name`
- Engelska: Hood
- Före: Motorhuv
- Efter: Motorhuv
- Kommentar: Korrekt svensk fordonsdel.

### `component::starline::entity::binary_sensor::trunk::name`
- Engelska: Trunk
- Före: Baklucka
- Efter: Baklucka
- Kommentar: Korrekt fordonsbenämning.

### `component::starline::entity::device_tracker::location::name`
- Engelska: Location
- Före: Plats
- Efter: Position
- Kommentar: Position beskriver fordonets spårade geografiska läge bättre som sensorvärde.

### `component::starline::entity::lock::security::name`
- Engelska: Security
- Före: Säkerhet
- Efter: Säkerhet
- Kommentar: Korrekt etikett för säkerhetsläget.

### `component::starline::entity::sensor::balance::name`
- Engelska: Balance
- Före: Balans
- Efter: Saldo
- Kommentar: I StarLine-kontot avser balans kontosaldo, inte jämvikt.

### `component::homeassistant::issues::storage_corruption::fix_flow::step::confirm::description`
- Engelska: The `{storage_key}` storage could not be parsed and has been renamed to `{corrupt_path}` to allow Home Assistant to continue.

A default `{storage_key}` may have been created automatically.

If you made manual edits to the storage file, fix any syntax errors in `{corrupt_path}`, restore the file to the original path `{original_path}`, and restart Home Assistant. Otherwise, restore the system from a backup.

Select **Submit** below to confirm you have repaired the file or restored from a backup.

The exact error was: {error}
- Före: Lagringen `{storage_key}` kunde inte analyseras och har bytt namn till `{corrupt_path}` så att Home Assistant kan fortsätta.

En standard `{storage_key}` kan ha skapats automatiskt.

Om du gjorde manuella ändringar i lagringsfilen, åtgärda eventuella syntaxfel i `{corrupt_path}`, återställ filen till den ursprungliga sökvägen `{original_path}`, och starta om Home Assistant. I annat fall återställer du systemet från en säkerhetskopia.

Välj **Bekräfta** nedan för att bekräfta att du har reparerat filen eller återställt från en säkerhetskopia.

Det exakta felet var: {error}
- Efter: Det gick inte att läsa lagringen `{storage_key}`, så den har bytt namn till `{corrupt_path}` för att Home Assistant ska kunna fortsätta.

En standardfil för `{storage_key}` kan ha skapats automatiskt.

Om du har redigerat lagringsfilen manuellt ska du rätta eventuella syntaxfel i `{corrupt_path}`, flytta tillbaka filen till den ursprungliga sökvägen `{original_path}` och starta om Home Assistant. Annars återställer du systemet från en säkerhetskopia.

Välj **Skicka** nedan för att bekräfta att du har reparerat filen eller återställt från en säkerhetskopia.

Det exakta felet var: {error}
- Kommentar: Rättar betydelsen av parse och motsvarar Submit-knappens faktiska svenska gränssnittstext; gör instruktionen tydligare.

### `component::homeassistant::issues::storage_corruption::title`
- Engelska: Storage corruption detected for {storage_key}
- Före: Lagringsfel upptäcktes för `{storage_key}`
- Efter: Skadat lagringsutrymme upptäcktes för `{storage_key}`
- Kommentar: Förtydligar att felet gäller en skadad lagringspost, inte ett generiskt lagringsfel.

### `component::gardena_bluetooth::entity::button::factory_reset::name`
- Engelska: Factory reset
- Före: Fabriksåterställning
- Efter: Återställ till fabriksinställningarna
- Kommentar: Gör knappens åtgärd tydlig i imperativ form.

### `component::tuya::entity::binary_sensor::drop::name`
- Engelska: Drop
- Före: Fall
- Efter: Droppdetektering
- Kommentar: Tuya-källan kopplar sensorn till DPCode.DROP_STATE och on_value drop; etiketten avser droppsensor, inte fallhändelsen som redan har separat nyckel `fall`.

### `component::tuya::entity::binary_sensor::feeding::name`
- Engelska: Feeding
- Före: Matar
- Efter: Matning
- Kommentar: Substantivform passar binärsensorns matningsstatus; 'Matar' är ett verb i presens.

### `component::tuya::entity::binary_sensor::pm25::name`
- Engelska: PM2.5
- Före: PM2,5
- Efter: PM2,5
- Kommentar: Svensk decimalnotation används för partikelstorleksklassen.

### `component::tuya::entity::binary_sensor::voc::name`
- Engelska: VOCs
- Före: VOC
- Efter: VOC
- Kommentar: VOC är etablerad svensk beteckning för flyktiga organiska ämnen och fungerar som etikett.

### `component::tuya::entity::button::reset_duster_cloth::name`
- Engelska: Reset duster cloth
- Före: Återställ dammduk
- Efter: Återställ dammduken
- Kommentar: Bestämd form gör det tydligare vilken komponent som återställs.

### `component::tuya::entity::button::reset_edge_brush::name`
- Engelska: Reset edge brush
- Före: Återställ kantborste
- Efter: Återställ kantborsten
- Kommentar: Bestämd form passar enhetens konkreta borste.

### `component::tuya::entity::button::reset_filter::name`
- Engelska: Reset filter
- Före: Återställ filter
- Efter: Återställ filtret
- Kommentar: Bestämd form gör knappåtgärden naturligare.

### `component::tuya::entity::button::reset_map::name`
- Engelska: Reset map
- Före: Återställ karta
- Efter: Återställ kartan
- Kommentar: Bestämd form gör knappåtgärden naturligare.

### `component::tuya::entity::button::reset_roll_brush::name`
- Engelska: Reset roll brush
- Före: Återställ rullborste
- Efter: Återställ rullborsten
- Kommentar: Bestämd form passar den konkreta rullborsten.

### `component::tuya::entity::button::snooze::name`
- Engelska: Snooze
- Före: Slumra
- Efter: Pausa aviseringen
- Kommentar: Tuya-knappens snooze-funktion pausar aviseringen; 'Slumra' betyder att användaren sover.

### `component::tuya::entity::number::cloud_recipe::name`
- Engelska: Cloud recipe
- Före: Molnrecept
- Efter: Recept i molnet
- Kommentar: Avser recept som hanteras i Tuya-molnet, inte ett vädermoln.

### `component::tuya::entity::number::down_delay::name`
- Engelska: Down delay
- Före: Fördröjning av nedgång
- Efter: Fördröjning vid nedstängning
- Kommentar: Förtydligar att detta är en nedåtgående tidsinställning; befintlig ordagrann översättning är oklar.

### `component::tuya::entity::number::far_detection::name`
- Engelska: Far detection
- Före: Fjärrdetektering
- Efter: Detekteringsavstånd
- Kommentar: Översätter räckviddsinställning som detekteringsavstånd i stället för fjärrstyrning.

### `component::tuya::entity::number::heat_preservation_time::name`
- Engelska: Heat preservation time
- Före: Tid för bevarande av värme
- Efter: Varmhållningstid
- Kommentar: Etablerad svensk term för apparaters varmhållningstid.

### `component::tuya::entity::number::near_detection::name`
- Engelska: Near detection
- Före: Närdetektering
- Efter: Detekteringsavstånd på nära håll
- Kommentar: Gör sensorinställningens betydelse tydligare.

### `component::tuya::entity::select::basic_anti_flicker::name`
- Engelska: Anti-flicker
- Före: Anti-flimmer
- Efter: Flimmerskydd
- Kommentar: Naturligare svenskt namn på skydd mot flimrande ljus.

### `component::tuya::entity::select::decibel_sensitivity::name`
- Engelska: Sound detection sensitivity
- Före: Känslighet för ljuddetektering
- Efter: Ljuddetekteringens känslighet
- Kommentar: Gör bestämningen mer naturlig på svenska.

### `component::tuya::entity::select::horizontal_fan_angle::name`
- Engelska: Horizontal swing flap angle
- Före: Vinkel för horisontell svängklaff
- Efter: Vinkel för horisontell luftriktare
- Kommentar: En luftriktare ändrar luftflödets riktning; 'svängklaff' är en oetablerad direktöversättning.

### `component::tuya::entity::select::humidifier_level::name`
- Engelska: Spraying level
- Före: Spray-nivå
- Efter: Bevattningsnivå
- Kommentar: Svensk term passar luftfuktarens spridningsnivå.

### `component::tuya::entity::select::humidifier_spray_mode::name`
- Engelska: Spray mode
- Före: Spray-läge
- Efter: Sprejläge
- Kommentar: Använder svensk stavning och korrekt sammansättning.

### `component::tuya::entity::select::ipc_work_mode::name`
- Engelska: IPC mode
- Före: IPC-läge
- Efter: Kameraläge
- Kommentar: IPC betyder nätverkskamera; 'kameraläge' är begripligt utan obestämd förkortning.

### `component::tuya::entity::select::led_type::name`
- Engelska: Light source type
- Före: Typ av ljuskälla
- Efter: Ljustyp
- Kommentar: Kortare, naturlig sensoretikett.

### `component::tuya::entity::select::light_mode::name`
- Engelska: Indicator light mode
- Före: Läge för indikeringsljus
- Efter: Indikatorljusläge
- Kommentar: Gör sammansättningen kortare och naturligare.

### `component::tuya::entity::select::motion_sensitivity::name`
- Engelska: Motion detection sensitivity
- Före: Känslighet för rörelsedetektering
- Efter: Rörelsedetekteringens känslighet
- Kommentar: Gör bestämningen mer idiomatisk.

### `component::tuya::entity::select::record_mode::name`
- Engelska: Record mode
- Före: Inspelningsläge
- Efter: Inspelningsläge
- Kommentar: Korrekt svensk term.

### `component::tuya::entity::select::relay_status::name`
- Engelska: Power-on behavior
- Före: Uppstartsbeteende
- Efter: Beteende vid start
- Kommentar: Naturligare och tydligare svenskt uttryck.

### `component::tuya::entity::select::vacuum_cistern::name`
- Engelska: Water tank adjustment
- Före: Justering av vattentank
- Efter: Vattenmängd vid moppning
- Kommentar: Inställningen väljer vattennivå för moppens vattenbehållare; översätter funktionen, inte ordet cistern.

### `component::tuya::entity::select::vacuum_collection::name`
- Engelska: Dust collection mode
- Före: Dammuppsamlingsläge
- Efter: Tömning av dammbehållaren
- Kommentar: Tuya-vakuuminställningen styr dammuppsamlingens storlek, dvs automatisk tömning.

## Oförändrade poster och uppföljning

Samtliga 90 direktmatchande aktiva strängar har granskats individuellt; utöver ändringarna ovan bedömdes övriga förslag som korrekta och lämnades oförändrade. De 10 referensnycklarna motsvarar sina ägare. 20 nycklar saknar nuvarande motsvarighet i källfilen och hade redan rapporterats; de redovisas i `*-source-absent.json` och räknas inte som nyligen källverifierade.

Osäkra källbetydelser: `cloud_recipe` saknar enhetsspecifik förklaring i Core; `down_delay` saknar närmare källkontext; `vacuum_collection` ska verifieras mot Tuya-enhetsdokumentation; `drop` är kopplad till `DROP_STATE` och skiljer sig från separat `fall`-nyckel. Ingen av dessa osäkerheter hindrade de sparade förslagen, men de ska följas upp.
