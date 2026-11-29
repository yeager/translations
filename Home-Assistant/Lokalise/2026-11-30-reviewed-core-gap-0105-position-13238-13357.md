# Home Assistant Core, batch 105: position 13238–13357

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 102 direkta källmatchningar, 13 referenser och fem historiska nycklar utan aktiv källväg. De fem inaktiva och fyra aktiva Streamlabs Water-nycklarna var tidigare rapporterade; befintliga ändringar upprepades inte.

49 ändringar sparades i Lokalise och API-lästes tillbaka. 66 aktiva värden behölls. Alla 13 aliasreferenser matchar efter livekontroll sina 11 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV kompletterades med JSON-RPC, OBD, Squeezebox, StarLine, Streamlabs och mediaspelarentitet-sammansättningar; 20 tester passerade, commit `7010d5c`. Endast API-identifikatorerna p0/p1/pN och kodfragmenten query/result flaggas. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13239. `component::snooz::services::transition_off::description`
- Engelska: Transitions the volume level to the lowest setting over a specified duration, then powers off the device.
- Befintlig svenska: Sänker volymen till lägsta inställning under angiven tid och stänger sedan av enheten.
- Granskad svenska: Sänker volymen till lägsta inställning under angiven tid och stänger sedan av enheten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13240. `component::snooz::services::transition_off::fields::duration::description`
- Engelska: Time to complete the transition.
- Befintlig svenska: Tiden tills övergången är klar.
- Granskad svenska: Tid för att genomföra övergången.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver varaktigheten i stället för sluttiden.

### 13241. `component::snooz::services::transition_off::fields::duration::name`
- Engelska: Transition duration
- Befintlig svenska: Övergångstid
- Granskad svenska: Övergångstid
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13242. `component::snooz::services::transition_off::name`
- Engelska: Transition off
- Befintlig svenska: Tona ut
- Granskad svenska: Tona ut
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13243. `component::snooz::services::transition_on::description`
- Engelska: Transitions the volume level over a specified duration. If the device is powered off, the transition will start at the lowest volume level.
- Befintlig svenska: Ändrar volymnivån under angiven tid. Om enheten är avstängd startar övergången vid den lägsta volymnivån.
- Granskad svenska: Ändrar volymnivån under angiven tid. Om enheten är avstängd startar övergången vid den lägsta volymnivån.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13244. `component::snooz::services::transition_on::fields::duration::description`
- Engelska: Time to transition to the target volume.
- Befintlig svenska: Tid det tar att nå den önskade volymnivån.
- Granskad svenska: Tid det tar att nå den önskade volymnivån.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13245. `component::snooz::services::transition_on::fields::duration::name`
- Engelska: Transition duration
- Befintlig svenska: Övergångstid
- Granskad svenska: Övergångstid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13246. `component::snooz::services::transition_on::fields::volume::description`
- Engelska: Relative volume level. If not specified, the setting on the device is used.
- Befintlig svenska: Relativ volymnivå. Om inget anges så används inställningen på enheten.
- Granskad svenska: Relativ volymnivå. Om inget anges används enhetens inställning.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort det överflödiga ”så” i villkorssatsen.

### 13247. `component::snooz::services::transition_on::fields::volume::name`
- Engelska: Target volume
- Befintlig svenska: Målvolym
- Granskad svenska: Målvolym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13248. `component::snooz::services::transition_on::name`
- Engelska: Transition on
- Befintlig svenska: Tona in
- Granskad svenska: Tona in
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13249. `component::songpal::services::set_sound_setting::description`
- Engelska: Change sound setting.
- Befintlig svenska: Ändra ljudinställning.
- Granskad svenska: Ändrar ljudinställningen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tjänstebeskrivningen naturlig och specificerar att det är ljudinställningen som ändras.

### 13250. `component::songpal::services::set_sound_setting::fields::name::description`
- Engelska: Name of the setting.
- Befintlig svenska: Namn på inställningen.
- Granskad svenska: Namnet på ljudinställningen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar vad namnfältet avser.

### 13251. `component::songpal::services::set_sound_setting::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13252. `component::songpal::services::set_sound_setting::fields::value::description`
- Engelska: Value to set.
- Befintlig svenska: Värde att ställa in.
- Granskad svenska: Värdet som ska ställas in.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare fältbeskrivning.

### 13253. `component::songpal::services::set_sound_setting::fields::value::name`
- Engelska: Value
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13254. `component::songpal::services::set_sound_setting::name`
- Engelska: Sets sound setting
- Befintlig svenska: Ställer in ljudinställning
- Granskad svenska: Ställ in ljudinställning
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder tjänstenamnsform som övriga imperativ i Home Assistant.

### 13255. `component::sonos::services::clear_sleep_timer::description`
- Engelska: Clears a Sonos timer.
- Befintlig svenska: Rensar en Sonos-insomningstimer.
- Granskad svenska: Avbryter Sonos-insomningstimern.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tydliggör vad som rensas: den aktiva insomningstimern.

### 13256. `component::sonos::services::clear_sleep_timer::name`
- Engelska: Clear timer
- Befintlig svenska: Rensa insomningstimer
- Granskad svenska: Avbryt insomningstimer
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder ett tydligt verb för att stoppa timern.

### 13257. `component::sonos::services::play_queue::description`
- Engelska: Starts playing the queue from the first item.
- Befintlig svenska: Spelar upp kön från det första objektet.
- Granskad svenska: Startar uppspelningen från köns första spår.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Objekt” är oprecist i en ljudkö; här avses ett spår.

### 13258. `component::sonos::services::play_queue::fields::queue_position::description`
- Engelska: Position of the song in the queue to start playing from.
- Befintlig svenska: Position för låten i kön som uppspelningen ska starta från.
- Granskad svenska: Position för låten i kön som uppspelningen ska starta från.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13259. `component::sonos::services::play_queue::fields::queue_position::name`
- Engelska: Queue position
- Befintlig svenska: Position i kön
- Granskad svenska: Position i kön
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13260. `component::sonos::services::play_queue::name`
- Engelska: Play queue
- Befintlig svenska: Spela upp kön
- Granskad svenska: Spela upp kön
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13261. `component::sonos::services::remove_from_queue::description`
- Engelska: Removes an item from the queue.
- Befintlig svenska: Tar bort ett objekt från kön.
- Granskad svenska: Tar bort ett spår från kön.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder ljudkökontextens naturliga term i stället för det generiska ”objekt”.

### 13262. `component::sonos::services::remove_from_queue::fields::queue_position::description`
- Engelska: Position in the queue to remove.
- Befintlig svenska: Position i kön som ska tas bort.
- Granskad svenska: Positionen i kön för spåret som ska tas bort.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt vad positionen avser.

### 13263. `component::sonos::services::remove_from_queue::fields::queue_position::name`
- Engelska: Queue position
- Befintlig svenska: Position i kön
- Granskad svenska: Position i kön
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13264. `component::sonos::services::remove_from_queue::name`
- Engelska: Remove from queue
- Befintlig svenska: Ta bort från kön
- Granskad svenska: Ta bort från kön
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13265. `component::sonos::services::restore::description`
- Engelska: Restores a snapshot of a media player.
- Befintlig svenska: Återställer en ögonblicksbild av en mediaspelare.
- Granskad svenska: Återställer det sparade tillståndet för en mediaspelare.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Sonos snapshot sparar spelarens tillstånd, inte en bild.

### 13268. `component::sonos::services::restore::fields::with_group::description`
- Engelska: Whether the group layout and the state of other speakers in the group should also be restored.
- Befintlig svenska: Anger om grupplayouten och tillståndet för andra högtalare i gruppen också ska återställas.
- Granskad svenska: Anger om gruppindelningen och tillståndet för övriga högtalare i gruppen också ska återställas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter engelsknära ”grupplayouten” med en tydlig svensk beskrivning.

### 13269. `component::sonos::services::restore::fields::with_group::name`
- Engelska: With group
- Befintlig svenska: Med grupp
- Granskad svenska: Inkludera gruppen
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör booleska alternativet tydligt och naturligt.

### 13270. `component::sonos::services::restore::name`
- Engelska: Restore
- Befintlig svenska: Återställ
- Granskad svenska: Återställ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13271. `component::sonos::services::set_sleep_timer::description`
- Engelska: Sets a Sonos timer.
- Befintlig svenska: Ställer in en Sonos-insomningstimer.
- Granskad svenska: Ställer in en Sonos-insomningstimer.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13272. `component::sonos::services::set_sleep_timer::fields::sleep_time::description`
- Engelska: Number of seconds to set the timer.
- Befintlig svenska: Antal sekunder som insomningstimern ska ställas in på.
- Granskad svenska: Antal sekunder som insomningstimern ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13273. `component::sonos::services::set_sleep_timer::fields::sleep_time::name`
- Engelska: Sleep Time
- Befintlig svenska: Insomningstid
- Granskad svenska: Insomningstid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13274. `component::sonos::services::set_sleep_timer::name`
- Engelska: Set timer
- Befintlig svenska: Ställ in insomningstimer
- Granskad svenska: Ställ in insomningstimer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13275. `component::sonos::services::snapshot::description`
- Engelska: Takes a snapshot of a media player.
- Befintlig svenska: Tar en ögonblicksbild av en mediaspelare.
- Granskad svenska: Sparar mediaspelarens aktuella tillstånd.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Sonos snapshot sparar spelarens tillstånd, inte en bild.

### 13278. `component::sonos::services::snapshot::fields::with_group::description`
- Engelska: Whether the snapshot should include the group layout and the state of other speakers in the group.
- Befintlig svenska: Anger om ögonblicksbilden ska innehålla gruppens layout och tillståndet för andra högtalare i gruppen.
- Granskad svenska: Anger om gruppindelningen och tillståndet för övriga högtalare i gruppen också ska sparas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter engelsknära ”layout” och preciserar vad snapshoten omfattar.

### 13279. `component::sonos::services::snapshot::fields::with_group::name`
- Engelska: With group
- Befintlig svenska: Med grupp
- Granskad svenska: Inkludera gruppen
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör booleska alternativet tydligt och naturligt.

### 13280. `component::sonos::services::snapshot::name`
- Engelska: Snapshot
- Befintlig svenska: Ögonblicksbild
- Granskad svenska: Spara tillstånd
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver åtgärden i stället för att benämna tillståndet som en ”ögonblicksbild”.

### 13281. `component::sonos::services::update_alarm::description`
- Engelska: Updates an alarm with new time and volume settings.
- Befintlig svenska: Uppdaterar ett larm med nya inställningar för tid och volym.
- Granskad svenska: Uppdaterar ett larm med nya inställningar för tid och volym.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13282. `component::sonos::services::update_alarm::fields::alarm_id::description`
- Engelska: The ID of the alarm to be updated.
- Befintlig svenska: ID för larmet som ska uppdateras.
- Granskad svenska: ID för larmet som ska uppdateras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13283. `component::sonos::services::update_alarm::fields::alarm_id::name`
- Engelska: Alarm ID
- Befintlig svenska: Larm-ID
- Granskad svenska: Larm-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13284. `component::sonos::services::update_alarm::fields::enabled::description`
- Engelska: Whether or not to enable the alarm.
- Befintlig svenska: Anger om larmet ska aktiveras eller inte.
- Granskad svenska: Anger om larmet ska aktiveras.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Tar bort den överflödiga konstruktionen ”eller inte”.

### 13285. `component::sonos::services::update_alarm::fields::enabled::name`
- Engelska: Alarm enabled
- Befintlig svenska: Larm aktiverat
- Granskad svenska: Larm aktiverat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13286. `component::sonos::services::update_alarm::fields::include_linked_zones::description`
- Engelska: Whether the alarm also plays on grouped players.
- Befintlig svenska: Anger om larmet även ska spelas upp på grupperade mediaspelare.
- Granskad svenska: Anger om larmet även ska spelas upp på grupperade mediaspelare.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13287. `component::sonos::services::update_alarm::fields::include_linked_zones::name`
- Engelska: Include linked zones
- Befintlig svenska: Inkludera länkade zoner
- Granskad svenska: Inkludera grupperade mediaspelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar vad som inkluderas i larmuppspelningen.

### 13288. `component::sonos::services::update_alarm::fields::time::description`
- Engelska: The time for the alarm.
- Befintlig svenska: Tidpunkten för larmet.
- Granskad svenska: Tidpunkten för larmet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13289. `component::sonos::services::update_alarm::fields::time::name`
- Engelska: Time
- Befintlig svenska: Tid
- Granskad svenska: Tid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13290. `component::sonos::services::update_alarm::fields::volume::description`
- Engelska: The alarm volume level.
- Befintlig svenska: Larmets volymnivå.
- Granskad svenska: Larmets volymnivå.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13291. `component::sonos::services::update_alarm::fields::volume::name`
- Engelska: Volume
- Befintlig svenska: Volym
- Granskad svenska: Volym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13292. `component::sonos::services::update_alarm::name`
- Engelska: Update alarm
- Befintlig svenska: Uppdatera larm
- Granskad svenska: Uppdatera larm
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13293. `component::soundtouch::services::add_zone_slave::description`
- Engelska: Adds media players to a SoundTouch multi-room zone.
- Befintlig svenska: Lägger till mediaspelare i en SoundTouch-flerrumszon.
- Granskad svenska: Lägger till mediaspelare i en SoundTouch-zon för flera rum.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den ovanliga sammansättningen ”flerrumszon” med en tydlig svensk fras.

### 13294. `component::soundtouch::services::add_zone_slave::fields::master::description`
- Engelska: The media player entity that is coordinating the multi-room zone. Platform dependent.
- Befintlig svenska: Mediaspelarentiteten som samordnar flerrumszonen. Beror på plattform.
- Granskad svenska: Mediaspelarenheten som samordnar zonen för flera rum. Beror på plattformen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Samma tydliga svenska formulering som används för gruppen i övriga SoundTouch-texter.

### 13295. `component::soundtouch::services::add_zone_slave::fields::master::name`
- Engelska: Leader
- Befintlig svenska: Ledare
- Granskad svenska: Samordnande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver spelarens roll i zonen tydligare än ”ledare”.

### 13296. `component::soundtouch::services::add_zone_slave::fields::slaves::description`
- Engelska: The media player entities to add to the existing zone.
- Befintlig svenska: Mediaspelarentiteter som ska läggas till i den befintliga zonen.
- Granskad svenska: Mediaspelarentiteterna som ska läggas till i den befintliga zonen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd form och gör fältinstruktionen fullständig.

### 13297. `component::soundtouch::services::add_zone_slave::fields::slaves::name`
- Engelska: Follower
- Befintlig svenska: Följare
- Granskad svenska: Följande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör rollnamnet tydligt som en mediaspelare.

### 13298. `component::soundtouch::services::add_zone_slave::name`
- Engelska: Add zone follower
- Befintlig svenska: Lägg till zonföljare
- Granskad svenska: Lägg till mediaspelare i zon
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver tjänsteåtgärden på naturlig svenska.

### 13299. `component::soundtouch::services::create_zone::description`
- Engelska: Creates a SoundTouch multi-room zone.
- Befintlig svenska: Skapar en SoundTouch-flerrumszon.
- Granskad svenska: Skapar en SoundTouch-zon för flera rum.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den ovanliga sammansättningen ”flerrumszon” med en tydlig svensk fras.

### 13300. `component::soundtouch::services::create_zone::fields::master::description`
- Engelska: The media player entity that will coordinate the multi-room zone. Platform dependent.
- Befintlig svenska: Mediaspelarentiteten som kommer att samordna flerrumszonen. Beror på plattform.
- Granskad svenska: Mediaspelarentiteten som ska samordna zonen för flera rum. Beror på plattformen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Samma tydliga svenska formulering som används för gruppen i övriga SoundTouch-texter.

### 13301. `component::soundtouch::services::create_zone::fields::master::name`
- Engelska: Leader
- Befintlig svenska: Ledare
- Granskad svenska: Samordnande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma rollterm i alla SoundTouch-tjänster.

### 13302. `component::soundtouch::services::create_zone::fields::slaves::description`
- Engelska: The media player entities to add to the new zone.
- Befintlig svenska: Mediaspelarentiteter som ska läggas till i den nya zonen.
- Granskad svenska: Mediaspelarentiteterna som ska läggas till i den nya zonen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd form och gör fältinstruktionen fullständig.

### 13303. `component::soundtouch::services::create_zone::fields::slaves::name`
- Engelska: Follower
- Befintlig svenska: Följare
- Granskad svenska: Följande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma rollterm i alla SoundTouch-tjänster.

### 13304. `component::soundtouch::services::create_zone::name`
- Engelska: Create zone
- Befintlig svenska: Skapa zon
- Granskad svenska: Skapa zon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13305. `component::soundtouch::services::play_everywhere::description`
- Engelska: Plays on all Bose SoundTouch devices.
- Befintlig svenska: Spelar upp på alla Bose SoundTouch-enheter.
- Granskad svenska: Spelar upp på alla Bose SoundTouch-enheter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13306. `component::soundtouch::services::play_everywhere::fields::master::description`
- Engelska: The media player entity that will coordinate the grouping. Platform dependent. It is a shortcut for creating a multi-room zone with all devices.
- Befintlig svenska: Mediaspelarentiteten som kommer att samordna grupperingen. Beror på plattform. Det är en genväg för att skapa en flerrumszon med alla enheter.
- Granskad svenska: Mediaspelarentiteten som ska samordna grupperingen. Beror på plattformen. Det här är en genväg för att skapa en zon för flera rum med alla enheter.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den ovanliga sammansättningen ”flerrumszon” med en tydlig svensk fras.

### 13307. `component::soundtouch::services::play_everywhere::fields::master::name`
- Engelska: Leader
- Befintlig svenska: Ledare
- Granskad svenska: Samordnande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma rollterm i alla SoundTouch-tjänster.

### 13308. `component::soundtouch::services::play_everywhere::name`
- Engelska: Play everywhere
- Befintlig svenska: Spela överallt
- Granskad svenska: Spela upp på alla enheter
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt vad ”everywhere” syftar på.

### 13309. `component::soundtouch::services::remove_zone_slave::description`
- Engelska: Removes media players from a SoundTouch multi-room zone.
- Befintlig svenska: Tar bort mediaspelare från en SoundTouch-flerrumszon.
- Granskad svenska: Tar bort mediaspelare från en SoundTouch-zon för flera rum.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den ovanliga sammansättningen ”flerrumszon” med en tydlig svensk fras.

### 13310. `component::soundtouch::services::remove_zone_slave::fields::master::description`
- Engelska: The media player entity that is coordinating the multi-room zone. Platform dependent.
- Befintlig svenska: Mediaspelarentiteten som samordnar flerrumszonen. Beror på plattform.
- Granskad svenska: Mediaspelarenheten som samordnar zonen för flera rum. Beror på plattformen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Synkroniseras med uppdaterat referensmål 13294.

### 13311. `component::soundtouch::services::remove_zone_slave::fields::master::name`
- Engelska: Leader
- Befintlig svenska: Ledare
- Granskad svenska: Samordnande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras konsekvent med SoundTouch-ägarens rollterm.

### 13312. `component::soundtouch::services::remove_zone_slave::fields::slaves::description`
- Engelska: The media player entities to remove from the existing zone.
- Befintlig svenska: Mediaspelarentiteter att ta bort från den befintliga zonen.
- Granskad svenska: Mediaspelarentiteterna som ska tas bort från den befintliga zonen.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd form och gör fältinstruktionen fullständig.

### 13313. `component::soundtouch::services::remove_zone_slave::fields::slaves::name`
- Engelska: Follower
- Befintlig svenska: Följare
- Granskad svenska: Följande spelare
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder samma rollterm i alla SoundTouch-tjänster.

### 13314. `component::soundtouch::services::remove_zone_slave::name`
- Engelska: Remove zone follower
- Befintlig svenska: Ta bort zonföljare
- Granskad svenska: Ta bort mediaspelare från zon
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver åtgärden tydligt och naturligt.

### 13315. `component::squeezebox::services::call_method::description`
- Engelska: Calls a custom Squeezebox JSONRPC API.
- Befintlig svenska: Anropar ett anpassat API för Squeezebox JSON-RPC.
- Granskad svenska: Anropar ett anpassat API för Squeezebox JSON-RPC.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13316. `component::squeezebox::services::call_method::fields::command::description`
- Engelska: Command to pass to LMS (p0 in the CLI documentation).
- Befintlig svenska: Kommando att skicka till LMS (p0 i CLI-dokumentationen).
- Granskad svenska: Kommando som skickas till LMS (p0 i dokumentationen för kommandoradsgränssnittet).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Skriver ut CLI på svenska och gör syntaxen naturlig.

### 13317. `component::squeezebox::services::call_method::fields::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13318. `component::squeezebox::services::call_method::fields::parameters::description`
- Engelska: Array of additional parameters to pass to LMS (p1, ..., pN in the CLI documentation).
- Befintlig svenska: Matris med ytterligare parametrar att skicka till LMS (p1, …, pN i CLI-dokumentationen).
- Granskad svenska: Lista med ytterligare parametrar att skicka till LMS (p1, …, pN i dokumentationen för kommandoradsgränssnittet).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Lista” är tydligare än ”matris” för en array med parametrar; skriver ut CLI på svenska.

### 13319. `component::squeezebox::services::call_method::fields::parameters::name`
- Engelska: Parameters
- Befintlig svenska: Parametrar
- Granskad svenska: Parametrar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13320. `component::squeezebox::services::call_method::name`
- Engelska: Call method
- Befintlig svenska: Anropa metod
- Granskad svenska: Anropa metod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13321. `component::squeezebox::services::call_query::description`
- Engelska: Calls a custom Squeezebox JSONRPC API. Result will be stored in 'query_result' attribute of the Squeezebox entity.
- Befintlig svenska: Anropar ett anpassat API för Squeezebox JSON-RPC. Resultatet lagras i attributet ”query_result” för Squeezebox-entiteten.
- Granskad svenska: Anropar ett anpassat API för Squeezebox JSON-RPC. Resultatet lagras i attributet ”query_result” för Squeezebox-entiteten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13322. `component::squeezebox::services::call_query::fields::command::description`
- Engelska: Command to pass to LMS (p0 in the CLI documentation).
- Befintlig svenska: Kommando att skicka till LMS (p0 i CLI-dokumentationen).
- Granskad svenska: Kommando som skickas till LMS (p0 i dokumentationen för kommandoradsgränssnittet).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras med ägartexten så referensvärdet är identiskt.

### 13323. `component::squeezebox::services::call_query::fields::command::name`
- Engelska: Command
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13324. `component::squeezebox::services::call_query::fields::parameters::description`
- Engelska: Array of additional parameters to pass to LMS (p1, ..., pN in the CLI documentation).
- Befintlig svenska: Matris med ytterligare parametrar att skicka till LMS (p1, …, pN i CLI-dokumentationen).
- Granskad svenska: Lista med ytterligare parametrar att skicka till LMS (p1, …, pN i dokumentationen för kommandoradsgränssnittet).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Uppdateras med ägartexten så referensvärdet är identiskt.

### 13325. `component::squeezebox::services::call_query::fields::parameters::name`
- Engelska: Parameters
- Befintlig svenska: Parametrar
- Granskad svenska: Parametrar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13326. `component::squeezebox::services::call_query::name`
- Engelska: Call query
- Befintlig svenska: Kör fråga
- Granskad svenska: Kör fråga
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13327. `component::starline::services::set_scan_interval::description`
- Engelska: Sets the update frequency for entities.
- Befintlig svenska: Ställer in uppdateringsfrekvensen för entiteter.
- Granskad svenska: Ställer in uppdateringsfrekvensen för entiteter.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13328. `component::starline::services::set_scan_interval::fields::scan_interval::description`
- Engelska: Update frequency.
- Befintlig svenska: Uppdateringsintervall.
- Granskad svenska: Uppdateringsintervall.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13329. `component::starline::services::set_scan_interval::fields::scan_interval::name`
- Engelska: Scan interval
- Befintlig svenska: Skanningsintervall
- Granskad svenska: Skanningsintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13330. `component::starline::services::set_scan_interval::name`
- Engelska: Set scan interval
- Befintlig svenska: Ställ in skanningsintervall
- Granskad svenska: Ställ in skanningsintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13331. `component::starline::services::set_scan_obd_interval::description`
- Engelska: Sets the update frequency for OBD information.
- Befintlig svenska: Ställer in uppdateringsfrekvensen för OBD-information.
- Granskad svenska: Ställer in uppdateringsfrekvensen för OBD-information.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13332. `component::starline::services::set_scan_obd_interval::fields::scan_interval::description`
- Engelska: Update frequency.
- Befintlig svenska: Uppdateringsintervall.
- Granskad svenska: Uppdateringsintervall.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13333. `component::starline::services::set_scan_obd_interval::fields::scan_interval::name`
- Engelska: Scan interval
- Befintlig svenska: Skanningsintervall
- Granskad svenska: Skanningsintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13334. `component::starline::services::set_scan_obd_interval::name`
- Engelska: Set scan OBD interval
- Befintlig svenska: Ställ in skanningsintervall för OBD
- Granskad svenska: Ställ in skanningsintervall för OBD
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13335. `component::starline::services::update_state::description`
- Engelska: Fetches the last state of the devices from the StarLine server.
- Befintlig svenska: Hämtar det senaste tillståndet för enheterna från StarLine-servern.
- Granskad svenska: Hämtar det senaste tillståndet för enheterna från StarLine-servern.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13336. `component::starline::services::update_state::name`
- Engelska: Update state
- Befintlig svenska: Uppdatera tillstånd
- Granskad svenska: Uppdatera tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13337. `component::streamlabswater::services::set_away_mode::description`
- Engelska: Sets the home/away mode for a Streamlabs Water Monitor.
- Befintlig svenska: Ställer in hemma/borta-läget för en Streamlabs Water Monitor.
- Granskad svenska: Ställer in hemma/borta-läget för en Streamlabs Water Monitor.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13338. `component::streamlabswater::services::set_away_mode::fields::away_mode::description`
- Engelska: Home or away.
- Befintlig svenska: Hemma eller borta.
- Granskad svenska: Hemma eller borta.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13339. `component::streamlabswater::services::set_away_mode::fields::away_mode::name`
- Engelska: Away mode
- Befintlig svenska: Bortaläge
- Granskad svenska: Bortaläge
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13340. `component::streamlabswater::services::set_away_mode::name`
- Engelska: Set away mode
- Befintlig svenska: Ställ in bortaläge
- Granskad svenska: Ställ in bortaläge
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13341. `component::subaru::services::unlock_specific_door::description`
- Engelska: Unlocks the driver door, all doors, or the tailgate.
- Befintlig svenska: Låser upp förardörren, alla dörrar eller bakluckan.
- Granskad svenska: Låser upp förardörren, alla dörrar eller bakluckan.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13342. `component::subaru::services::unlock_specific_door::fields::door::description`
- Engelska: The specific door(s) to unlock.
- Befintlig svenska: Vilken eller vilka dörrar som ska låsas upp.
- Granskad svenska: Vilken eller vilka dörrar som ska låsas upp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13343. `component::subaru::services::unlock_specific_door::fields::door::name`
- Engelska: Door
- Befintlig svenska: Dörr
- Granskad svenska: Dörr
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13344. `component::subaru::services::unlock_specific_door::name`
- Engelska: Unlock specific door
- Befintlig svenska: Lås upp specifik dörr
- Granskad svenska: Lås upp valda dörrar eller baklucka
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Täcker både dörrvalen och bakluckan som tjänsten kan låsa upp.

### 13345. `component::surepetcare::services::set_lock_state::description`
- Engelska: Sets lock state.
- Befintlig svenska: Ställer in låsläge.
- Granskad svenska: Ställer in låsläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13346. `component::surepetcare::services::set_lock_state::fields::flap_id::description`
- Engelska: Flap ID to lock/unlock.
- Befintlig svenska: Luck-ID att låsa/låsa upp.
- Granskad svenska: ID för luckan som ska låsas eller låsas upp.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att ID:t hör till husdjursluckan.

### 13347. `component::surepetcare::services::set_lock_state::fields::flap_id::name`
- Engelska: Flap ID
- Befintlig svenska: Luck-ID
- Granskad svenska: Luckans ID
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare svensk fältetikett.

### 13348. `component::surepetcare::services::set_lock_state::fields::lock_state::description`
- Engelska: New lock state.
- Befintlig svenska: Nytt låsläge.
- Granskad svenska: Nytt låsläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13349. `component::surepetcare::services::set_lock_state::fields::lock_state::name`
- Engelska: Lock state
- Befintlig svenska: Låsläge
- Granskad svenska: Låsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13350. `component::surepetcare::services::set_lock_state::name`
- Engelska: Set lock state
- Befintlig svenska: Ställ in låsläge
- Granskad svenska: Ställ in låsläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13351. `component::surepetcare::services::set_pet_location::description`
- Engelska: Sets pet location.
- Befintlig svenska: Anger var husdjuret befinner sig.
- Granskad svenska: Anger var husdjuret befinner sig.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13352. `component::surepetcare::services::set_pet_location::fields::location::description`
- Engelska: Pet location (Inside or Outside).
- Befintlig svenska: Husdjurets plats (inomhus eller utomhus).
- Granskad svenska: Var husdjuret befinner sig (inomhus eller utomhus).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör beskrivningen naturlig och tydlig.

### 13353. `component::surepetcare::services::set_pet_location::fields::location::name`
- Engelska: Location
- Befintlig svenska: Plats
- Granskad svenska: Plats
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13354. `component::surepetcare::services::set_pet_location::fields::pet_name::description`
- Engelska: Name of pet.
- Befintlig svenska: Husdjurets namn.
- Granskad svenska: Husdjurets namn.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13355. `component::surepetcare::services::set_pet_location::fields::pet_name::name`
- Engelska: Pet name
- Befintlig svenska: Namn på husdjuret
- Granskad svenska: Husdjurets namn
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Följer naturlig svensk ordföljd.

### 13356. `component::surepetcare::services::set_pet_location::name`
- Engelska: Set pet location
- Befintlig svenska: Ange husdjurets plats
- Granskad svenska: Ange husdjurets plats
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13357. `component::switcher_kis::services::set_auto_off::description`
- Engelska: Updates Switcher device auto-off setting.
- Befintlig svenska: Uppdaterar Switcher-enhetens inställning för automatisk avstängning.
- Granskad svenska: Uppdaterar Switcher-enhetens inställning för automatisk avstängning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13238: `component::snips::services::say_action::name` — `Say action` → `Säg och invänta svar`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13266: `component::sonos::services::restore::fields::entity_id::description` — `Name of entity that will be restored.` → `Namnet på den entitet som ska återställas.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13267: `component::sonos::services::restore::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13276: `component::sonos::services::snapshot::fields::entity_id::description` — `Name of entity that will be snapshot.` → `Namn på entiteten som en ögonblicksbild ska tas av.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13277: `component::sonos::services::snapshot::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53422 poster (0 nya och 120 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `dc9a541476080f1fd2b3f34c51bf4f18455592b2395f2490a26acb5c5ebec39e`.

Nästa position: **13358**. Core-granskningen fortsätter; omfattningen är inte färdig.
