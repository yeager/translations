# Jämförelsegranskning av äldre plattformsnycklar

Datum: 2026-11-29

## Underlag

Lokalise API läste tillbaka 678 nycklar (678 nyckelposter) för 339 entydiga äldre/aktuella par. 276 par har identisk svensk text; 63 skiljer sig och har granskats semantiskt nedan.

Förslagen är lokala och osparade. Ett försök att rätta det tydliga Yamaha-felet `DTS Neo:6 Bio` till `DTS Neo:6 Cinema` fick HTTP 403 från Lokalise; ingen ändring kunde sparas. Befintliga texter har inte skrivits över. “Medel” och lägre markerar fall där enhets-/produktkontext eller referensmål ska kontrolleras före skrivning.

| # | Fullständig nyckel | Svenska (äldre) | Svenska (aktuell) | Förslag | Säkerhet | Kommentar / uppföljning |
|---:|---|---|---|---|---|---|
| 1 | `component::accuweather::entity::sensor::pressure_tendency::state::falling` | Fallande | Sjunkande | Fallande | Hög | Barometertryckets tendens beskrivs som fallande; “sjunkande” antyder en pågående rörelse och är mindre idiomatiskt som etikett. |
| 2 | `component::airvisual::entity::sensor::pollutant_level::state::good` | God | Bra | Bra | Medel | “Good” som kvalitetsnivå är naturligt “Bra”; “God” fungerar också som adjektiv men blir mindre idiomatiskt som fristående nivå. |
| 3 | `component::harmony::entity::select::activities::state::power_off` | Stäng av | Avstängd | Avstängd | Hög | Tillståndsetikett “Power Off” ska beskriva läget, inte uppmana användaren att stänga av. |
| 4 | `component::homekit_controller::entity::select::ecobee_mode::state::sleep` | Viloläge | Sömn | Viloläge | Hög | Ecobee-läget Sleep är ett driftläge; “viloläge” är tydligare än substantivet “sömn”. |
| 5 | `component::lametric::entity::select::brightness_mode::state::auto` | Automatisk | Auto | Auto | Hög | Följer Home Assistants gemensamma kortform för auto. |
| 6 | `component::overkiz::entity::select::open_closed_pedestrian::state::pedestrian` | Fotgängare | Gångläge | Gångläge | Medel | Öppningsläge för gående; “fotgängare” betecknar personen, inte läget. |
| 7 | `component::overkiz::entity::sensor::battery::state::low` | Lågt | Låg | Låg | Hög | Batterinivån presenteras som ett tillstånd; gemensam svensk form är “Låg”. |
| 8 | `component::overkiz::entity::sensor::battery::state::verylow` | Väldigt lågt | Väldigt låg | Väldigt låg | Hög | Följer den gemensamma översättningen av very_low och kongruerar med underförstådd nivå. |
| 9 | `component::overkiz::entity::sensor::discrete_rssi_level::state::good` | Bra | God | Bra | Medel | Signalstyrka som kvalitetsnivå uttrycks idiomatiskt med “Bra”. |
| 10 | `component::overkiz::entity::sensor::discrete_rssi_level::state::verylow` | Mycket låg | Väldigt låg | Väldigt låg | Hög | Följer Home Assistants gemensamma very_low-term. |
| 11 | `component::overkiz::entity::sensor::sensor_room::state::clean` | Ren | Rent | Ren | Medel | Sensorvärdet gäller rumsstatus; adjektivet syftar på rummet (ett rum). |
| 12 | `component::overkiz::entity::sensor::sensor_room::state::dirty` | Smutsig | Smutsigt | Smutsigt | Medel | Nuvarande neutrumform stämmer om statusen beskriver rummet; behöver verifieras mot enhetens presentation. |
| 13 | `component::overkiz::entity::sensor::three_way_handle_direction::state::tilt` | Vinklad | Lutning | Lutning | Medel | “Tilt” är ett läges-/riktningsvärde; substantivet beskriver värdet bättre än “Vinklad”. |
| 14 | `component::tomorrowio::entity::sensor::health_concern::state::hazardous` | Farlig | Farligt | Farlig | Medel | Severity label för health concern; “Farlig” är idiomatisk fristående risknivå. Kontrollera plural/etikettkontext. |
| 15 | `component::tomorrowio::entity::sensor::health_concern::state::moderate` | Måttlig | Måttligt | Måttlig | Medel | Severity label passar bäst i utrumform som fristående nivå. |
| 16 | `component::tomorrowio::entity::sensor::pollen_index::state::high` | Högt | Hög | Hög | Hög | Följer HA:s gemensamma high-term för indexnivå. |
| 17 | `component::tomorrowio::entity::sensor::pollen_index::state::low` | Lågt | Låg | Låg | Hög | Följer HA:s gemensamma low-term för indexnivå. |
| 18 | `component::tomorrowio::entity::sensor::pollen_index::state::none` | Inget | Ingen | Ingen | Medel | Ingen pollen är naturlig betydelse för indexets None-värde; kontrollera om komponenten avser själva indexet (neutrum). |
| 19 | `component::tomorrowio::entity::sensor::pollen_index::state::very_high` | Väldigt högt | Väldigt hög | Väldigt hög | Hög | Följer gemensamma very_high-term och indexnivå. |
| 20 | `component::tomorrowio::entity::sensor::pollen_index::state::very_low` | Väldigt lågt | Väldigt låg | Väldigt låg | Hög | Följer gemensamma very_low-term och indexnivå. |
| 21 | `component::tomorrowio::entity::sensor::precipitation_type::state::none` | Inget | Ingen | Ingen | Hög | “Ingen nederbörd” är idiomatisk för None precipitation type. |
| 22 | `component::tractive::entity::sensor::tracker_state::state::system_shutdown_user` | Systemavstängning av användaren | Systemavstängning av användare | Systemavstängning av användaren | Medel | Läsbar händelseetikett; helst “Systemavstängning utlöst av användaren” om källan uttrycker initiativ. |
| 23 | `component::tractive::entity::sensor::tracker_state::state::system_startup` | Systemstart | Uppstart av systemet | Systemstart | Hög | Kort och etablerad svensk systemterm. |
| 24 | `component::tuya::entity::select::humidifier_spray_mode::state::auto` | Automatisk | Auto | Auto | Hög | Följer gemensam HA-term. |
| 25 | `component::tuya::entity::select::humidifier_spray_mode::state::health` | Hälsa | Hälsoläge | Hälsoläge | Medel | Spray mode-etiketten är ett läge, inte substantivet hälsa. |
| 26 | `component::tuya::entity::select::humidifier_spray_mode::state::sleep` | Sömnläge | Viloläge | Viloläge | Hög | Sleep är ett driftläge; använd samma term som för andra sleep modes. |
| 27 | `component::tuya::entity::select::light_mode::state::pos` | Indikera brytarens plats | Indikera inverterat brytarläge | Visa inverterat brytarläge | Medel | “Visa” är naturligare i inställningsbeskrivning än “indikera”; bevarar inverterat läge. |
| 28 | `component::tuya::entity::select::light_mode::state::relay` | Indikera brytarens på/av-läge | Indikera på/av-läge | Visa brytarens på/av-läge | Medel | Tar med att det är brytarens tillstånd som visas; tydligare än den nuvarande förkortade texten. |
| 29 | `component::tuya::entity::select::vacuum_cistern::state::high` | Högt | Hög | Hög | Hög | Hög nivå i cistern; gemensam nivåterm. |
| 30 | `component::tuya::entity::select::vacuum_cistern::state::low` | Lågt | Låg | Låg | Hög | Låg nivå i cistern; gemensam nivåterm. |
| 31 | `component::tuya::entity::select::vacuum_cistern::state::middle` | Mitten | Mellan | Medel | Medel | Storleks-/nivåalternativ i en låg–mellan–hög skala uttrycks bättre som “Medel”. |
| 32 | `component::tuya::entity::select::vacuum_collection::state::middle` | Mitten | Mellan | Medel | Medel | Collection size som kategorin small/middle/large; “Medel” är idiomatisk nivåetikett. |
| 33 | `component::tuya::entity::select::vacuum_mode::state::chargego` | Återgå till dockan | Återvänd till laddningsstation | Återvänd till laddningsstationen | Hög | Kompletterar bestämd artikel för den konkreta stationen. |
| 34 | `component::tuya::entity::select::vacuum_mode::state::random` | Slumpmässig | Slumpvis | Slumpmässigt | Medel | Tillstånd/val av körläge kräver adjektiv, inte adverbet “slumpvis”. |
| 35 | `component::tuya::entity::select::vacuum_mode::state::right_bow` | Båge åt höger | Båge höger | Båge åt höger | Hög | Naturlig riktningsfras; “Båge höger” blir telegramartat. |
| 36 | `component::tuya::entity::select::vacuum_mode::state::wall_follow` | Följ väggen | Följ vägg | Följ väggen | Hög | Bestämd form är idiomatisk när roboten följer rummets vägg. |
| 37 | `component::tuya::entity::sensor::air_quality::state::mild` | Mild | Måttlig | Måttlig | Medel | Kvalitetsnivån mild motsvarar måttlig i denna skala; källans kategorisering bör stämmas av mot integrationens dokumentation. |
| 38 | `component::wolflink::entity::sensor::state::state::abgasklappe` | Rökgasspjäll | Spjäll för rökgas | Rökgasspjäll | Hög | Etablerad svensk sammansättning; tydligare och mer idiomatisk än “spjäll för rökgas”. |
| 39 | `component::wolflink::entity::sensor::state::state::absenkstop` | Stopp för sänkningsläge | Stopp för sänkning | Stopp för temperatursänkning | Medel | Tydliggör att setback gäller temperatursänkning; behöver kontrolleras mot Wolflink-protokollets statusdefinition. |
| 40 | `component::wolflink::entity::sensor::state::state::aus` | Inaktiverad | Av | Av | Hög | Följer HA:s gemensamma off-term. |
| 41 | `component::wolflink::entity::sensor::state::state::auto` | Automatiskt | Auto | Auto | Hög | Följer HA:s gemensamma auto-term. |
| 42 | `component::wolflink::entity::sensor::state::state::automatik_aus` | Automatisk avstängning | Automatisk AV | Automatik av | Medel | Betecknar automatikens av-läge, inte en automatisk avstängningshändelse. |
| 43 | `component::wolflink::entity::sensor::state::state::automatik_ein` | Automatisk påslagning | Automatisk PÅ | Automatik på | Medel | Betecknar automatikens på-läge. |
| 44 | `component::wolflink::entity::sensor::state::state::deaktiviert` | Inaktiv | Inaktiverad | Inaktiverad | Hög | Följer HA:s gemensamma disabled-term; “inaktiv” är inte samma sak som disabled. |
| 45 | `component::wolflink::entity::sensor::state::state::eco` | Eco | Eko | Eko | Hög | Svensk översättning av Eco när det inte är ett produktnamn. |
| 46 | `component::wolflink::entity::sensor::state::state::ein` | Aktiverad | På | På | Hög | Följer HA:s gemensamma on-term. |
| 47 | `component::wolflink::entity::sensor::state::state::heizbetrieb` | Värmeläge | Uppvärmningsläge | Värmeläge | Medel | Etablerad och kort svensk term för heating mode i värmesystem. |
| 48 | `component::wolflink::entity::sensor::state::state::heizung` | Värmer | Uppvärmning | Uppvärmning | Medel | Substantiv etikett för värmedrift; “värmer” blir en ofullständig verbfras. |
| 49 | `component::wolflink::entity::sensor::state::state::initialisierung` | Initiering | Initialisering | Initialisering | Medel | Vanlig svensk teknisk term; alternativet “initiering” förekommer men är mindre specifikt här. |
| 50 | `component::wolflink::entity::sensor::state::state::kalibration_heizbetrieb` | Värmelägeskalibrering | Kalibrering av uppvärmningsläge | Kalibrering av värmeläge | Medel | Mer kompakt term för heating mode calibration, med samma betydelse. |
| 51 | `component::wolflink::entity::sensor::state::state::kalibration_kombibetrieb` | Kombilägeskalibrering | Kalibrering av kombiläge | Kalibrering av kombiläge | Medel | Behåller komponentens combi mode-term i läsbar svensk ordföljd. |
| 52 | `component::wolflink::entity::sensor::state::state::nachlauf_heizkreispumpe` | Eftergång för värmekretspump | Eftergång för värmekretspumpen | Eftergång för värmekretspumpen | Hög | Beskriver pumpens eftergång och har naturlig svensk bestämd form. |
| 53 | `component::wolflink::entity::sensor::state::state::spreizung_hoch` | dT är för stort | dT för stort | För stor temperaturskillnad | Medel | “dT too wide” avser för stor temperaturdifferens; undviker könsoklarhet i dT. |
| 54 | `component::wolflink::entity::sensor::state::state::ventilprufung` | Test av ventiler | Ventiltest | Ventiltest | Hög | Kompakt och idiomatisk sammansättning. |
| 55 | `component::wolflink::entity::sensor::state::state::warmwassernachlauf` | Eftergång för varmvatten | Varmvatteneftergång | Eftergång för varmvatten | Medel | Bevarar eftergångsbegreppet utan den oidiomatiska sammansättningen “varmvatteneftergång”. |
| 56 | `component::wolflink::entity::sensor::state::state::warmwasservorrang` | Varmvattenprioritet | Prioritet för varmvattenberedning | Prioritet för tappvarmvatten | Medel | DHW avser tappvarmvatten; “varmvattenberedning” kan misstolkas som själva uppvärmningsprocessen. |
| 57 | `component::xiaomi_miio::entity::select::led_brightness::state::bright` | Ljust | Ljus | Ljusstark | Medel | Beskriver LED-ljusets ljusstyrka tydligare än det tvetydiga “Ljus”. |
| 58 | `component::xiaomi_miio::entity::select::led_brightness::state::dim` | Dämpat | Dämpad | Dämpad | Medel | Adjektiv som beskriver LED-belysningens läge; verifiera parallellism med bright-etiketten. |
| 59 | `component::yamaha_musiccast::entity::select::dimmer::state::auto` | Automatiskt | Auto | Auto | Hög | Följer HA:s gemensamma auto-term. |
| 60 | `component::yamaha_musiccast::entity::select::zone_equalizer_mode::state::auto` | Automatiskt | Auto | Auto | Hög | Följer HA:s gemensamma auto-term. |
| 61 | `component::yamaha_musiccast::entity::select::zone_surr_decoder_type::state::auto` | Automatiskt | Auto | Auto | Hög | Följer HA:s gemensamma auto-term. |
| 62 | `component::yamaha_musiccast::entity::select::zone_surr_decoder_type::state::dts_neo6_cinema` | DTS Neo:6 Cinema | DTS Neo:6 Bio | DTS Neo:6 Cinema | Hög | Produkt-/formatnamnet måste behållas; nuvarande “Bio” är en verifierad felöversättning. |
| 63 | `component::yamaha_musiccast::entity::select::zone_tone_control_mode::state::auto` | Automatiskt | Auto | Auto | Hög | Följer HA:s gemensamma auto-term. |

## Sammanfattning

- 276 av 339 par har identisk svensk text.
- 63 par skiljer sig; samtliga finns med ovan.
- Ett tydligt fel är Yamaha `DTS Neo:6 Bio`; korrekt källtext och tidigare granskad TM-post visar `DTS Neo:6 Cinema`. Lokalise avvisade skrivningen med HTTP 403.
- Flera rader gäller fristående adjektiv vars genus beror på hur respektive integration presenterar tillståndet. Dessa förslag kräver kontextkontroll innan sparning.
- Lokalise-rollen måste få rätt att uppdatera translationer för att spara och markera de granskade värdena.
