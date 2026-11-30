# Home Assistant Core, batch 119: position 14918–15037

## Omfattning och verifiering

Samtliga 120 nycklar granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. Intervallet innehåller 106 direkta källmatchningar, 10 referenser och 4 historiska poster utan aktiv källväg. Alla fyra saknade källvägar fanns redan i tidigare rapporter. Åtta nycklar hade tidigare rapportspår totalt; bland 116 aktiva strängar är 112 nygranskade och fyra tidigare dokumenterade. Samtliga tio referenser matchar sina fyra ägare. Platshållare 120/120, tomma 0 och pluralposter 0. 47 ändringar sparades och API-lästes tillbaka.

## Ändringar sparade i Lokalise

### `component::siren::services::turn_on::name`
- Engelska: Turn on siren
- Före: Slå på siren
- Efter: Slå på sirenen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::persistent_notification::services::create::fields::notification_id::description`
- Engelska: ID of the notification. This new notification will overwrite an existing notification with the same ID.
- Före: Aviserings-ID. Denna nya avisering kommer att skriva över en befintlig avisering med samma ID.
- Efter: Aviseringens ID. En ny avisering med samma ID ersätter den befintliga.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::persistent_notification::services::dismiss::name`
- Engelska: Dismiss persistent notification
- Före: Avfärda
- Efter: Ta bort beständig avisering
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::persistent_notification::services::dismiss_all::description`
- Engelska: Deletes all persistent notifications from the notifications panel.
- Före: Tar bort alla aviseringar från aviseringspanelen.
- Efter: Tar bort alla beständiga aviseringar från aviseringspanelen.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::persistent_notification::services::dismiss_all::name`
- Engelska: Dismiss all persistent notifications
- Före: Avfärda alla
- Efter: Ta bort alla beständiga aviseringar
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::logger::selector::level::options::critical`
- Engelska: Critical
- Före: Kritiska
- Efter: Kritiskt fel
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::logger::selector::level::options::fatal`
- Engelska: Fatal
- Före: Dödliga
- Efter: Fatalt fel
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::logger::services::set_default_level::name`
- Engelska: Set logger default level
- Före: Ställ in standardnivå
- Efter: Ange standardloggnivå
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::logger::services::set_level::name`
- Engelska: Set logger level
- Före: Ställ in nivå
- Efter: Ange loggnivå
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::selector::enqueue::options::replace`
- Engelska: Play now and clear queue
- Före: Tömmer kön och spelar nu
- Efter: Spela upp nu och töm kön
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::selector::repeat::options::all`
- Engelska: Repeat all
- Före: Upprepa alla
- Efter: Upprepa alla spår
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::selector::repeat::options::one`
- Engelska: Repeat one
- Före: Upprepa en
- Efter: Upprepa ett spår
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::clear_playlist::description`
- Engelska: Removes all items from a media player's playlist.
- Före: Tar bort alla objekt från spellistan.
- Efter: Tar bort alla objekt från mediaspelarens spellista.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::clear_playlist::name`
- Engelska: Clear media player playlist
- Före: Rensa spellista
- Efter: Rensa mediaspelarens spellista
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::join::fields::group_members::description`
- Engelska: The players which will be synced with the playback specified in 'Targets'.
- Före: De spelare som kommer att synkroniseras med den uppspelning som anges i `Targets`.
- Efter: De spelare som ska synkroniseras med uppspelningen på målenheterna.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::join::name`
- Engelska: Join media players
- Före: Anslut mediaspelare
- Efter: Gruppera mediaspelare
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_next_track::name`
- Engelska: Next track
- Före: Nästa
- Efter: Nästa spår
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_pause::description`
- Engelska: Pauses playback on a media player.
- Före: Pausar.
- Efter: Pausar uppspelningen på en mediaspelare.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_pause::name`
- Engelska: Pause media
- Före: Pausa media
- Efter: Pausa uppspelningen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_play_pause::description`
- Engelska: Toggles play/pause on a media player.
- Före: Växlar mellan uppspelning/paus på en mediespelare.
- Efter: Växlar mediaspelaren mellan uppspelning och paus.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_play_pause::name`
- Engelska: Play/Pause media
- Före: Spela/Pausa media
- Efter: Spela upp eller pausa media
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_seek::description`
- Engelska: Allows you to go to a different part of the media that is currently playing on a media player.
- Före: Gör att du kan hoppa till en annan del av det media som för närvarande spelas upp i en mediaspelare.
- Efter: Gör det möjligt att hoppa till en annan del av mediet som spelas upp på mediaspelaren.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_seek::fields::seek_position::description`
- Engelska: Target position in the currently playing media. The format is platform dependent.
- Före: Målposition i det media som för närvarande spelas upp. Formatet är plattformsberoende.
- Efter: Målposition i mediet som spelas upp. Formatet beror på plattformen.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_seek::name`
- Engelska: Seek media
- Före: Sök media
- Efter: Hoppa till position i media
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::media_stop::name`
- Engelska: Stop media
- Före: Stoppa media
- Efter: Stoppa uppspelningen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::play_media::description`
- Engelska: Starts playing specified media on a media player.
- Före: Startar uppspelning av angivet media.
- Efter: Startar uppspelning av angivet innehåll på en mediaspelare.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::play_media::fields::announce::name`
- Engelska: Announce
- Före: Meddela
- Efter: Spela upp som avisering
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::play_media::fields::enqueue::name`
- Engelska: Enqueue
- Före: Köa
- Efter: Lägg till i kön
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::repeat_set::description`
- Engelska: Sets the repeat mode of a media player.
- Före: Ställer in repeat-läge.
- Efter: Ställer in mediaspelarens upprepningsläge.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::repeat_set::name`
- Engelska: Set media player repeat
- Före: Ställ in repeat
- Efter: Ställ in upprepning
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::select_source::name`
- Engelska: Select media player source
- Före: Välj källa
- Efter: Välj mediaspelarens källa
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::shuffle_set::fields::shuffle::name`
- Engelska: Shuffle mode
- Före: Shuffle-läge
- Efter: Slumpvis uppspelning
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::toggle::description`
- Engelska: Toggles a media player on/off.
- Före: Slår på/av en mediaspelare.
- Efter: Slår på eller av mediaspelaren.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::toggle::name`
- Engelska: Toggle media player
- Före: Växla mediaspelare
- Efter: Slå på eller av mediaspelaren
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::turn_off::name`
- Engelska: Turn off media player
- Före: Slå av mediaspelare
- Efter: Slå av mediaspelaren
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::turn_on::name`
- Engelska: Turn on media player
- Före: Slå på mediaspelare
- Efter: Slå på mediaspelaren
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::unjoin::name`
- Engelska: Unjoin media player
- Före: Avgruppera mediaspelare
- Efter: Ta bort mediaspelaren från gruppen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::volume_down::name`
- Engelska: Turn down media player volume
- Före: Sänk volym
- Efter: Sänk volymen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::volume_mute::name`
- Engelska: Mute/unmute media player
- Före: Ljud av/på
- Efter: Slå på eller av ljudet
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::volume_set::fields::volume_level::description`
- Engelska: The volume. 0 is inaudible, 1 is the maximum volume.
- Före: Volymen. 0 är ohörbart, 1 är maximal volym.
- Efter: Volymen. 0 innebär att ljudet inte hörs och 1 är den högsta volymen.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::media_player::services::volume_up::name`
- Engelska: Turn up media player volume
- Före: Höj volym
- Efter: Höj volymen
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_away::description`
- Engelska: Arms an alarm in the away mode.
- Före: Aktiverar ett larm i bortaläge.
- Efter: Aktiverar larmet i bortaläge.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_custom_bypass::description`
- Engelska: Arms an alarm while allowing to bypass a custom area.
- Före: Aktiverar ett larm samtidigt som det går att förbikoppla ett anpassat område.
- Efter: Aktiverar larmet och gör det möjligt att förbikoppla ett anpassat område.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_home::description`
- Engelska: Arms an alarm in the home mode.
- Före: Aktiverar ett larm i hemmaläge.
- Efter: Aktiverar larmet i hemmaläge.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_night::description`
- Engelska: Arms an alarm in the night mode.
- Före: Aktiverar ett larm i nattläge.
- Efter: Aktiverar larmet i nattläge.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_vacation::description`
- Engelska: Arms an alarm in the vacation mode.
- Före: Larmar ett larm i semesterläge.
- Efter: Aktiverar larmet i semesterläge.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

### `component::alarm_control_panel::services::alarm_arm_custom_bypass::fields::code::description`
- Engelska: Code to arm the alarm.
- Före: Kod för att larma på larmet.
- Efter: Kod för att aktivera larmet.
- Motivering: Rättar betydelse, terminologi eller den saknade kontexten i den engelska källtexten.

## Granskade nycklar utan ändring

- `component::persistent_notification::services::create::description` — `Shows a persistent notification on the notifications panel.` → `Visar en avisering på aviseringspanelen.`
- `component::persistent_notification::services::create::fields::message::description` — `Message body of the notification.` → `Aviseringens meddelandetext.`
- `component::persistent_notification::services::create::fields::message::name` — `Message` → `Meddelande`
- `component::persistent_notification::services::create::fields::notification_id::name` — `Notification ID` → `Aviserings-ID`
- `component::persistent_notification::services::create::fields::title::description` — `Optional title of the notification.` → `Valfri rubrik för aviseringen.`
- `component::persistent_notification::services::create::fields::title::name` — `Title` → `Rubrik`
- `component::persistent_notification::services::create::name` — `Create persistent notification` → `Skapa en beständig avisering`
- `component::persistent_notification::services::dismiss::description` — `Deletes a persistent notification from the notifications panel.` → `Tar bort en beständig avisering från aviseringspanelen.`
- `component::persistent_notification::services::dismiss::fields::notification_id::description` — `ID of the notification to be deleted.` → `ID för aviseringen som ska tas bort.`
- `component::persistent_notification::services::dismiss::fields::notification_id::name` — `Notification ID` → `Aviserings-ID`
- `component::logger::selector::level::options::debug` — `Debug` → `Felsökning`
- `component::logger::selector::level::options::error` — `Error` → `Fel`
- `component::logger::selector::level::options::info` — `Info` → `Information`
- `component::logger::selector::level::options::warning` — `Warning` → `Varning`
- `component::logger::services::set_default_level::description` — `Sets the default log level for integrations.` → `Ställer in standardloggnivån för integrationer.`
- `component::logger::services::set_default_level::fields::level::description` — `Default severity level for all integrations.` → `Ställer in standardloggnivån för alla integrationer.`
- `component::logger::services::set_default_level::fields::level::name` — `Level` → `Nivå`
- `component::logger::services::set_level::description` — `Sets the log level for one or more integrations.` → `Ställer in loggnivån för en eller flera integrationer.`
- `component::media_player::selector::enqueue::options::add` — `Add to queue` → `Lägg till i kön`
- `component::media_player::selector::enqueue::options::next` — `Play next` → `Spela nästa`
- `component::media_player::selector::enqueue::options::play` — `Play` → `Spela`
- `component::media_player::selector::repeat::options::off` — `Off` → `Av`
- `component::media_player::services::join::description` — `Groups media players together for synchronous playback. Only works on supported multiroom audio systems.` → `Grupperar mediaspelare för synkroniserad uppspelning. Fungerar endast på de multiroom-ljudsystem som stöds.`
- `component::media_player::services::join::fields::group_members::name` — `Group members` → `Gruppmedlemmar`
- `component::media_player::services::media_next_track::description` — `Selects the next track on a media player.` → `Väljer nästa spår.`
- `component::media_player::services::media_play::description` — `Starts playback on a media player.` → `Startar uppspelning på en mediaspelare.`
- `component::media_player::services::media_play::name` — `Play media` → `Spela media`
- `component::media_player::services::media_previous_track::description` — `Selects the previous track on a media player.` → `Väljer föregående spår på en mediaspelare.`
- `component::media_player::services::media_previous_track::name` — `Previous track` → `Föregående spår`
- `component::media_player::services::media_seek::fields::seek_position::name` — `Position` → `Position`
- `component::media_player::services::media_stop::description` — `Stops playback on a media player.` → `Stoppar uppspelning på en mediaspelare.`
- `component::media_player::services::play_media::fields::announce::description` — `If the media should be played as an announcement.` → `Om mediet ska spelas upp som ett tillkännagivande.`
- `component::media_player::services::play_media::fields::enqueue::description` — `If the content should be played now or be added to the queue.` → `Om innehållet ska spelas upp nu eller läggas till i kön.`
- `component::media_player::services::play_media::fields::media_content_id::description` — `The ID of the content to play. Platform dependent.` → `ID för det innehåll som ska spelas upp. Beroende på plattform.`
- `component::media_player::services::play_media::fields::media_content_id::name` — `Content ID` → `Innehålls-ID`
- `component::media_player::services::play_media::fields::media_content_type::description` — `The type of the content to play, such as image, music, tv show, video, episode, channel, or playlist.` → `Typ av innehåll som ska spelas upp. Till exempel bild, musik, tv-program, video, avsnitt, kanal eller spellista.`
- `component::media_player::services::play_media::fields::media_content_type::name` — `Content type` → `Innehållstyp`
- `component::media_player::services::play_media::name` — `Play specified media` → `Spela upp angiven media`
- `component::media_player::services::repeat_set::fields::repeat::description` — `Whether the media (one or all) should be played in a loop or not.` → `Anger om media (en eller alla) ska spelas upp i en loop eller inte.`
- `component::media_player::services::repeat_set::fields::repeat::name` — `Repeat mode` → `Upprepningsläge`
- `component::media_player::services::select_sound_mode::description` — `Selects a specific sound mode of a media player.` → `Väljer ett ljudläge.`
- `component::media_player::services::select_sound_mode::fields::sound_mode::description` — `Name of the sound mode to switch to.` → `Namn på det ljudläge som du vill växla till.`
- `component::media_player::services::select_sound_mode::fields::sound_mode::name` — `Sound mode` → `Ljudläge`
- `component::media_player::services::select_sound_mode::name` — `Select media player sound mode` → `Välj ljudläge`
- `component::media_player::services::select_source::description` — `Sends a media player the command to change the input source.` → `Skickar ett kommando till mediaspelaren om att byta ingångskälla.`
- `component::media_player::services::select_source::fields::source::description` — `Name of the source to switch to. Platform dependent.` → `Namnet på källan som du vill växla till. Plattformsberoende.`
- `component::media_player::services::select_source::fields::source::name` — `Source` → `Källa`
- `component::media_player::services::shuffle_set::description` — `Enables or disables the shuffle mode of a media player.` → `Aktiverar eller avaktiverar slumpvis uppspelning.`
- `component::media_player::services::shuffle_set::fields::shuffle::description` — `Whether the media should be played in randomized order or not.` → `Anger om media ska spelas upp i slumpmässig ordning eller inte.`
- `component::media_player::services::shuffle_set::name` — `Set media player shuffle` → `Ställ in slumpvis uppspelning`
- `component::media_player::services::turn_off::description` — `Turns off the power of a media player.` → `Stänger av mediaspelaren`
- `component::media_player::services::turn_on::description` — `Turns on the power of a media player.` → `Slår på mediaspelaren`
- `component::media_player::services::unjoin::description` — `Removes a media player from a group. Only works on platforms which support player groups.` → `Tar bort spelaren från en grupp. Fungerar endast på plattformar som stöder spelargrupper.`
- `component::media_player::services::volume_down::description` — `Turns down the volume of a media player.` → `Sänker volymen.`
- `component::media_player::services::volume_mute::description` — `Mutes or unmutes a media player.` → `Slår på eller stänger av ljudet för mediaspelaren.`
- `component::media_player::services::volume_mute::fields::is_volume_muted::description` — `Defines whether or not it is muted.` → `Anger om ljudet är påslaget eller avstängt.`
- `component::media_player::services::volume_mute::fields::is_volume_muted::name` — `Muted` → `Ljud avstängt`
- `component::media_player::services::volume_set::description` — `Sets the volume level of a media player.` → `Ställer in volymnivån.`
- `component::media_player::services::volume_set::fields::volume_level::name` — `Level` → `Nivå`
- `component::media_player::services::volume_set::name` — `Set media player volume` → `Ställ in volym`
- `component::media_player::services::volume_up::description` — `Turns up the volume of a media player.` → `Höjer volymen.`
- `component::alarm_control_panel::services::alarm_arm_away::fields::code::description` — `Code to arm the alarm.` → `Kod för att aktivera larmet.`
- `component::alarm_control_panel::services::alarm_arm_away::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_arm_away::name` — `Arm alarm away` → `Larma på i bortaläge`
- `component::alarm_control_panel::services::alarm_arm_custom_bypass::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_arm_custom_bypass::name` — `Arm alarm with custom bypass` → `Larma på med anpassad förbikoppling`
- `component::alarm_control_panel::services::alarm_arm_home::fields::code::description` — `Code to arm the alarm.` → `Kod för att aktivera larmet.`
- `component::alarm_control_panel::services::alarm_arm_home::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_arm_home::name` — `Arm alarm home` → `Larma på i hemmaläge`
- `component::alarm_control_panel::services::alarm_arm_night::fields::code::description` — `Code to arm the alarm.` → `Kod för att aktivera larmet.`
- `component::alarm_control_panel::services::alarm_arm_night::fields::code::name` — `Code` → `Kod`
- `component::alarm_control_panel::services::alarm_arm_night::name` — `Arm alarm night` → `Larma på i nattläge`
- `component::alarm_control_panel::services::alarm_arm_vacation::fields::code::description` — `Code to arm the alarm.` → `Kod för att aktivera larmet.`

## Äldre poster utan aktiv källväg

- Position 14979: `component::media_player::services::play_media::fields::media_content_id::description` — `The ID of the content to play. Platform dependent.` → `ID för det innehåll som ska spelas upp. Beroende på plattform.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i aktuell Core-revision.
- Position 14980: `component::media_player::services::play_media::fields::media_content_id::name` — `Content ID` → `Innehålls-ID`. Tidigare rapporterad; ingen aktiv motsvarande leaf i aktuell Core-revision.
- Position 14981: `component::media_player::services::play_media::fields::media_content_type::description` — `The type of the content to play, such as image, music, tv show, video, episode, channel, or playlist.` → `Typ av innehåll som ska spelas upp. Till exempel bild, musik, tv-program, video, avsnitt, kanal eller spellista.`. Tidigare rapporterad; ingen aktiv motsvarande leaf i aktuell Core-revision.
- Position 14982: `component::media_player::services::play_media::fields::media_content_type::name` — `Content type` → `Innehållstyp`. Tidigare rapporterad; ingen aktiv motsvarande leaf i aktuell Core-revision.

## Verktyg och fortsatt QA

`svlang skrivregler` rapporterade inga fel; de 47 ändrade strängarna fick i genomsnitt 10,0/10 i naturlighetskontrollen. Hunspell-SV flaggade `intent-skriptet` och `multiroom-ljudsystem`; orden och böjningarna lades till med källspår och regressionstester. 11 tester och 10 deltester passerade.

Fyra gamla nycklar om media content ID/type saknar aktiv källväg men finns i tidigare underlag. Ingen liknande aktiv text kan användas som säker ersättning; de lämnas som tydligt rapporterade uppföljningsposter.

## TMX och fortsättning

Kanonisk TMX före batchen: 54 653 poster, SHA-256 `f63b472267ac156d89880605d5cda123c56de6579643d3beef7b294aacfce5be`. Efter append: 54765 poster, 112 nya och 8 befintliga poster uppdaterade/återverifierade; SHA-256 `20fa1fc43feb3d00b63fb0adeb7c175a3fd1747e9087c2dca08fb0f772250501`. Nästa position: **15038**. `is_reviewed`-flaggan går inte att sätta via Lokalise-API:t (HTTP 403 i tidigare försök); alla faktiska textändringar är däremot sparade och GET-lästa tillbaka. Core-granskningen fortsätter.
