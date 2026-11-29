# Home Assistant Core, batch 96: position 12158–12277

## Omfattning och verifiering

120 rader livegranskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 91 direkta källmatchningar, elva referensrader och 18 historiska nycklar utan aktuell källväg. Alla 18 historiska rader är tidigare dokumenterade. Tre direkta aktuella rader saknade tidigare nyckelrapport och granskades särskilt.

19 aktuella översättningar ändrades och verifierades genom API-readback; 83 aktuella värden behölls. Alla elva referenskanter matchar engelska och svenska livevärden mot 20 mål. Platshållare 120/120, tomma 0, pluraler 0. `svlang` utan skrivregelfel/anglicismer. Hunspell-sv fick `låstid` och PCK med regressioner; testerna passerade 20/20.

LCN-implementationskontroll: regulatorn låser ett börvärde; tillfällig låsning av knappar kan bara användas för tabell A.

## Aktuella nycklar

### `component::flux_led::services::set_music_mode::fields::background_color::description`
- Befintlig svenska: Bakgrundens RGB-färg (endast adresserbara modeller).
- Granskad svenska: Bakgrundens RGB-färg (endast adresserbara modeller).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::background_color::name`
- Befintlig svenska: Bakgrundsfärg
- Granskad svenska: Bakgrundsfärg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::brightness::description`
- Befintlig svenska: Ljusstyrka (0-100).
- Granskad svenska: Ljusstyrka (0–100).
- Ändring sparad och API-verifierad.
- Kommentar: Svenskt intervallstreck i värdeintervallet.

### `component::flux_led::services::set_music_mode::fields::brightness::name`
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::effect::description`
- Befintlig svenska: Effekt (1–16 på adresserbara modeller, 0–3 på RGB-med-MIC-modeller).
- Granskad svenska: Effekt (1–16 på adresserbara modeller, 0–3 på RGB-med-MIC-modeller).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::effect::name`
- Befintlig svenska: Effekt
- Granskad svenska: Effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::foreground_color::description`
- Befintlig svenska: Förgrundens RGB-färg.
- Granskad svenska: Förgrundens RGB-färg.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::foreground_color::name`
- Befintlig svenska: Förgrundsfärg
- Granskad svenska: Förgrundsfärg
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::light_screen::description`
- Befintlig svenska: Ljusskärmsläge för tvådimensionella pixlar (endast adresserbara modeller).
- Granskad svenska: Ljusskärmsläge för tvådimensionella pixlar (endast adresserbara modeller).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::light_screen::name`
- Befintlig svenska: Ljusskärm
- Granskad svenska: Ljusskärm
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::fields::sensitivity::description`
- Befintlig svenska: Mikrofonens känslighet (0-100).
- Granskad svenska: Mikrofonens känslighet (0–100).
- Ändring sparad och API-verifierad.
- Kommentar: Svenskt intervallstreck i värdeintervallet.

### `component::flux_led::services::set_music_mode::fields::sensitivity::name`
- Befintlig svenska: Känslighet
- Granskad svenska: Känslighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_music_mode::name`
- Befintlig svenska: Ställ in musikläge
- Granskad svenska: Ställ in musikläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::description`
- Befintlig svenska: Ställer in LED-stripzoner för adresserbara v3-styrenheter (0xA3).
- Granskad svenska: Ställer in LED-stripzoner för adresserbara v3-styrenheter (0xA3).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::colors::description`
- Befintlig svenska: Lista över färger för varje zon (RGB). Längden på varje zon är antalet pixlar per segment dividerat med antalet färger. (Högst 2 048 färger.)
- Granskad svenska: Lista över färger för varje zon (RGB). Längden på varje zon är antalet pixlar per segment dividerat med antalet färger. (Högst 2 048 färger.)
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::colors::name`
- Befintlig svenska: Färger
- Granskad svenska: Färger
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::effect::description`
- Befintlig svenska: Effekt.
- Granskad svenska: Effekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::effect::name`
- Befintlig svenska: Effekt
- Granskad svenska: Effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::speed_pct::description`
- Befintlig svenska: Effektens hastighet i % (0–100, standardvärde 50).
- Granskad svenska: Effektens hastighet i % (0–100, standardvärde 50).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::fields::speed_pct::name`
- Befintlig svenska: Hastighet
- Granskad svenska: Hastighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::flux_led::services::set_zones::name`
- Befintlig svenska: Ställ in zoner
- Granskad svenska: Ställ in zoner
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::description`
- Befintlig svenska: Flyttar en Foscam-kamera i en angiven riktning.
- Granskad svenska: Flyttar en Foscam-kamera i en angiven riktning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::fields::movement::description`
- Befintlig svenska: Rörelsens riktning.
- Granskad svenska: Rörelsens riktning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::fields::movement::name`
- Befintlig svenska: Rörelse
- Granskad svenska: Rörelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::fields::travel_time::description`
- Befintlig svenska: Rörelsetid i sekunder.
- Granskad svenska: Rörelsetid i sekunder.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::fields::travel_time::name`
- Befintlig svenska: Rörelsetid
- Granskad svenska: Rörelsetid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz::name`
- Befintlig svenska: PTZ
- Granskad svenska: PTZ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz_preset::description`
- Befintlig svenska: Flyttar en Foscam-kamera till en fördefinierad position.
- Granskad svenska: Flyttar en Foscam-kamera till en förinställd position.
- Ändring sparad och API-verifierad.
- Kommentar: Harmoniserar med granskad kameraterminologi: en preset är en förinställd position.

### `component::foscam::services::ptz_preset::fields::preset_name::description`
- Befintlig svenska: Namnet på förinställningen som kameran ska flyttas till. Förinställningar kan skapas i de officiella Foscam-apparna.
- Granskad svenska: Namnet på förinställningen som kameran ska flyttas till. Förinställningar kan skapas i de officiella Foscam-apparna.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz_preset::fields::preset_name::name`
- Befintlig svenska: Namn på förinställning
- Granskad svenska: Namn på förinställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::foscam::services::ptz_preset::name`
- Befintlig svenska: PTZ-förinställning
- Granskad svenska: PTZ-förinställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::description`
- Befintlig svenska: Ställer in ett nytt lösenord för gäst-Wi-Fi. Lösenordet måste vara mellan 8 och 63 tecken långt. Om ingen ytterligare parameter anges genereras lösenordet automatiskt med en längd på 12 tecken.
- Granskad svenska: Ställer in ett nytt lösenord för gäst-Wi-Fi. Lösenordet måste vara mellan 8 och 63 tecken långt. Om ingen ytterligare parameter anges genereras lösenordet automatiskt med en längd på 12 tecken.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::device_id::description`
- Befintlig svenska: Välj den FRITZ!Box som ska konfigureras.
- Granskad svenska: Välj den FRITZ!Box som ska konfigureras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::device_id::name`
- Befintlig svenska: FRITZ!Box-enhet
- Granskad svenska: FRITZ!Box-enhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::length::description`
- Befintlig svenska: Längd på det nya lösenordet. Lösenordet genereras automatiskt om inget lösenord har angetts.
- Granskad svenska: Längd på det nya lösenordet. Lösenordet genereras automatiskt om inget lösenord har angetts.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::length::name`
- Befintlig svenska: Lösenordets längd
- Granskad svenska: Lösenordets längd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::password::description`
- Befintlig svenska: Nytt lösenord för gäst-Wi-Fi.
- Granskad svenska: Nytt lösenord för gäst-Wi-Fi.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::fields::password::name`
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fritz::services::set_guest_wifi_password::name`
- Befintlig svenska: Ange lösenord för gäst-Wi-Fi
- Granskad svenska: Ange lösenord för gäst-Wi-Fi
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::load_url::description`
- Befintlig svenska: Öppnar en URL i Fully Kiosk Browser.
- Granskad svenska: Öppnar en URL i Fully Kiosk Browser.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::load_url::fields::url::description`
- Befintlig svenska: URL som ska öppnas.
- Granskad svenska: URL som ska öppnas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::load_url::fields::url::name`
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::load_url::name`
- Befintlig svenska: Öppna URL
- Granskad svenska: Öppna URL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::description`
- Befintlig svenska: Ställer in en konfigurationsparameter för Fully Kiosk Browser.
- Granskad svenska: Ställer in en konfigurationsparameter för Fully Kiosk Browser.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::fields::key::description`
- Befintlig svenska: Konfigurationsparameter att ställa in.
- Granskad svenska: Konfigurationsparameter att ställa in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::fields::key::name`
- Befintlig svenska: Nyckel
- Granskad svenska: Nyckel
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::fields::value::description`
- Befintlig svenska: Värde för konfigurationsparametern.
- Granskad svenska: Värde för konfigurationsparametern.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::fields::value::name`
- Befintlig svenska: Värde
- Granskad svenska: Värde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::set_config::name`
- Befintlig svenska: Ställ in konfiguration
- Granskad svenska: Ställ in konfiguration
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::start_application::description`
- Befintlig svenska: Startar ett program på enheten som kör Fully Kiosk Browser.
- Granskad svenska: Startar ett program på enheten som kör Fully Kiosk Browser.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::start_application::fields::application::description`
- Befintlig svenska: Paketnamn för det program som ska startas.
- Granskad svenska: Paketnamn för det program som ska startas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::fully_kiosk::services::start_application::fields::application::name`
- Befintlig svenska: Applikation
- Granskad svenska: Program
- Ändring sparad och API-verifierad.
- Kommentar: ”Program” är den naturliga svenska UI-termen.

### `component::fully_kiosk::services::start_application::name`
- Befintlig svenska: Starta applikation
- Granskad svenska: Starta program
- Ändring sparad och API-verifierad.
- Kommentar: Harmoniserar tjänsteetiketten med ”program”.

### `component::lcn::services::dyn_text::description`
- Befintlig svenska: Skickar dynamisk text till LCN-GTxD-skärmar.
- Granskad svenska: Skickar dynamisk text till LCN-GTxD-skärmar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::dyn_text::fields::row::description`
- Befintlig svenska: Textrad.
- Granskad svenska: Textrad.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::dyn_text::fields::row::name`
- Befintlig svenska: Rad
- Granskad svenska: Rad
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::dyn_text::fields::text::description`
- Befintlig svenska: Text att skicka (upp till 60 tecken, kodade i UTF-8).
- Granskad svenska: Text att skicka (högst 60 tecken i UTF-8-kodning).
- Ändring sparad och API-verifierad.
- Kommentar: Klargör att gränsen gäller textsträngen och dess UTF-8-kodning.

### `component::lcn::services::dyn_text::fields::text::name`
- Befintlig svenska: Text
- Granskad svenska: Text
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::dyn_text::name`
- Befintlig svenska: Dynamisk text
- Granskad svenska: Dynamisk text
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::description`
- Befintlig svenska: Ställer in LED-tillståndet.
- Granskad svenska: Ställer in LED-tillståndet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::fields::led::description`
- Befintlig svenska: Enhetens LED-port.
- Granskad svenska: Enhetens LED-port.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::fields::led::name`
- Befintlig svenska: LED
- Granskad svenska: LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::fields::state::description`
- Befintlig svenska: LED-tillståndet som ska ställas in.
- Granskad svenska: LED-tillståndet som ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::fields::state::name`
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::led::name`
- Befintlig svenska: LED
- Granskad svenska: LED
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::description`
- Befintlig svenska: Ställer in knapplåsets tillstånd.
- Granskad svenska: Ställer in knapplåsets tillstånd.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::fields::state::description`
- Befintlig svenska: Knapplåsstatus som sträng (1=på, 2=av, T=växla, -=ingen ändring).
- Granskad svenska: Knapplåsets tillstånd, angivna som en sträng (1 = på, 2 = av, T = växla, - = oförändrat).
- Ändring sparad och API-verifierad.
- Kommentar: Rätar upp konstruktionen och förtydligar kodvärdenas innebörd.

### `component::lcn::services::lock_keys::fields::state::name`
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::fields::table::description`
- Befintlig svenska: Tabell med knappar som ska låsas (måste vara A för intervall).
- Granskad svenska: Tabell med knappar som ska låsas (måste vara A om låset ska tidsbegränsas).
- Ändring sparad och API-verifierad.
- Kommentar: Källkoden tillåter tidsbegränsad låsning endast för tabell A.

### `component::lcn::services::lock_keys::fields::table::name`
- Befintlig svenska: Tabell
- Granskad svenska: Tabell
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::fields::time::description`
- Befintlig svenska: Låsintervall.
- Granskad svenska: Tid som knapparna ska vara låsta.
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar att fältet anger hur länge knapparna hålls låsta.

### `component::lcn::services::lock_keys::fields::time::name`
- Befintlig svenska: Tid
- Granskad svenska: Tid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::fields::time_unit::description`
- Befintlig svenska: Tidsenhet för låsintervall.
- Granskad svenska: Enhet för låstiden.
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver tidsenheten utan det vaga ”låsintervall”.

### `component::lcn::services::lock_keys::fields::time_unit::name`
- Befintlig svenska: Tidsenhet
- Granskad svenska: Tidsenhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_keys::name`
- Befintlig svenska: Lås knappar
- Granskad svenska: Lås knapparna
- Ändring sparad och API-verifierad.
- Kommentar: Bestämd form gör tjänsteetiketten naturligare.

### `component::lcn::services::lock_regulator::description`
- Befintlig svenska: Låser en termostats börvärde
- Granskad svenska: Låser regulatorns börvärde.
- Ändring sparad och API-verifierad.
- Kommentar: Återger källans regulator och LCN-minnets term börvärde.

### `component::lcn::services::lock_regulator::fields::setpoint::description`
- Befintlig svenska: Börvärdesnamn.
- Granskad svenska: Namn på börvärdet.
- Ändring sparad och API-verifierad.
- Kommentar: Naturligare formulering av fältets betydelse.

### `component::lcn::services::lock_regulator::fields::setpoint::name`
- Befintlig svenska: Börvärde
- Granskad svenska: Börvärde
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_regulator::fields::state::description`
- Befintlig svenska: Nytt tillstånd för börvärdet.
- Granskad svenska: Nytt tillstånd för börvärdet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_regulator::fields::state::name`
- Befintlig svenska: Tillstånd
- Granskad svenska: Tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::lock_regulator::name`
- Befintlig svenska: Lås termostat
- Granskad svenska: Lås regulatorns börvärde
- Ändring sparad och API-verifierad.
- Kommentar: Gör tjänstens funktion tydligare än ”Lås termostat”.

### `component::lcn::services::output_abs::description`
- Befintlig svenska: Ställer in absolut ljusstyrka för utgångsporten i procent.
- Granskad svenska: Ställer in absolut ljusstyrka för utgångsporten i procent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::brightness::description`
- Befintlig svenska: Absolut ljusstyrka.
- Granskad svenska: Absolut ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::brightness::name`
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::output::description`
- Befintlig svenska: Utgångsport.
- Granskad svenska: Utgångsport.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::output::name`
- Befintlig svenska: Utgång
- Granskad svenska: Utgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::transition::description`
- Befintlig svenska: Övergångstid.
- Granskad svenska: Övergångstid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::fields::transition::name`
- Befintlig svenska: Övergång
- Granskad svenska: Övergång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_abs::name`
- Befintlig svenska: Ställ in absolut ljusstyrka för utgång
- Granskad svenska: Ställ in utgångens absoluta ljusstyrka
- Ändring sparad och API-verifierad.
- Kommentar: Gör utgångsportens ljusstyrka och riktningen tydlig i etiketten.

### `component::lcn::services::output_rel::description`
- Befintlig svenska: Ställer in relativ ljusstyrka för utgångsporten i procent.
- Granskad svenska: Ställer in relativ ljusstyrka för utgångsporten i procent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_rel::fields::brightness::description`
- Befintlig svenska: Relativ ljusstyrka.
- Granskad svenska: Relativ ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_rel::fields::brightness::name`
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_rel::fields::output::description`
- Befintlig svenska: Utgångsport.
- Granskad svenska: Utgångsport.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_rel::fields::output::name`
- Befintlig svenska: Utgång
- Granskad svenska: Utgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_rel::name`
- Befintlig svenska: Ställ in relativ ljusstyrka för utgång
- Granskad svenska: Ställ in utgångens relativa ljusstyrka
- Ändring sparad och API-verifierad.
- Kommentar: Gör utgångsportens relativa ljusstyrka tydlig i etiketten.

### `component::lcn::services::output_toggle::description`
- Befintlig svenska: Växlar utgångsport.
- Granskad svenska: Växlar utgångsportens tillstånd.
- Ändring sparad och API-verifierad.
- Kommentar: Anger att det är utgångsportens tillstånd som växlas.

### `component::lcn::services::output_toggle::fields::output::description`
- Befintlig svenska: Utgångsport.
- Granskad svenska: Utgångsport.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_toggle::fields::output::name`
- Befintlig svenska: Utgång
- Granskad svenska: Utgång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_toggle::fields::transition::description`
- Befintlig svenska: Övergångstid.
- Granskad svenska: Övergångstid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_toggle::fields::transition::name`
- Befintlig svenska: Övergång
- Granskad svenska: Övergång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::lcn::services::output_toggle::name`
- Befintlig svenska: Växla utgångsport
- Granskad svenska: Växla utgångsportens tillstånd
- Ändring sparad och API-verifierad.
- Kommentar: Harmoniserar tjänstenamnet med beskrivningen.

### `component::lcn::services::pck::description`
- Befintlig svenska: Skickar ett godtyckligt PCK-kommando.
- Granskad svenska: Skickar ett valfritt PCK-kommando.
- Ändring sparad och API-verifierad.
- Kommentar: Naturligare svensk formulering för ett valfritt protokollkommando.

## Historiska nycklar utan aktuell källväg

- Position 12189: `component::freebox::services::reboot::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12190: `component::freebox::services::reboot::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12214: `component::lcn::services::dyn_text::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12215: `component::lcn::services::dyn_text::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12222: `component::lcn::services::led::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12223: `component::lcn::services::led::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12230: `component::lcn::services::lock_keys::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12231: `component::lcn::services::lock_keys::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12242: `component::lcn::services::lock_regulator::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12243: `component::lcn::services::lock_regulator::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12250: `component::lcn::services::output_abs::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12251: `component::lcn::services::output_abs::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12260: `component::lcn::services::output_rel::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12261: `component::lcn::services::output_rel::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12268: `component::lcn::services::output_toggle::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12269: `component::lcn::services::output_toggle::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12276: `component::lcn::services::pck::fields::address::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 12277: `component::lcn::services::pck::fields::address::name` (tidigare rapporterad; markerad för källvägsuppföljning)

## Status

Nästa position: **12278**. Granskningen fortsätter; Core-omfattningen är inte färdig.
