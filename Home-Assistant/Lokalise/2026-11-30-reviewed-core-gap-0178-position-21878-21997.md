# Home Assistant Core – batch 178 (Lokalise-positioner 21 878–21 997)

Granskningsdatum: 2026-11-30
Källrevision: `e43044911650f7fb5e25d9b1a54a701264b8f14f`
Lokalise-projekt: `130246255a974bd3b5e8a1.51616605`

## Resultat

Alla 120 positioner granskades mot aktuell Core-källa, tidigare rapporter, Home Assistant-TM och referensägare. 77 strängar matchar aktuell källtext direkt, 13 är referenser och 30 historiska nycklar saknar aktuell källväg. Samtliga 30 saknade nycklar har rapporterats tidigare och utesluts ur aktiv TMX. Inga aktiva mål är tomma; inga pluralnycklar eller platshållaravvikelser hittades.

31 värden ändrades i Lokalise och lästes tillbaka: 27 huvudnycklar samt fyra generic camera options-referenser som inte synkades automatiskt. De övriga 59 aktuella målen behölls. Alla 13 referenskanter matchar efter uppdateringen. Aktiv TMX omfattar 90 aktuella strängar.

## Ändrade strängar


### `component::vicare::entity::sensor::ess_discharge_today::name`

- EN: Battery discharge today
- Före: Batteriurladdning i dag
- Efter: Energi urladdad från batteriet i dag
- Skäl: Det här är en ackumulerad energimängd, så etiketten anger energi som har tagits ur batteriet i dag i stället för en abstrakt urladdning.
- Kontroll: sparad och API-avläst.

### `component::vicare::entity::sensor::ess_discharge_total::name`

- EN: Battery discharge total
- Före: Batteriurladdning totalt
- Efter: Total energi urladdad från batteriet
- Skäl: Anger den ackumulerade energimängden som har tagits ur batteriet och följer samma term som de granskade ViCare-periodsensorerna.
- Kontroll: sparad och API-avläst.

### `component::rova::config::abort::invalid_rova_area`

- EN: Rova does not collect at this address
- Före: Rova hämtar inte på denna adress
- Efter: Rova hämtar inte avfall på den här adressen.
- Skäl: Rova hämtar avfall på adressen; avfall preciserar vad som hämtas och den här adressen låter naturligare än denna adress.
- Kontroll: sparad och API-avläst.

### `component::rova::config::error::invalid_rova_area`

- EN: Rova does not collect at this address
- Före: Rova hämtar inte på denna adress
- Efter: Rova hämtar inte avfall på den här adressen.
- Skäl: Samma felmeddelande som abortnyckeln; anger uttryckligen att det gäller avfallshämtning.
- Kontroll: sparad och API-avläst.

### `component::starlink::entity::time::sleep_end::name`

- EN: Sleep end
- Före: Sovtid slut
- Efter: Sluttid för sovschemat
- Skäl: Tydlig svensk tidsentitet och parallell med starttiden för Starlinks sovschema.
- Kontroll: sparad och API-avläst.

### `component::starlink::entity::time::sleep_start::name`

- EN: Sleep start
- Före: Sovtid start
- Efter: Starttid för sovschemat
- Skäl: Tydlig svensk tidsentitet och parallell med sluttiden för Starlinks sovschema.
- Kontroll: sparad och API-avläst.

### `component::reolink::entity::sensor::hdd_storage::name`

- EN: HDD {hdd_index} storage
- Före: HDD{hdd_index}-diskanvändning
- Efter: Lagringsanvändning för HDD {hdd_index}
- Skäl: Bibliotekets hdd_storage returnerar procent använt lagringsutrymme; gör den befintliga disk-användningsbetydelsen idiomatisk och behåller HDD som lagringstyp.
- Kontroll: sparad och API-avläst.

### `component::reolink::entity::sensor::sd_storage::name`

- EN: SD {hdd_index} storage
- Före: SD{hdd_index}-diskanvändning
- Efter: Lagringsanvändning för SD-kort {hdd_index}
- Skäl: Bibliotekets hdd_storage returnerar procent använt lagringsutrymme; benämner SD som SD-kort i stället för disk och behåller indexplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::generic::config::error::unable_still_load_auth`

- EN: Unable to load valid image from still image URL: The camera may require a user name and password, or they are not correct.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Kameran kan kräva användarnamn och lösenord, eller så är de felaktiga.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Kameran kan kräva ett användarnamn och lösenord, eller så är inloggningsuppgifterna felaktiga.
- Skäl: Ändrar den pluraliska URL för stillbilder till den aktuella stillbildens URL och gör klart att det är inloggningsuppgifterna som kan vara felaktiga.
- Kontroll: sparad och API-avläst.

### `component::generic::config::error::unable_still_load_no_image`

- EN: Unable to load valid image from still image URL: No image was returned.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Ingen bild returnerades.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Ingen bild returnerades.
- Skäl: Ändrar den pluraliska URL för stillbilder till den aktuella stillbildens URL; behåller betydelsen av att inget bildsvar kom.
- Kontroll: sparad och API-avläst.

### `component::generic::config::error::unable_still_load_not_found`

- EN: Unable to load valid image from still image URL: The URL was not found on the server.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: URL:en hittades inte på servern.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: URL:en hittades inte på servern.
- Skäl: Ändrar den pluraliska URL för stillbilder till den aktuella stillbildens URL och behåller serverns 404-betydelse.
- Kontroll: sparad och API-avläst.

### `component::generic::config::error::unable_still_load_server_error`

- EN: Unable to load valid image from still image URL: The camera replied with a server error.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Kameran svarade med ett serverfel.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Kameran svarade med ett serverfel.
- Skäl: Ändrar den pluraliska URL för stillbilder till den aktuella stillbildens URL och behåller kamerans serverfel som orsak.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::lifetime_battery_charged::name`

- EN: Lifetime battery energy charged
- Före: Livstid batteri energi laddat
- Efter: Total energi som har laddats in i batteriet
- Skäl: Källkoden använder ackumulerad energienhet och energy_received; anger total energi som har laddats in i batteriet.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::lifetime_battery_charged_phase::name`

- EN: Lifetime battery energy charged {phase_name}
- Före: Livstid batteri energi laddat {phase_name}
- Efter: Total energi som har laddats in i batteriet {phase_name}
- Skäl: Samma ackumulerade laddningsmängd med den oförändrade fasplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::lifetime_battery_discharged::name`

- EN: Lifetime battery energy discharged
- Före: Livstid batteri energi urladdat
- Efter: Total energi som har laddats ur batteriet
- Skäl: Källkoden använder ackumulerad energienhet och energy_delivered; anger total energi som har laddats ur batteriet.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::lifetime_battery_discharged_phase::name`

- EN: Lifetime battery energy discharged {phase_name}
- Före: Livstid batteri energi urladdat {phase_name}
- Efter: Total energi som har laddats ur batteriet {phase_name}
- Skäl: Samma ackumulerade urladdningsmängd med den oförändrade fasplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_metering_status::name`

- EN: Metering status storage CT
- Före: Mätstatus lagring CT
- Efter: Mätstatus för lagringens strömtransformator
- Skäl: CT betyder strömtransformator; skriver ut den svenska termen och beskriver statusen för energilagringens mätning.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_metering_status_phase::name`

- EN: Metering status storage CT {phase_name}
- Före: Mätstatus lagring CT {phase_name}
- Efter: Mätstatus för lagringens strömtransformator {phase_name}
- Skäl: Samma mätstatus med den oförändrade fasplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_status_flags::name`

- EN: Meter status flags active storage CT
- Före: Mätstatus flaggor aktiv lagring CT
- Efter: Antal aktiva statusflaggor för lagringens strömtransformator
- Skäl: Källkoden räknar aktiva statusflaggor; gör antal och sambandet med lagringens strömtransformator tydliga.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_status_flags_phase::name`

- EN: Meter status flags active storage CT {phase_name}
- Före: Mätstatus flaggor aktiv lagring CT {phase_name}
- Efter: Antal aktiva statusflaggor för lagringens strömtransformator {phase_name}
- Skäl: Samma antal aktiva statusflaggor med den oförändrade fasplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_voltage::name`

- EN: Voltage storage CT
- Före: Spänning lagring CT
- Efter: Spänning för lagringens strömtransformator
- Skäl: Skriver ut CT som strömtransformator och gör det tydligt att spänningen hör till lagringsmätningen.
- Kontroll: sparad och API-avläst.

### `component::enphase_envoy::entity::sensor::storage_ct_voltage_phase::name`

- EN: Voltage storage CT {phase_name}
- Före: Spänning lagring CT {phase_name}
- Efter: Spänning för lagringens strömtransformator {phase_name}
- Skäl: Samma spänningsmätning med den oförändrade fasplatshållaren.
- Kontroll: sparad och API-avläst.

### `component::rachio::services::start_watering::description`

- EN: Starts a single zone, a schedule or any number of smart hose timers.
- Före: Startar en enskild zon, ett schema eller valfritt antal smarta slangtimers.
- Efter: Startar en enskild zon, ett schema eller valfritt antal smarta bevattningstimers för trädgårdsslang.
- Skäl: Beskriver slanganslutna bevattningstimerenheter med idiomatisk svensk term i stället för direktöversättningen slangtimer.
- Kontroll: sparad och API-avläst.

### `component::rachio::services::start_watering::fields::duration::description`

- EN: Number of minutes to run. For sprinkler zones the maximum duration is 3 hours, or 24 hours for smart hose timers. Leave empty for schedules.
- Före: Antal minuter att köra. För sprinklerzoner är den maximala varaktigheten 3 timmar, eller 24 timmar för smarta slangtimers. Lämna tomt för scheman.
- Efter: Antal minuter som zonen ska köras. För sprinklerzoner är den maximala körtiden 3 timmar och för smarta bevattningstimers för trädgårdsslang 24 timmar. Lämna tomt för scheman.
- Skäl: Samma enhetsterm som tjänstebeskrivningen och tydliggör att gränsen gäller körtiden.
- Kontroll: sparad och API-avläst.

### `component::risco::entity::binary_sensor::ac_trouble::name`

- EN: A/C trouble
- Före: AC-problem
- Efter: Problem med nätspänningen
- Skäl: A/C syftar här på växelströmsmatningen till larmsystemet; nätspänningen är en begriplig statusetikett.
- Kontroll: sparad och API-avläst.

### `component::risco::entity::binary_sensor::box_tamper::name`

- EN: Box tamper
- Före: Box sabotage
- Efter: Sabotage på larmcentralens kapsling
- Skäl: Källans sabotageklass gäller skyddet mot ingrepp i larmcentralens kapsling; ersätter den oklara box sabotage.
- Kontroll: sparad och API-avläst.

### `component::aurora_abb_powerone::entity::sensor::i_leak_dcdc::name`

- EN: DC-DC leak current
- Före: DC-DC läckström
- Efter: DC-DC-läckström
- Skäl: Fogar den svenska tekniska sammansättningen korrekt med bindestreck efter DC-DC.
- Kontroll: sparad och API-avläst.

### `component::generic::options::error::unable_still_load_auth`

- EN: Unable to load valid image from still image URL: The camera may require a user name and password, or they are not correct.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Kameran kan kräva användarnamn och lösenord, eller så är de felaktiga.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Kameran kan kräva ett användarnamn och lösenord, eller så är inloggningsuppgifterna felaktiga.
- Skäl: Referensaliaset hade inte synkats automatiskt. Ägarnyckeln uppdaterades och detta mål skrevs separat och API-lästes tillbaka så att engelska och svenska nu matchar ägaren.
- Kontroll: sparad och API-avläst.

### `component::generic::options::error::unable_still_load_no_image`

- EN: Unable to load valid image from still image URL: No image was returned.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Ingen bild returnerades.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Ingen bild returnerades.
- Skäl: Referensaliaset hade inte synkats automatiskt. Ägarnyckeln uppdaterades och detta mål skrevs separat och API-lästes tillbaka så att engelska och svenska nu matchar ägaren.
- Kontroll: sparad och API-avläst.

### `component::generic::options::error::unable_still_load_not_found`

- EN: Unable to load valid image from still image URL: The URL was not found on the server.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: URL:en hittades inte på servern.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: URL:en hittades inte på servern.
- Skäl: Referensaliaset hade inte synkats automatiskt. Ägarnyckeln uppdaterades och detta mål skrevs separat och API-lästes tillbaka så att engelska och svenska nu matchar ägaren.
- Kontroll: sparad och API-avläst.

### `component::generic::options::error::unable_still_load_server_error`

- EN: Unable to load valid image from still image URL: The camera replied with a server error.
- Före: Det gick inte att läsa in en giltig bild från URL:en för stillbilder: Kameran svarade med ett serverfel.
- Efter: Det gick inte att läsa in en giltig bild från URL:en för stillbilden: Kameran svarade med ett serverfel.
- Skäl: Referensaliaset hade inte synkats automatiskt. Ägarnyckeln uppdaterades och detta mål skrevs separat och API-lästes tillbaka så att engelska och svenska nu matchar ägaren.
- Kontroll: sparad och API-avläst.

## Referenser och osäkra fall

Alla 13 referenskanter hämtades om efter sparandet; engelsk källtext och svensk måltext matchar respektive ägare. De fyra generic camera options-nycklarna hade inte synkats automatiskt och uppdaterades därför separat till ägarens nya värden.

Rova är en avfallsintegrering med sensorer för bland annat bio-, pappers-, plast- och restavfall, så `collect` avser avfallshämtning. Reolink-biblioteket definierar `hdd_storage` som använd lagring i procent; översättningarna benämner nu HDD respektive SD-kort och behåller indexplatshållaren.

Osäkert: Risco `A/C trouble` och `Box tamper` är larmstatusar. `Problem med nätspänningen` och `Sabotage på larmcentralens kapsling` är kontextuella översättningar, men den exakta svenska texten i Riscos paneldokumentation kunde inte bekräftas. Lämna denna uppföljning synlig för senare kontroll.

## Verktyg och validering

`svlang skrivregler` hittade inga skrivregelfel. Hunspell flaggade bara HDD/hdd och name/phase-tokenfragment från produktnamn och platshållare; inga svenska felstavningar hittades och inga ord lades till i hunspell-sv. Inget tydligt fel eller saknad funktion upptäcktes i verktygen i denna batch.

## Källor

- [Home Assistant Core – granskad källrevision](https://github.com/home-assistant/core/tree/e43044911650f7fb5e25d9b1a54a701264b8f14f/homeassistant/components) (komponenternas `strings.json` och källkod).
- [Reolink API: `hdd_storage`](https://github.com/starkillerOG/reolink_aio/blob/main/reolink_aio/api.py) (metodkommentaren anger använd lagring i procent).
- [Home Assistant Enphase Envoy-dokumentation](https://www.home-assistant.io/integrations/enphase_envoy/) beskriver CT som strömtransformatorer och användningen av Storage CT.
- [Rachio Smart Hose Timer](https://rachio.com/products/smart-hose-timer) bekräftar att termen avser Rachios slanganslutna bevattningstimer.

## Kvarstående uppföljning

Nästa granskade position: **21 998** (55 853 indexpositioner återstår i den aktuella genomgången). De 30 saknade källvägarna är dokumenterade historiska nycklar, utan att räknas som aktuell Core-text. Risco-termerna kräver fortsatt kontroll. Se `source-absent.json` och `review.json` för fullständig nyckellista och tidigare rapporthänvisningar.
