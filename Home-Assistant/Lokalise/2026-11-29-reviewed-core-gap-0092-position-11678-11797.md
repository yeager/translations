# Home Assistant Core, batch 92: position 11678–11797

## Omfattning och verifiering

120 Lokalise-rader hämtades live och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter. 81 rader matchar direkt aktuell källtext, 15 referensrader har kontrollerats mot 26 liveägare och 24 äldre källvägar saknar aktuellt Core-blad. Samtliga 24 är täckta av tidigare rapporter och markerade som historiska, inte som aktuell Core-text.

66 textvärden ändrades i batchen och lästes tillbaka via API. 30 aktuella rader granskades och behölls oförändrade. Alla 15 referenskanter matchar engelska och svenska livevärden; inga tomma mål, platshållaravvikelser eller pluralfält.

`svlang skrivregler` och `svlang svengelska`: inga fynd. Hunspell flaggade endast produktnamn/identifierare och kodkonfigurationer, samt `kontrollpanelsvy`; det giltiga svenska sammansatta ordet lades till i båda ordböckerna och regressionstest. Hunspell-sv tester: 20/20.

## Ändringar i intervallet

### `component::blink::services::save_video::description`
- Före: Sparar det senast inspelade videoklippet till en lokal fil.
- Efter: Sparar det senast inspelade videoklippet till en lokal fil.
- Oförändrad efter granskning.

### `component::blink::services::save_video::fields::filename::description`
- Före: Filnamn för skrivbar sökväg (katalogen kan behöva inkluderas i allowlist_external_dirs i konfigurationen).
- Efter: Sökväg och filnamn för filen som ska sparas. Katalogen kan behöva anges i allowlist_external_dirs i konfigurationen.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::blink::services::save_video::fields::filename::name`
- Före: Filnamn
- Efter: Filnamn
- Oförändrad efter granskning.

### `component::blink::services::save_video::name`
- Före: Spara video
- Efter: Spara video
- Oförändrad efter granskning.

### `component::blink::services::trigger_camera::description`
- Före: Begär att kameran tar en ny bild.
- Efter: Begär att kameran tar en ny bild.
- Oförändrad efter granskning.

### `component::blink::services::trigger_camera::name`
- Före: Utlös kamera
- Efter: Ta en ny bild
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_fan_speed_tracked_state::description`
- Före: Ställer in den spårade fläkthastigheten för en Bond-fläkt.
- Efter: Ställer in den spårade fläkthastigheten för en Bond-fläkt.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_fan_speed_tracked_state::fields::entity_id::description`
- Före: Namn på entiteter där den spårade fläkthastigheten ska ställas in.
- Efter: Namn på entiteter där den spårade fläkthastigheten ska ställas in.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_fan_speed_tracked_state::fields::entity_id::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::bond::services::set_fan_speed_tracked_state::fields::speed::description`
- Före: Fläkthastighet i procent.
- Efter: Fläkthastighet i procent.
- Oförändrad efter granskning.

### `component::bond::services::set_fan_speed_tracked_state::fields::speed::name`
- Före: Fläkthastighet
- Efter: Fläkthastighet
- Oförändrad efter granskning.

### `component::bond::services::set_fan_speed_tracked_state::name`
- Före: Ställ in spårad fläkthastighet
- Efter: Ställ in spårad fläkthastighet
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_brightness_tracked_state::description`
- Före: Ställer in den spårade ljusstyrkan för en Bond-lampa.
- Efter: Ställer in den spårade ljusstyrkan för en Bond-lampa.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_brightness_tracked_state::fields::brightness::description`
- Före: Den spårade ljusstyrkan.
- Efter: Den spårade ljusstyrkan.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_brightness_tracked_state::fields::brightness::name`
- Före: Ljusstyrka
- Efter: Ljusstyrka
- Oförändrad efter granskning.

### `component::bond::services::set_light_brightness_tracked_state::fields::entity_id::description`
- Före: Namn på entiteter att ställa in spårad ljusstyrka för.
- Efter: Namn på entiteter att ställa in spårad ljusstyrka för.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_brightness_tracked_state::fields::entity_id::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::bond::services::set_light_brightness_tracked_state::name`
- Före: Ställ in spårad ljusstyrka
- Efter: Ställ in spårad ljusstyrka
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_power_tracked_state::description`
- Före: Ställer in det spårade effekttillståndet för en Bond-lampa.
- Efter: Ställer in det spårade effekttillståndet för en Bond-lampa.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_power_tracked_state::fields::entity_id::description`
- Före: Namn på entiteter där det spårade effekttillståndet ska ställas in.
- Efter: Namn på entiteter där det spårade effekttillståndet ska ställas in.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_power_tracked_state::fields::entity_id::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::bond::services::set_light_power_tracked_state::fields::power_state::description`
- Före: Det spårade effekttillståndet.
- Efter: Det spårade effekttillståndet.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_power_tracked_state::fields::power_state::name`
- Före: Effekttillstånd
- Efter: Effekttillstånd
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_light_power_tracked_state::name`
- Före: Ställ in spårat effekttillstånd för ljus
- Efter: Ställ in spårat effekttillstånd för lampa
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_switch_power_tracked_state::description`
- Före: Ställer in det spårade effekttillståndet för en Bond-brytare.
- Efter: Ställer in det spårade effekttillståndet för en Bond-brytare.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_switch_power_tracked_state::fields::entity_id::description`
- Före: Namn på entiteter där det spårade effekttillståndet ska ställas in.
- Efter: Namn på entiteter där det spårade effekttillståndet ska ställas in.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_switch_power_tracked_state::fields::entity_id::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::bond::services::set_switch_power_tracked_state::fields::power_state::description`
- Före: Det spårade effekttillståndet.
- Efter: Det spårade effekttillståndet.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_switch_power_tracked_state::fields::power_state::name`
- Före: Effekttillstånd
- Efter: Effekttillstånd
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::set_switch_power_tracked_state::name`
- Före: Ställ in spårat effekttillstånd för brytare
- Efter: Ställ in spårat effekttillstånd för brytare
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::start_decreasing_brightness::description`
- Före: Börjar att minska ljusstyrkan på en lampa (utfasad).
- Efter: Börjar minska ljusstyrkan på en lampa (föråldrad tjänst).
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::start_decreasing_brightness::name`
- Före: Påbörja minskning av ljusstyrka
- Efter: Börja minska ljusstyrkan
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::start_increasing_brightness::description`
- Före: Börjar att öka ljusstyrkan på en lampa (utfasad).
- Efter: Börjar öka ljusstyrkan på en lampa (föråldrad tjänst).
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::start_increasing_brightness::name`
- Före: Påbörja ökning av ljusstyrka
- Efter: Börja öka ljusstyrkan
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::stop::description`
- Före: Stoppar alla pågående åtgärder och tömmer kön (utfasad).
- Efter: Avbryter pågående åtgärder och tömmer kön (föråldrad tjänst).
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::bond::services::stop::name`
- Före: Stoppa
- Efter: Stoppa
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::browser::services::browse_url::description`
- Före: Öppnar en URL i standardwebbläsaren på Home Assistants värddator.
- Efter: Öppnar en URL i standardwebbläsaren på den dator där Home Assistant körs.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::browser::services::browse_url::fields::url::description`
- Före: URL att öppna.
- Efter: URL att öppna.
- Oförändrad efter granskning.

### `component::browser::services::browse_url::fields::url::name`
- Före: URL
- Efter: URL
- Oförändrad efter granskning.

### `component::browser::services::browse_url::name`
- Före: Bläddra
- Efter: Öppna webbadress
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::cast::services::show_lovelace_view::description`
- Före: Visar en kontrollpanelsvy på en Google Cast-enhet.
- Efter: Visar en kontrollpanelsvy på en Google Cast-enhet.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::cast::services::show_lovelace_view::fields::dashboard_path::description`
- Före: URL-sökvägen till den kontrollpanel som ska visas. Standard är `lovelace` om inget annat anges.
- Efter: URL-sökvägen till kontrollpanelen som ska visas. Om inget annat anges används `lovelace` som standard.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::cast::services::show_lovelace_view::fields::dashboard_path::name`
- Före: Sökväg till kontrollpanel
- Efter: Sökväg till kontrollpanel
- Oförändrad efter granskning.

### `component::cast::services::show_lovelace_view::fields::entity_id::description`
- Före: Mediespelarentitet som kontrollpanelsvyn ska visas på.
- Efter: Mediespelarentitet som kontrollpanelsvyn ska visas på.
- Oförändrad efter granskning.

### `component::cast::services::show_lovelace_view::fields::entity_id::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::cast::services::show_lovelace_view::fields::view_path::description`
- Före: Sökvägen för kontrollpanelsvyn som ska visas.
- Efter: Sökvägen för kontrollpanelsvyn som ska visas.
- Oförändrad efter granskning.

### `component::cast::services::show_lovelace_view::fields::view_path::name`
- Före: Sökväg till vy
- Efter: Sökväg till vy
- Oförändrad efter granskning.

### `component::cast::services::show_lovelace_view::name`
- Före: Visa kontrollpanelsvy via Google Cast
- Efter: Visa kontrollpanelsvy via Google Cast
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::channels::services::seek_backward::description`
- Före: Hoppar bakåt med ett visst antal sekunder.
- Efter: Hoppar bakåt det angivna antalet sekunder.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::channels::services::seek_backward::name`
- Före: Hoppa bakåt
- Efter: Hoppa bakåt
- Oförändrad efter granskning.

### `component::channels::services::seek_by::description`
- Före: Hoppar med ett angivet antal sekunder.
- Efter: Hoppar det angivna antalet sekunder.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::channels::services::seek_by::fields::seconds::description`
- Före: Antal sekunder att hoppa. Negativa tal hoppar bakåt.
- Efter: Antal sekunder att hoppa. Negativa tal hoppar bakåt.
- Oförändrad efter granskning.

### `component::channels::services::seek_by::fields::seconds::name`
- Före: Sekunder
- Efter: Sekunder
- Oförändrad efter granskning.

### `component::channels::services::seek_by::name`
- Före: Hoppa med
- Efter: Hoppa med
- Oförändrad efter granskning.

### `component::channels::services::seek_forward::description`
- Före: Hoppar framåt med ett visst antal sekunder.
- Efter: Hoppar framåt det angivna antalet sekunder.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::channels::services::seek_forward::name`
- Före: Hoppa framåt
- Efter: Hoppa framåt
- Oförändrad efter granskning.

### `component::cloudflare::services::update_records::description`
- Före: Utlöser manuellt en uppdatering av Cloudflare-poster.
- Efter: Utlöser manuellt en uppdatering av Cloudflare-posterna.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::cloudflare::services::update_records::name`
- Före: Uppdatera poster
- Efter: Uppdatera poster
- Oförändrad efter granskning.

### `component::color_extractor::services::turn_on::description`
- Före: Ställer in ljusets RGB-färg till den dominerande färgen i bilden som anges med URL eller filväg.
- Efter: Ställer in lampans RGB-färg till den dominerande färgen i bilden som anges med URL eller filväg.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::color_extractor::services::turn_on::fields::color_extract_path::description`
- Före: Den fullständiga systemsökvägen till bilden som RGB-värden ska extraheras från. Måste vara tillåten i allowlist_external_dirs.
- Efter: Den fullständiga systemsökvägen till bilden som RGB-värden ska extraheras från. Måste vara tillåten i allowlist_external_dirs.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::color_extractor::services::turn_on::fields::color_extract_path::name`
- Före: Sökväg
- Efter: Sökväg
- Oförändrad efter granskning.

### `component::color_extractor::services::turn_on::fields::color_extract_url::description`
- Före: URL för bilden som RGB-värden ska extraheras från. Måste vara tillåten i allowlist_external_urls.
- Efter: URL för bilden som RGB-värden ska extraheras från. Måste vara tillåten i allowlist_external_urls.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::color_extractor::services::turn_on::fields::color_extract_url::name`
- Före: URL
- Efter: URL
- Oförändrad efter granskning.

### `component::color_extractor::services::turn_on::name`
- Före: Slå på
- Efter: Slå på
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::command_line::services::reload::description`
- Före: Laddar om kommandoradskonfigurationen från YAML-konfigurationen.
- Efter: Laddar om kommandoradskonfigurationen från YAML-konfigurationen.
- Oförändrad efter granskning.

### `component::command_line::services::reload::name`
- Före: Ladda om
- Efter: Ladda om
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::counter::services::decrement::description`
- Före: Minskar en räknare med dess stegstorlek.
- Efter: Minskar en räknare med dess stegstorlek.
- Oförändrad efter granskning.

### `component::counter::services::decrement::name`
- Före: Minska räknare
- Efter: Minska räknare
- Oförändrad efter granskning.

### `component::counter::services::increment::description`
- Före: Ökar en räknare med dess stegstorlek.
- Efter: Ökar en räknare med dess stegstorlek.
- Oförändrad efter granskning.

### `component::counter::services::increment::name`
- Före: Öka räknare
- Efter: Öka räknare
- Oförändrad efter granskning.

### `component::counter::services::reset::description`
- Före: Återställer en räknare till dess ursprungliga värde.
- Efter: Återställer en räknare till dess ursprungliga värde.
- Oförändrad efter granskning.

### `component::counter::services::reset::name`
- Före: Nollställ räknare
- Efter: Nollställ räknare
- Oförändrad efter granskning.

### `component::counter::services::set_value::description`
- Före: Ställer in en räknare till ett specifikt värde.
- Efter: Ställer in en räknare till ett specifikt värde.
- Oförändrad efter granskning.

### `component::counter::services::set_value::fields::value::description`
- Före: Det nya räknarvärdet som entiteten ska ställas in på.
- Efter: Det nya räknarvärdet som entiteten ska ställas in på.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::counter::services::set_value::fields::value::name`
- Före: Värde
- Efter: Värde
- Oförändrad efter granskning.

### `component::counter::services::set_value::name`
- Före: Ställ in räknarvärde
- Efter: Ställ in räknarvärde
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::debugpy::services::start::description`
- Före: Startar fjärrfelsökaren för Python.
- Efter: Startar fjärrfelsökaren för Python.
- Oförändrad efter granskning.

### `component::debugpy::services::start::name`
- Före: Starta
- Efter: Starta
- Oförändrad efter granskning.

### `component::deconz::services::configure::description`
- Före: Konfigurerar attribut för antingen en enhetsändpunkt i deCONZ eller själva deCONZ-tjänsten.
- Efter: Konfigurerar attribut för en enhetsslutpunkt i deCONZ eller för själva deCONZ-tjänsten.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::bridgeid::description`
- Före: Unik sträng för varje deCONZ-hårdvara. Den kan hittas som en del av integrationsnamnet. Användbart om du kör flera deCONZ-integrationer.
- Efter: Unik sträng för varje deCONZ-hårdvara. Den ingår i integrationsnamnet och är användbar om du kör flera deCONZ-integrationer.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::bridgeid::name`
- Före: Bryggidentifierare
- Efter: Bryggidentifierare
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::data::description`
- Före: JSON-objekt med de data som du vill ändra.
- Efter: JSON-objekt med de data som du vill ändra.
- Oförändrad efter granskning.

### `component::deconz::services::configure::fields::data::name`
- Före: Nyttolast för konfiguration
- Efter: Konfigurationsdata
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::entity::description`
- Före: Representerar en specifik enhetsändpunkt i deCONZ.
- Efter: Anger en specifik enhetsslutpunkt i deCONZ.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::entity::name`
- Före: Entitet
- Efter: Entitet
- Oförändrad efter granskning.

### `component::deconz::services::configure::fields::field::description`
- Före: Sträng som representerar en fullständig sökväg till deCONZ-slutpunkten (när entiteten inte är angiven) eller en undersökväg till enhetssökvägen för entiteten (när entiteten är angiven).
- Efter: En sträng med en fullständig sökväg till en slutpunkt i deCONZ (om ingen entitet anges) eller en undersökväg under enhetens sökväg (om en entitet anges).
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::configure::fields::field::name`
- Före: Sökväg
- Efter: Sökväg
- Oförändrad efter granskning.

### `component::deconz::services::configure::name`
- Före: Konfigurera
- Efter: Konfigurera
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::device_refresh::description`
- Före: Uppdaterar tillgängliga enheter från deCONZ.
- Efter: Uppdaterar listan över tillgängliga enheter från deCONZ.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::device_refresh::fields::bridgeid::description`
- Före: Unik sträng för varje deCONZ-hårdvara. Den kan hittas som en del av integrationsnamnet. Användbart om du kör flera deCONZ-integrationer.
- Efter: Unik sträng för varje deCONZ-hårdvara. Den ingår i integrationsnamnet och är användbar om du kör flera deCONZ-integrationer.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::device_refresh::fields::bridgeid::name`
- Före: Bryggidentifierare
- Efter: Bryggidentifierare
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::device_refresh::name`
- Före: Uppdatera enheter
- Efter: Uppdatera enhetslistan
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::remove_orphaned_entries::description`
- Före: Rensar upp enheter och entiteter som blivit övergivna av deCONZ.
- Efter: Rensar bort poster för enheter och entiteter som blivit övergivna av deCONZ.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::remove_orphaned_entries::fields::bridgeid::description`
- Före: Unik sträng för varje deCONZ-hårdvara. Den kan hittas som en del av integrationsnamnet. Användbart om du kör flera deCONZ-integrationer.
- Efter: Unik sträng för varje deCONZ-hårdvara. Den ingår i integrationsnamnet och är användbar om du kör flera deCONZ-integrationer.
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::remove_orphaned_entries::fields::bridgeid::name`
- Före: Bryggidentifierare
- Efter: Bryggidentifierare
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

### `component::deconz::services::remove_orphaned_entries::name`
- Före: Ta bort övergivna poster
- Efter: Ta bort övergivna poster
- Kommentar: Granskad mot aktuell källtext; korrigering sparad och API-läst tillbaka.

## Historiska nycklar utan aktuell källväg

- 11682: `component::blink::services::send_pin::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11683: `component::blink::services::send_pin::fields::pin::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11684: `component::blink::services::send_pin::fields::pin::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11685: `component::blink::services::send_pin::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11688: `component::bluesound::services::clear_sleep_timer::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11689: `component::bluesound::services::clear_sleep_timer::fields::entity_id::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11690: `component::bluesound::services::clear_sleep_timer::fields::entity_id::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11691: `component::bluesound::services::clear_sleep_timer::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11692: `component::bluesound::services::join::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11693: `component::bluesound::services::join::fields::entity_id::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11694: `component::bluesound::services::join::fields::entity_id::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11695: `component::bluesound::services::join::fields::master::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11696: `component::bluesound::services::join::fields::master::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11697: `component::bluesound::services::join::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11698: `component::bluesound::services::set_sleep_timer::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11699: `component::bluesound::services::set_sleep_timer::fields::entity_id::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11700: `component::bluesound::services::set_sleep_timer::fields::entity_id::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11701: `component::bluesound::services::set_sleep_timer::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11702: `component::bluesound::services::unjoin::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11703: `component::bluesound::services::unjoin::fields::entity_id::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11704: `component::bluesound::services::unjoin::fields::entity_id::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11705: `component::bluesound::services::unjoin::name` (tidigare dokumenterad; följs som historisk nyckel)
- 11706: `component::bluetooth_tracker::services::update::description` (tidigare dokumenterad; följs som historisk nyckel)
- 11707: `component::bluetooth_tracker::services::update::name` (tidigare dokumenterad; följs som historisk nyckel)

## Status

Nästa position: **11798**. Core-granskningen fortsätter; omfattningen är inte färdig.
