# Home Assistant Core, batch 93: position 11798–11917

## Omfattning och verifiering

120 rader hämtades live och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` samt tidigare rapporter: 100 direkta aktuella källmatchningar, fem referensrader och 15 historiska nycklar utan aktuell källväg. Alla 120 hade tidigare rapporttäckning. De historiska nycklarna har behållits som uppföljningsposter, skilda från aktuell källtext.

Tretton aktuella översättningar ändrades och verifierades genom API-readback; 92 aktuella värden behölls. Samtliga fem referenskanter matchar live på engelska och svenska mot nio mål. Platshållare 120/120, tomma värden 0, pluraler 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-sv uppdaterades med svensk ljudterm och Denon-produktnamn; regressionstestsviten passerade 20/20.

Källkontroll av `device_tracker.see` visar att åtgärden uppdaterar uppgifter för en äldre spårare när enheten ses; den aktuella Core-källan markerar åtgärden som utfasad från 2027.5.

## Aktuella nycklar

### `component::denonavr::services::get_command::description`
- Befintlig svenska: Skickar ett generiskt HTTP GET-kommando.
- Granskad svenska: Skickar ett generellt HTTP GET-kommando.
- Ändring sparad och API-verifierad.
- Kommentar: ”Generellt” ger en tydlig svensk motsvarighet till generic i den här tjänstebeskrivningen.

### `component::denonavr::services::get_command::fields::command::description`
- Befintlig svenska: Kommandots slutpunkt, inklusive tillhörande parametrar.
- Granskad svenska: Kommandots slutpunkt och tillhörande parametrar.
- Ändring sparad och API-verifierad.
- Kommentar: Stramar upp formuleringen men behåller slutpunkten och dess parametrar.

### `component::denonavr::services::get_command::fields::command::name`
- Befintlig svenska: Kommando
- Granskad svenska: Kommando
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::denonavr::services::get_command::name`
- Befintlig svenska: Hämta kommando
- Granskad svenska: Skicka GET-kommando
- Ändring sparad och API-verifierad.
- Kommentar: Anger uttryckligen att tjänsten skickar ett HTTP GET-kommando; ”hämta kommando” är tvetydigt.

### `component::denonavr::services::set_dynamic_eq::description`
- Befintlig svenska: Aktiverar eller inaktiverar DynamicEQ.
- Granskad svenska: Aktiverar eller inaktiverar DynamicEQ.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::denonavr::services::set_dynamic_eq::fields::dynamic_eq::description`
- Befintlig svenska: Anger om DynamicEQ ska aktiveras eller avaktiveras.
- Granskad svenska: Anger om DynamicEQ ska aktiveras eller avaktiveras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::denonavr::services::set_dynamic_eq::fields::dynamic_eq::name`
- Befintlig svenska: Dynamisk equalizer
- Granskad svenska: Dynamisk equalizer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::denonavr::services::set_dynamic_eq::name`
- Befintlig svenska: Ställ in dynamisk equalizer
- Granskad svenska: Ställ in dynamisk equalizer
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::denonavr::services::update_audyssey::description`
- Befintlig svenska: Uppdaterar Audyssey-inställningar.
- Granskad svenska: Uppdaterar Audyssey-inställningarna.
- Ändring sparad och API-verifierad.
- Kommentar: Svensk bestämd form passar den namngivna inställningsgruppen.

### `component::denonavr::services::update_audyssey::name`
- Befintlig svenska: Uppdatera Audyssey
- Granskad svenska: Uppdatera Audyssey
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::description`
- Befintlig svenska: Laddar ner en fil till nedladdningsplatsen.
- Granskad svenska: Laddar ner en fil till nedladdningsplatsen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::filename::description`
- Befintlig svenska: Anpassat namn för den nedladdade filen.
- Granskad svenska: Anpassat namn för den nedladdade filen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::filename::name`
- Befintlig svenska: Filnamn
- Granskad svenska: Filnamn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::overwrite::description`
- Befintlig svenska: Skriv över filen om den redan finns.
- Granskad svenska: Skriv över filen om den redan finns.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::overwrite::name`
- Befintlig svenska: Skriv över
- Granskad svenska: Skriv över
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::subdir::description`
- Befintlig svenska: Relativ sökväg för nedladdning.
- Granskad svenska: Relativ sökväg till en underkatalog för nedladdningen.
- Ändring sparad och API-verifierad.
- Kommentar: Förklarar att sökvägen pekar till en underkatalog och är relativ.

### `component::downloader::services::download_file::fields::subdir::name`
- Befintlig svenska: Underkatalog
- Granskad svenska: Underkatalog
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::url::description`
- Befintlig svenska: URL för den fil som ska laddas ned.
- Granskad svenska: URL för den fil som ska laddas ned.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::fields::url::name`
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::downloader::services::download_file::name`
- Befintlig svenska: Ladda ner fil
- Granskad svenska: Ladda ned fil
- Ändring sparad och API-verifierad.
- Kommentar: Enhetlig svensk verbform ”ladda ned”.

### `component::duckdns::services::set_txt::description`
- Befintlig svenska: Ställer in TXT-posten för din Duck DNS-underdomän.
- Granskad svenska: Ställer in TXT-posten för din Duck DNS-underdomän.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::duckdns::services::set_txt::fields::txt::description`
- Befintlig svenska: Nyttolast för TXT-posten.
- Granskad svenska: Nyttolast för TXT-posten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::duckdns::services::set_txt::fields::txt::name`
- Befintlig svenska: TXT
- Granskad svenska: TXT
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::duckdns::services::set_txt::name`
- Befintlig svenska: Ställ in TXT
- Granskad svenska: Ställ in TXT
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::description`
- Befintlig svenska: Ber Dynalite att rapportera förinställningen för ett område.
- Granskad svenska: Ber Dynalite att rapportera förinställningen för ett område.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::area::description`
- Befintlig svenska: Område vars förinställning ska rapporteras.
- Granskad svenska: Område vars förinställning ska rapporteras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::area::name`
- Befintlig svenska: Område
- Granskad svenska: Område
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::channel::description`
- Befintlig svenska: Kanal vars förinställning ska rapporteras.
- Granskad svenska: Kanal vars förinställning ska rapporteras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::channel::name`
- Befintlig svenska: Kanal
- Granskad svenska: Kanal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::host::description`
- Befintlig svenska: IP-adressen till den gateway som data ska skickas till, eller till alla konfigurerade gateways om ingen anges.
- Granskad svenska: IP-adressen till den gateway som data ska skickas till, eller till alla konfigurerade gateways om ingen anges.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::fields::host::name`
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_area_preset::name`
- Befintlig svenska: Begär områdesförinställning
- Granskad svenska: Begär områdesförinställning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::description`
- Befintlig svenska: Ber Dynalite att rapportera ljusnivån för en specifik kanal.
- Granskad svenska: Ber Dynalite att rapportera ljusnivån för en specifik kanal.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::area::description`
- Befintlig svenska: Område för den begärda kanalen.
- Granskad svenska: Område för den begärda kanalen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::area::name`
- Befintlig svenska: Område
- Granskad svenska: Område
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::channel::description`
- Befintlig svenska: Kanal vars ljusnivå ska rapporteras.
- Granskad svenska: Kanal vars ljusnivå ska rapporteras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::channel::name`
- Befintlig svenska: Kanal
- Granskad svenska: Kanal
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::host::description`
- Befintlig svenska: IP-adressen till den gateway som data ska skickas till, eller till alla konfigurerade gateways om ingen anges.
- Granskad svenska: IP-adressen till den gateway som data ska skickas till, eller till alla konfigurerade gateways om ingen anges.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::fields::host::name`
- Befintlig svenska: Värd
- Granskad svenska: Värd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::dynalite::services::request_channel_level::name`
- Befintlig svenska: Begär kanalnivå
- Granskad svenska: Begär kanalnivå
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_fan_mode::description`
- Befintlig svenska: Ställer in fläktläge för en termostat.
- Granskad svenska: Ställer in fläktläge för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_fan_mode::fields::fan_mode::description`
- Befintlig svenska: Fläktens driftläge.
- Granskad svenska: Fläktens driftläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_fan_mode::fields::fan_mode::name`
- Befintlig svenska: Fläktläge
- Granskad svenska: Fläktläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_fan_mode::name`
- Befintlig svenska: Ställ in termostatens fläktläge
- Granskad svenska: Ställ in termostatens fläktläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_humidity::description`
- Befintlig svenska: Ställer in önskad luftfuktighet för en termostat.
- Granskad svenska: Ställer in önskad luftfuktighet för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_humidity::fields::humidity::description`
- Befintlig svenska: Önskad luftfuktighet.
- Granskad svenska: Önskad luftfuktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_humidity::fields::humidity::name`
- Befintlig svenska: Luftfuktighet
- Granskad svenska: Luftfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_humidity::name`
- Befintlig svenska: Ställ in termostatens målfuktighet
- Granskad svenska: Ställ in termostatens målfuktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_hvac_mode::description`
- Befintlig svenska: Ställer in HVAC-läge för en termostat.
- Granskad svenska: Ställer in HVAC-läge för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_hvac_mode::fields::hvac_mode::description`
- Befintlig svenska: HVAC-driftläge.
- Granskad svenska: HVAC-driftläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_hvac_mode::fields::hvac_mode::name`
- Befintlig svenska: HVAC-läge
- Granskad svenska: HVAC-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_hvac_mode::name`
- Befintlig svenska: Ställ in termostatens HVAC-läge
- Granskad svenska: Ställ in termostatens HVAC-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_preset_mode::description`
- Befintlig svenska: Ställer in ett förinställt läge för en termostat.
- Granskad svenska: Ställer in ett förinställt läge för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_preset_mode::fields::preset_mode::description`
- Befintlig svenska: Förinställt läge.
- Granskad svenska: Förinställt läge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_preset_mode::fields::preset_mode::name`
- Befintlig svenska: Förinställt läge
- Granskad svenska: Förinställt läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_preset_mode::name`
- Befintlig svenska: Ställ in termostatens förinställda läge
- Granskad svenska: Ställ in termostatens förinställda läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_swing_mode::description`
- Befintlig svenska: Ställer in svängläget för en termostat.
- Granskad svenska: Ställer in svängläget för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_swing_mode::fields::swing_mode::description`
- Befintlig svenska: Svängningsläge.
- Granskad svenska: Svängningsläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_swing_mode::fields::swing_mode::name`
- Befintlig svenska: Svängläge
- Granskad svenska: Svängläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_swing_mode::name`
- Befintlig svenska: Ställ in termostatens svängläge
- Granskad svenska: Ställ in termostatens svängläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::description`
- Befintlig svenska: Ställer in önskad temperatur för en termostat.
- Granskad svenska: Ställer in önskad temperatur för en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::hvac_mode::description`
- Befintlig svenska: HVAC-driftläge.
- Granskad svenska: HVAC-driftläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::hvac_mode::name`
- Befintlig svenska: HVAC-läge
- Granskad svenska: HVAC-läge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::target_temp_high::description`
- Befintlig svenska: Börvärdet för den högsta temperaturen.
- Granskad svenska: Börvärdet för den högsta temperaturen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::target_temp_high::name`
- Befintlig svenska: Övre måltemperatur
- Granskad svenska: Övre måltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::target_temp_low::description`
- Befintlig svenska: Börvärdet för den lägsta temperaturen.
- Granskad svenska: Börvärdet för den lägsta temperaturen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::target_temp_low::name`
- Befintlig svenska: Nedre måltemperatur
- Granskad svenska: Nedre måltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::temperature::description`
- Befintlig svenska: Börvärdet för temperaturen.
- Granskad svenska: Börvärdet för temperaturen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::fields::temperature::name`
- Befintlig svenska: Måltemperatur
- Granskad svenska: Måltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::set_temperature::name`
- Befintlig svenska: Ställ in termostatens måltemperatur
- Granskad svenska: Ställ in termostatens måltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::turn_off::description`
- Befintlig svenska: Stänger av en termostat.
- Granskad svenska: Stänger av en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::turn_off::name`
- Befintlig svenska: Stäng av termostat
- Granskad svenska: Stäng av termostat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::turn_on::description`
- Befintlig svenska: Slår på en termostat.
- Granskad svenska: Slår på en termostat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::climate::services::turn_on::name`
- Befintlig svenska: Slå på termostat
- Granskad svenska: Slå på termostat
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::reload::description`
- Befintlig svenska: Laddar om automatiseringskonfigurationen.
- Granskad svenska: Laddar om automatiseringskonfigurationen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::reload::name`
- Befintlig svenska: Ladda om automatiseringar
- Granskad svenska: Ladda om automatiseringar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::toggle::description`
- Befintlig svenska: Växlar (aktiverar/inaktiverar) en automatisering.
- Granskad svenska: Växlar automatiseringen mellan aktiverat och inaktiverat läge.
- Ändring sparad och API-verifierad.
- Kommentar: Förklarar växlingen mellan de två lägena utan den klumpiga parentesen.

### `component::automation::services::toggle::name`
- Befintlig svenska: Växla automatisering
- Granskad svenska: Växla automatisering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::trigger::description`
- Befintlig svenska: Utlöser åtgärderna i en automatisering.
- Granskad svenska: Utlöser åtgärderna i en automatisering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::trigger::fields::skip_condition::description`
- Befintlig svenska: Definierar om villkoren ska hoppas över eller inte.
- Granskad svenska: Anger om villkoren ska hoppas över.
- Ändring sparad och API-verifierad.
- Kommentar: Kortare och naturligare fältbeskrivning med samma innebörd.

### `component::automation::services::trigger::fields::skip_condition::name`
- Befintlig svenska: Hoppa över villkor
- Granskad svenska: Hoppa över villkor
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::trigger::name`
- Befintlig svenska: Utlös automatisering
- Granskad svenska: Utlös automatisering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_off::description`
- Befintlig svenska: Inaktiverar en automatisering.
- Granskad svenska: Inaktiverar en automatisering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_off::fields::stop_actions::description`
- Befintlig svenska: Stoppar pågående åtgärder.
- Granskad svenska: Stoppar pågående åtgärder.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_off::fields::stop_actions::name`
- Befintlig svenska: Stoppa åtgärder
- Granskad svenska: Stoppa åtgärder
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_off::name`
- Befintlig svenska: Stäng av automatisering
- Granskad svenska: Stäng av automatisering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_on::description`
- Befintlig svenska: Aktiverar en automatisering.
- Granskad svenska: Aktiverar en automatisering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::automation::services::turn_on::name`
- Befintlig svenska: Slå på automatisering
- Granskad svenska: Slå på automatisering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::description`
- Befintlig svenska: Uppdatera uppgifterna manuellt för en sedd äldre enhetsspårare i filen known_devices.yaml.
- Granskad svenska: Uppdaterar manuellt uppgifterna för en äldre enhetsspårare i `known_devices.yaml` när enheten upptäcks.
- Ändring sparad och API-verifierad.
- Kommentar: Gör tydligt att tjänsten uppdaterar filen för en äldre spårare när enheten ses; källkoden markerar åtgärden som utfasad.

### `component::device_tracker::services::see::fields::battery::description`
- Befintlig svenska: Enhetens batterinivå.
- Granskad svenska: Enhetens batterinivå.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::battery::name`
- Befintlig svenska: Batterinivå
- Granskad svenska: Batterinivå
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::dev_id::description`
- Befintlig svenska: Enhetens ID (ID:t finns i `known_devices.yaml`).
- Granskad svenska: Enhetens ID (finns i `known_devices.yaml`).
- Ändring sparad och API-verifierad.
- Kommentar: Tar bort den upprepade förklaringen ”ID:t finns”.

### `component::device_tracker::services::see::fields::dev_id::name`
- Befintlig svenska: Enhets-ID
- Granskad svenska: Enhets-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::gps::description`
- Befintlig svenska: GPS-koordinater för var enheten befinner sig, angivna med latitud och longitud (till exempel: [51.513845, -0.100539]).
- Granskad svenska: GPS-koordinater för var enheten befinner sig, angivna med latitud och longitud (till exempel: [51.513845, -0.100539]).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::gps::name`
- Befintlig svenska: GPS-koordinater
- Granskad svenska: GPS-koordinater
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::gps_accuracy::description`
- Befintlig svenska: GPS-koordinaternas noggrannhet.
- Granskad svenska: GPS-koordinaternas noggrannhet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::gps_accuracy::name`
- Befintlig svenska: GPS-noggrannhet
- Granskad svenska: GPS-noggrannhet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::host_name::description`
- Befintlig svenska: Värdnamn för enheten.
- Granskad svenska: Värdnamn för enheten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::host_name::name`
- Befintlig svenska: Värdnamn
- Granskad svenska: Värdnamn
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::location_name::description`
- Befintlig svenska: Namn på platsen där enheten befinner sig. Alternativen är: `home`, `not_home` eller namnet på zonen.
- Granskad svenska: Namn på platsen där enheten befinner sig. Alternativen är `home`, `not_home` eller namnet på zonen.
- Ändring sparad och API-verifierad.
- Kommentar: Tar bort onödig kolon före uppräkningen.

### `component::device_tracker::services::see::fields::location_name::name`
- Befintlig svenska: Plats
- Granskad svenska: Plats
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::mac::description`
- Befintlig svenska: Enhetens MAC-adress.
- Granskad svenska: Enhetens MAC-adress.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::fields::mac::name`
- Befintlig svenska: MAC-adress
- Granskad svenska: MAC-adress
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext och kontext; befintlig översättning behölls.

### `component::device_tracker::services::see::name`
- Befintlig svenska: Uppdatera enhetsspårare
- Granskad svenska: Registrera enhet som sedd
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver vad ”see” innebär i tjänsten: registrera enheten som sedd.

### `component::image_processing::services::scan::description`
- Befintlig svenska: Bearbetar en bild direkt.
- Granskad svenska: Bearbetar bilden omedelbart.
- Ändring sparad och API-verifierad.
- Kommentar: ”Omedelbart” återger att bearbetningen startar direkt, inte att den bara sker i en rak/omedelbar riktning.

## Historiska nycklar utan aktuell källväg

- Position 11808: `component::dominos::services::order::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11809: `component::dominos::services::order::fields::order_entity_id::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11810: `component::dominos::services::order::fields::order_entity_id::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11811: `component::dominos::services::order::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11842: `component::climate::selector::hvac_mode::options::auto` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11843: `component::climate::selector::hvac_mode::options::cool` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11844: `component::climate::selector::hvac_mode::options::dry` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11845: `component::climate::selector::hvac_mode::options::fan_only` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11846: `component::climate::selector::hvac_mode::options::heat` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11847: `component::climate::selector::hvac_mode::options::heat_cool` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11848: `component::climate::selector::hvac_mode::options::off` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11849: `component::climate::services::set_aux_heat::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11850: `component::climate::services::set_aux_heat::fields::aux_heat::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11851: `component::climate::services::set_aux_heat::fields::aux_heat::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11852: `component::climate::services::set_aux_heat::name` (tidigare rapporterad; markerad för källvägsuppföljning)

## Status

Nästa position: **11918**. Granskningen fortsätter; Core-omfattningen är inte färdig.
