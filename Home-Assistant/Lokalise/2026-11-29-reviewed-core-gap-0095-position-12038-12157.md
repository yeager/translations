# Home Assistant Core, batch 95: position 12038–12157

## Omfattning och verifiering

120 rader livegranskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 87 direkta källmatchningar, sju referensrader och 26 historiska nycklar utan aktuell källväg. Alla 120 rader har rapporthistorik; de 26 äldre posterna hålls åtskilda från aktuell Core-källtext.

28 aktuella översättningar ändrades och API-lästes tillbaka; 66 aktuella värden behölls. Alla sju referenskanter matchar engelska och svenska livevärden mot 13 mål. Platshållare 120/120, tomma mål 0, pluraler 0. `svlang` rapporterade inga skrivregelfel eller anglicismer. Hunspell-sv fick svenska sammansättningar och produktnamn med regressioner; 20/20 tester passerade.

## Aktuella nycklar

### `component::elkm1::services::sensor_counter_refresh::name`
- Befintlig svenska: Uppdatera sensorräknare
- Granskad svenska: Uppdatera sensorräknarens värde
- Ändring sparad och API-verifierad.
- Kommentar: Anger att det är sensorräknarens värde som uppdateras.

### `component::elkm1::services::sensor_counter_set::description`
- Befintlig svenska: Ställer in värdet på en räknare på panelen.
- Granskad svenska: Ställer in räknarens värde på panelen.
- Ändring sparad och API-verifierad.
- Kommentar: Tar bort den upprepade prepositionen och bevarar funktionen.

### `component::elkm1::services::sensor_counter_set::fields::value::description`
- Befintlig svenska: Värde att ställa räknaren på.
- Granskad svenska: Värde som räknaren ska ställas in på.
- Ändring sparad och API-verifierad.
- Kommentar: Naturligare formulering av värdet som ska anges.

### `component::elkm1::services::sensor_counter_set::fields::value::name`
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_counter_set::name`
- Befintlig svenska: Ställ in sensorräknare
- Granskad svenska: Ställ in sensorräknarens värde
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar att tjänsten ställer in räknarens värde.

### `component::elkm1::services::sensor_zone_bypass::description`
- Befintlig svenska: Förbikopplar en zon.
- Granskad svenska: Förbikopplar en zon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_zone_bypass::fields::code::description`
- Befintlig svenska: Larmkod för att tillåta förbikoppling av zonen.
- Granskad svenska: Larmkod för att tillåta förbikoppling av zonen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_zone_bypass::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_zone_bypass::name`
- Befintlig svenska: Förbikoppling av sensorzon
- Granskad svenska: Förbikoppling av sensorzon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_zone_trigger::description`
- Befintlig svenska: Utlöser zonen.
- Granskad svenska: Utlöser zonen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_zone_trigger::name`
- Befintlig svenska: Utlös sensorzon
- Granskad svenska: Utlös sensorzon
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::set_time::description`
- Befintlig svenska: Ställer in tiden för panelen.
- Granskad svenska: Ställer in tiden för panelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::set_time::fields::prefix::description`
- Befintlig svenska: Prefix för panelen.
- Granskad svenska: Prefix för panelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::set_time::fields::prefix::name`
- Befintlig svenska: Prefix
- Granskad svenska: Prefix
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::set_time::name`
- Befintlig svenska: Ställ in tid
- Granskad svenska: Ställ in tid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_phrase::description`
- Befintlig svenska: Läser upp en fras. Se listan över fraser i dokumentationen för Elk-M1:s ASCII-protokoll.
- Granskad svenska: Läser upp en fras. Se listan över fraser i dokumentationen för Elk-M1:s ASCII-protokoll.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_phrase::fields::number::description`
- Befintlig svenska: Frasnummer som ska läsas upp.
- Granskad svenska: Numret på frasen som ska läsas upp.
- Ändring sparad och API-verifierad.
- Kommentar: Gör det tydligt att det är numret på frasen som läses upp.

### `component::elkm1::services::speak_phrase::fields::number::name`
- Befintlig svenska: Frasnummer
- Granskad svenska: Frasnummer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_phrase::fields::prefix::description`
- Befintlig svenska: Prefix för att identifiera panelen när flera paneler är konfigurerade.
- Granskad svenska: Prefix för att identifiera panelen när flera paneler är konfigurerade.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_phrase::fields::prefix::name`
- Befintlig svenska: Prefix
- Granskad svenska: Prefix
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_phrase::name`
- Befintlig svenska: Läs upp fras
- Granskad svenska: Läs upp fras
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::description`
- Befintlig svenska: Läser upp ett ord. Se listan över ord i dokumentationen för Elk-M1:s ASCII-protokoll.
- Granskad svenska: Läser upp ett ord. Se listan över ord i dokumentationen för Elk-M1:s ASCII-protokoll.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::fields::number::description`
- Befintlig svenska: Ordnummer som ska läsas upp.
- Granskad svenska: Ordnummer som ska läsas upp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::fields::number::name`
- Befintlig svenska: Ordnummer
- Granskad svenska: Ordnummer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::fields::prefix::description`
- Befintlig svenska: Prefix för att identifiera panelen när flera paneler är konfigurerade.
- Granskad svenska: Prefix för att identifiera panelen när flera paneler är konfigurerade.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::fields::prefix::name`
- Befintlig svenska: Prefix
- Granskad svenska: Prefix
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::speak_word::name`
- Befintlig svenska: Läs upp ord
- Granskad svenska: Läs upp ord
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::environment_canada::services::set_radar_type::description`
- Befintlig svenska: Ställer in vilken typ av radarbild som ska hämtas.
- Granskad svenska: Ställer in vilken typ av radarbild som ska hämtas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::environment_canada::services::set_radar_type::fields::radar_type::description`
- Befintlig svenska: Typ av radarbild som ska visas.
- Granskad svenska: Typ av radarbild som ska visas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::environment_canada::services::set_radar_type::fields::radar_type::name`
- Befintlig svenska: Radartyp
- Granskad svenska: Radartyp
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::environment_canada::services::set_radar_type::name`
- Befintlig svenska: Ställ in radartyp
- Granskad svenska: Ställ in radartyp
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::alarm_keypress::description`
- Befintlig svenska: Skickar anpassade knapptryckningar till larmet.
- Granskad svenska: Skickar anpassade knapptryckningar till larmet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::alarm_keypress::fields::keypress::description`
- Befintlig svenska: Sträng att skicka till larmpanelen (1-6 tecken).
- Granskad svenska: Knappsekvens att skicka till larmpanelen (1–6 tecken).
- Ändring sparad och API-verifierad.
- Kommentar: Fältet innehåller en sekvens av knapptryckningar; svensk stavning och intervalltypografi rättade.

### `component::envisalink::services::alarm_keypress::fields::keypress::name`
- Befintlig svenska: Knapptryckning
- Granskad svenska: Knappsekvens
- Ändring sparad och API-verifierad.
- Kommentar: ”Knappsekvens” beskriver bättre en sträng med 1–6 knapptecken.

### `component::envisalink::services::alarm_keypress::name`
- Befintlig svenska: Larmknapptryckning
- Granskad svenska: Larmknappsekvens
- Ändring sparad och API-verifierad.
- Kommentar: Tydligare tjänsteetikett för att skicka en knappsekvens till larmet.

### `component::envisalink::services::invoke_custom_function::description`
- Befintlig svenska: Gör det möjligt för användare med DSC-paneler att aktivera en PGM-utgång (1–4). Observera att larmpanelens parameter "code" måste anges för att detta ska fungera.
- Granskad svenska: Gör det möjligt för användare med DSC-paneler att aktivera en PGM-utgång (1–4). Observera att larmpanelens parameter "code" måste anges för att detta ska fungera.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::invoke_custom_function::fields::partition::description`
- Befintlig svenska: Partition på larmpanelen där PGM-utgången ska aktiveras. Vanligen är det "1".
- Granskad svenska: Partition på larmpanelen där PGM-utgången ska aktiveras. Vanligen är det "1".
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::invoke_custom_function::fields::partition::name`
- Befintlig svenska: Partition
- Granskad svenska: Partition
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::invoke_custom_function::fields::pgm::description`
- Befintlig svenska: PGM-numret som ska aktiveras på larmpanelen.
- Granskad svenska: PGM-numret som ska aktiveras på larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::invoke_custom_function::fields::pgm::name`
- Befintlig svenska: PGM
- Granskad svenska: PGM
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::envisalink::services::invoke_custom_function::name`
- Befintlig svenska: Anropa anpassad funktion
- Granskad svenska: Anropa anpassad funktion
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::epson::services::select_cmode::description`
- Befintlig svenska: Väljer färgläge för Epson-projektorn.
- Granskad svenska: Väljer färgläge för Epson-projektorn.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::epson::services::select_cmode::fields::cmode::description`
- Befintlig svenska: Namn på färgläge.
- Granskad svenska: Namn på färgläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::epson::services::select_cmode::fields::cmode::name`
- Befintlig svenska: Färgläge
- Granskad svenska: Färgläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::epson::services::select_cmode::name`
- Befintlig svenska: Välj färgläge
- Granskad svenska: Välj färgläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::description`
- Befintlig svenska: Ställer in ett systems läge, antingen på obestämd tid eller fram till en angiven sluttid, varefter det återgår till `Auto`. Alla system stöder inte alla lägen.
- Granskad svenska: Ställer in ett systems läge, antingen på obestämd tid eller fram till en angiven sluttid, varefter det återgår till `Auto`. Alla system stöder inte alla lägen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::fields::duration::description`
- Befintlig svenska: Varaktighet i timmar. Används endast i läget `AutoWithEco` (upp till 24 timmar).
- Granskad svenska: Varaktighet i timmar. Används endast i läget `AutoWithEco` (upp till 24 timmar).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::fields::duration::name`
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::fields::mode::description`
- Befintlig svenska: Läge som systemet ska ställas in på.
- Granskad svenska: Läge som systemet ska ställas in på.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::fields::mode::name`
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::fields::period::description`
- Befintlig svenska: En tidsperiod i dagar. Används endast med `Away`-, `DayOff`- eller `Custom`-läget. Systemet återgår till `Auto`-läget vid midnatt (upp till 99 dagar, i dag är dag 1).
- Granskad svenska: En tidsperiod i dagar. Används endast för lägena `Away`, `DayOff` eller `Custom`. Systemet återgår till `Auto` vid midnatt (högst 99 dagar; i dag räknas som dag 1).
- Ändring sparad och API-verifierad.
- Kommentar: Gör listan över lägen lättare att läsa och bevarar exakta kodvärden.

### `component::evohome::services::set_system_mode::fields::period::name`
- Befintlig svenska: Period
- Granskad svenska: Period
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_system_mode::name`
- Befintlig svenska: Ställ in systemläge
- Granskad svenska: Ställ in systemläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_zone_override::description`
- Befintlig svenska: Åsidosätter en zons målvärde, antingen på obestämd tid eller under en angiven tidsperiod, varefter den återgår till att följa sitt schema.
- Granskad svenska: Åsidosätter en zons börvärde, antingen på obestämd tid eller under en angiven tidsperiod. Därefter återgår zonen till att följa sitt schema.
- Ändring sparad och API-verifierad.
- Kommentar: Använder etablerat HA-minne för setpoint (börvärde) och klargör zonens återgång.

### `component::evohome::services::set_zone_override::fields::duration::description`
- Befintlig svenska: Zonen återgår till sitt schema efter denna tid. Om 0 gäller ändringen fram till nästa schemalagda målvärde.
- Granskad svenska: Zonen återgår till sitt schema efter den här tiden. Om värdet är 0 gäller ändringen fram till nästa schemalagda börvärde.
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar nollvärdets betydelse och använder konsekvent termen börvärde.

### `component::evohome::services::set_zone_override::fields::duration::name`
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::evohome::services::set_zone_override::fields::setpoint::description`
- Befintlig svenska: Temperaturen som ska användas i stället för det schemalagda målvärdet.
- Granskad svenska: Temperaturen som ska användas i stället för det schemalagda börvärdet.
- Ändring sparad och API-verifierad.
- Kommentar: Harmoniserar terminologin med termostatens börvärde i HA-minnet.

### `component::evohome::services::set_zone_override::fields::setpoint::name`
- Befintlig svenska: Målvärde
- Granskad svenska: Börvärde
- Ändring sparad och API-verifierad.
- Kommentar: Följer den etablerade svenska termen för setpoint.

### `component::evohome::services::set_zone_override::name`
- Befintlig svenska: Ställ in zonens åsidosättning
- Granskad svenska: Åsidosätt zonens börvärde
- Ändring sparad och API-verifierad.
- Kommentar: Gör tjänstens syfte begripligt utan det abstrakta ”zonens åsidosättning”.

### `component::ezviz::services::wake_device::description`
- Befintlig svenska: Väcker en kamera från viloläge. Särskilt användbart för batterikameror.
- Granskad svenska: Väcker en kamera från viloläge. Särskilt användbart för batterikameror.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ezviz::services::wake_device::name`
- Befintlig svenska: Väck kamera
- Granskad svenska: Väck kameran
- Ändring sparad och API-verifierad.
- Kommentar: Bestämd form passar en specifik kamera.

### `component::ffmpeg::services::restart::description`
- Befintlig svenska: Skickar ett omstartskommando till en FFmpeg-baserad sensor.
- Granskad svenska: Skickar ett omstartskommando till en FFmpeg-baserad sensor.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::restart::fields::entity_id::description`
- Befintlig svenska: Namnet på entiteten som ska startas om. Beror på plattform.
- Granskad svenska: Namnet på entiteten som ska startas om. Detta beror på plattformen.
- Ändring sparad och API-verifierad.
- Kommentar: Gör plattformsberoendet till en fullständig svensk mening.

### `component::ffmpeg::services::restart::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::restart::name`
- Befintlig svenska: Starta om
- Granskad svenska: Starta om
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::start::description`
- Befintlig svenska: Skickar ett startkommando till en FFmpeg-baserad sensor.
- Granskad svenska: Skickar ett startkommando till en FFmpeg-baserad sensor.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::start::fields::entity_id::description`
- Befintlig svenska: Namnet på entiteten som ska startas. Beror på plattform.
- Granskad svenska: Namnet på entiteten som ska startas. Detta beror på plattformen.
- Ändring sparad och API-verifierad.
- Kommentar: Gör plattformsberoendet till en fullständig svensk mening.

### `component::ffmpeg::services::start::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::start::name`
- Befintlig svenska: Starta
- Granskad svenska: Starta
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::stop::description`
- Befintlig svenska: Skickar ett stoppkommando till en FFmpeg-baserad sensor.
- Granskad svenska: Skickar ett stoppkommando till en FFmpeg-baserad sensor.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::stop::fields::entity_id::description`
- Befintlig svenska: Namnet på entiteten som ska stoppas. Beror på plattform.
- Granskad svenska: Namnet på entiteten som ska stoppas. Detta beror på plattformen.
- Ändring sparad och API-verifierad.
- Kommentar: Gör plattformsberoendet till en fullständig svensk mening.

### `component::ffmpeg::services::stop::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ffmpeg::services::stop::name`
- Befintlig svenska: Stoppa
- Granskad svenska: Stoppa
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::run_health_test::description`
- Befintlig svenska: Begär att Flo-enheten ska köra ett hälsotest.
- Granskad svenska: Begär att Flo-enheten ska köra ett hälsotest.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::run_health_test::name`
- Befintlig svenska: Kör hälsotest
- Granskad svenska: Kör hälsotest
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::set_away_mode::description`
- Befintlig svenska: Sätter platsen i bortaläge.
- Granskad svenska: Aktiverar bortaläge för platsen.
- Ändring sparad och API-verifierad.
- Kommentar: Ersätter den oidiomatiska konstruktionen ”sätter platsen i”.

### `component::flo::services::set_away_mode::name`
- Befintlig svenska: Ställ in bortaläge
- Granskad svenska: Ställ in bortaläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::set_home_mode::description`
- Befintlig svenska: Sätter platsen i hemmaläge.
- Granskad svenska: Aktiverar hemmaläge för platsen.
- Ändring sparad och API-verifierad.
- Kommentar: Ersätter den oidiomatiska konstruktionen ”sätter platsen i”.

### `component::flo::services::set_home_mode::name`
- Befintlig svenska: Ställ in hemmaläge
- Granskad svenska: Ställ in hemmaläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::set_sleep_mode::description`
- Befintlig svenska: Sätter platsen i viloläge.
- Granskad svenska: Aktiverar viloläge för platsen.
- Ändring sparad och API-verifierad.
- Kommentar: Ersätter den oidiomatiska konstruktionen ”sätter platsen i”.

### `component::flo::services::set_sleep_mode::fields::revert_to_mode::description`
- Befintlig svenska: Läget att återgå till efter att varaktigheten för "Vilolägesminuter" har löpt ut.
- Granskad svenska: Läget som systemet ska återgå till när vilotiden har löpt ut.
- Ändring sparad och API-verifierad.
- Kommentar: Förklarar när återgången sker utan att hänvisa till ett internt fältnamn.

### `component::flo::services::set_sleep_mode::fields::revert_to_mode::name`
- Befintlig svenska: Återgå till läge
- Granskad svenska: Återgå till läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::set_sleep_mode::fields::sleep_minutes::description`
- Befintlig svenska: Tid i minuter som systemet ska vara i viloläge.
- Granskad svenska: Tid i minuter som systemet ska vara i viloläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flo::services::set_sleep_mode::fields::sleep_minutes::name`
- Befintlig svenska: Vilolägesminuter
- Granskad svenska: Vilolängd (minuter)
- Ändring sparad och API-verifierad.
- Kommentar: Kort och begriplig fältetikett med enheten utskriven.

### `component::flo::services::set_sleep_mode::name`
- Befintlig svenska: Ställ in viloläge
- Granskad svenska: Aktivera viloläge
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver att tjänsten aktiverar viloläge.

### `component::flux_led::services::set_custom_effect::description`
- Befintlig svenska: Ställer in en anpassad ljuseffekt.
- Granskad svenska: Ställer in en anpassad ljuseffekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_custom_effect::fields::colors::description`
- Befintlig svenska: Lista över färger för den anpassade effekten (RGB) (max 16 färger).
- Granskad svenska: Lista över färger för den anpassade effekten (RGB) (max 16 färger).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_custom_effect::fields::colors::name`
- Befintlig svenska: Färger
- Granskad svenska: Färger
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_custom_effect::fields::speed_pct::description`
- Befintlig svenska: Effektens hastighet i % (0-100, standardvärde 50).
- Granskad svenska: Effektens hastighet i % (0–100, standardvärde 50).
- Ändring sparad och API-verifierad.
- Kommentar: Byter till svensk en-dash för talintervallet.

### `component::flux_led::services::set_custom_effect::fields::speed_pct::name`
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_custom_effect::fields::transition::description`
- Befintlig svenska: Effektövergång.
- Granskad svenska: Typ av övergång för ljuseffekten.
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver att värdet väljer övergångstyp för ljuseffekten.

### `component::flux_led::services::set_custom_effect::fields::transition::name`
- Befintlig svenska: Övergång
- Granskad svenska: Övergångstyp
- Ändring sparad och API-verifierad.
- Kommentar: Följer den tydligare beskrivningen av fältet.

### `component::flux_led::services::set_custom_effect::name`
- Befintlig svenska: Ställ in anpassad effekt
- Granskad svenska: Ställ in anpassad ljuseffekt
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar att det är en ljuseffekt som ställs in.

### `component::flux_led::services::set_music_mode::description`
- Befintlig svenska: Konfigurerar musikläge på RGB-kontroller med MIC (0x08), Addressable v2-enheter (0xA2) och Addressable v3-enheter (0xA3) som har en inbyggd mikrofon.
- Granskad svenska: Konfigurerar musikläge på RGB-kontroller med MIC (0x08), Addressable v2-enheter (0xA2) och Addressable v3-enheter (0xA3) som har en inbyggd mikrofon.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 12070: `component::envisalink::services::alarm_keypress::fields::entity_id::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12071: `component::envisalink::services::alarm_keypress::fields::entity_id::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12085: `component::evohome::services::clear_zone_override::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12086: `component::evohome::services::clear_zone_override::fields::entity_id::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12087: `component::evohome::services::clear_zone_override::fields::entity_id::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12088: `component::evohome::services::clear_zone_override::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12089: `component::evohome::services::refresh_system::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12090: `component::evohome::services::refresh_system::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12091: `component::evohome::services::reset_system::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12092: `component::evohome::services::reset_system::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12104: `component::evohome::services::set_zone_override::fields::entity_id::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12105: `component::evohome::services::set_zone_override::fields::entity_id::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12109: `component::ezviz::services::set_alarm_detection_sensibility::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12110: `component::ezviz::services::set_alarm_detection_sensibility::fields::level::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12111: `component::ezviz::services::set_alarm_detection_sensibility::fields::level::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12112: `component::ezviz::services::set_alarm_detection_sensibility::fields::type_value::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12113: `component::ezviz::services::set_alarm_detection_sensibility::fields::type_value::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12114: `component::ezviz::services::set_alarm_detection_sensibility::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12117: `component::facebox::services::teach_face::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12118: `component::facebox::services::teach_face::fields::entity_id::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12119: `component::facebox::services::teach_face::fields::entity_id::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12120: `component::facebox::services::teach_face::fields::file_path::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12121: `component::facebox::services::teach_face::fields::file_path::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12122: `component::facebox::services::teach_face::fields::name::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12123: `component::facebox::services::teach_face::fields::name::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12124: `component::facebox::services::teach_face::name` (tidigare rapporterad; markerad för källvägsuppföljning)

## Status

Nästa position: **12158**. Granskningen fortsätter; Core-omfattningen är inte färdig.
