# Home Assistant Core, batch 94: position 11918–12037

## Omfattning och verifiering

120 rader hämtades live och granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` samt tidigare rapporter: 110 direkta aktuella källmatchningar, sex referensrader och fyra historiska nycklar utan aktuell källväg. Alla 120 hade tidigare rapporttäckning. De historiska nycklarna är markerade för källvägsuppföljning.

38 aktuella svenska värden ändrades och verifierades genom API-readback; 78 aktuella texter behölls. De sex referenskanterna matchar live på engelska och svenska mot elva mål. Platshållare 120/120, tomma mål 0, pluraler 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-sv kompletterades med relevanta svenska ord/namn och regressioner; 20/20 tester passerade.

Källkontroller: Elgato-identify blinkar lampan; ELK M1-manualen anger att Stay Instant tar bort inpasseringsfördröjningen och Night Instant även aktiverar nattzonerna.

## Aktuella nycklar

### `component::image_processing::services::scan::name`
- Befintlig svenska: Skanna
- Granskad svenska: Skanna
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::button::services::press::description`
- Befintlig svenska: Trycker på en knapp.
- Granskad svenska: Trycker på en knapp.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::button::services::press::name`
- Befintlig svenska: Tryck på knapp
- Granskad svenska: Tryck på knappen
- Ändring sparad och API-verifierad.
- Kommentar: Bestämd form passar knappens UI-etikett.

### `component::calendar::services::create_event::description`
- Befintlig svenska: Lägger till en ny kalenderhändelse.
- Granskad svenska: Lägger till en ny kalenderhändelse.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::description::description`
- Befintlig svenska: En mer fullständig beskrivning av händelsen än den som ges i sammanfattningen.
- Granskad svenska: En mer fullständig beskrivning av händelsen än den som ges i sammanfattningen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::description::name`
- Befintlig svenska: Beskrivning
- Granskad svenska: Beskrivning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::end_date::description`
- Befintlig svenska: Det datum då heldagsevenemanget ska avslutas (exklusivt).
- Granskad svenska: Slutdatum för heldagshändelsen. Datumet räknas inte med i händelsen.
- Ändring sparad och API-verifierad.
- Kommentar: Förklarar att slutdatumet är exklusivt och inte ingår i heldagshändelsen.

### `component::calendar::services::create_event::fields::end_date::name`
- Befintlig svenska: Slutdatum
- Granskad svenska: Slutdatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::end_date_time::description`
- Befintlig svenska: Datum och tid då händelsen ska avslutas.
- Granskad svenska: Datum och tid då händelsen ska avslutas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::end_date_time::name`
- Befintlig svenska: Sluttid
- Granskad svenska: Sluttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::in::description`
- Befintlig svenska: Antal dagar eller veckor tills evenemanget ska skapas.
- Granskad svenska: Antal dagar eller veckor tills evenemanget ska skapas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::in::name`
- Befintlig svenska: Om
- Granskad svenska: Om
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::location::description`
- Befintlig svenska: Plats för evenemanget.
- Granskad svenska: Plats för evenemanget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::location::name`
- Befintlig svenska: Plats
- Granskad svenska: Plats
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::start_date::description`
- Befintlig svenska: Det datum då heldagsevenemanget ska börja.
- Granskad svenska: Det datum då heldagsevenemanget ska börja.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::start_date::name`
- Befintlig svenska: Startdatum
- Granskad svenska: Startdatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::start_date_time::description`
- Befintlig svenska: Datum och tid då händelsen ska starta.
- Granskad svenska: Datum och tid då händelsen ska börja.
- Ändring sparad och API-verifierad.
- Kommentar: Använder naturlig svensk verbform för när händelsen börjar.

### `component::calendar::services::create_event::fields::start_date_time::name`
- Befintlig svenska: Starttid
- Granskad svenska: Starttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::fields::summary::description`
- Befintlig svenska: Definierar den korta sammanfattningen eller ämnet för händelsen.
- Granskad svenska: Kort sammanfattning eller ämne för händelsen.
- Ändring sparad och API-verifierad.
- Kommentar: Tar bort den mekaniska översättningen av defines och beskriver fältet direkt.

### `component::calendar::services::create_event::fields::summary::name`
- Befintlig svenska: Sammanfattning
- Granskad svenska: Sammanfattning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::calendar::services::create_event::name`
- Befintlig svenska: Skapa kalenderhändelse
- Granskad svenska: Skapa kalenderhändelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::cloud::services::remote_connect::description`
- Befintlig svenska: Gör instansgränssnittet tillgängligt utanför det lokala nätverket genom att aktivera din Home Assistant Link-anslutning.
- Granskad svenska: Gör gränssnittet i din Home Assistant-instans tillgängligt utanför det lokala nätverket genom att aktivera Home Assistant Link.
- Ändring sparad och API-verifierad.
- Kommentar: Gör tydligt att det är gränssnittet i instansen som blir åtkomligt utifrån.

### `component::cloud::services::remote_connect::name`
- Befintlig svenska: Aktivera fjärråtkomst till Home Assistant Link
- Granskad svenska: Aktivera fjärråtkomst till Home Assistant Link
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::cloud::services::remote_disconnect::description`
- Befintlig svenska: Kopplar bort instansgränssnittet från Home Assistant Link. Detta inaktiverar åtkomst till det utanför ditt lokala nätverk.
- Granskad svenska: Kopplar från Home Assistant Link för den här instansen. Då går det inte längre att komma åt gränssnittet utanför det lokala nätverket.
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar vad som kopplas från och vilken åtkomst som upphör.

### `component::cloud::services::remote_disconnect::name`
- Befintlig svenska: Inaktivera fjärråtkomst till Home Assistant Link
- Granskad svenska: Inaktivera fjärråtkomst till Home Assistant Link
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::demo::services::randomize_device_tracker_data::description`
- Befintlig svenska: Demonstrerar hur man använder en enhetsspårare för att se var enheterna befinner sig.
- Granskad svenska: Visar hur enhetsspårare kan användas för att se var enheter befinner sig.
- Ändring sparad och API-verifierad.
- Kommentar: Kortare och mer direkt beskrivning av demonstrationen.

### `component::demo::services::randomize_device_tracker_data::name`
- Befintlig svenska: Slumpa enhetsspårningsdata
- Granskad svenska: Slumpa enhetsspårarnas platsdata
- Ändring sparad och API-verifierad.
- Kommentar: Anger att det är enhetsspårarnas platsdata som slumpas.

### `component::ecobee::services::create_vacation::description`
- Befintlig svenska: Skapar ett semesterläge på den valda termostaten. Start-/slutdatum och start-/sluttid måste anges tillsammans för att dessa parametrar ska få effekt. Om start-/slutdatum och tid inte anges startar semesterläget omedelbart och varar i 14 dagar (om den inte tas bort tidigare).
- Granskad svenska: Skapar ett semesterläge på den valda termostaten. Startdatum, slutdatum, starttid och sluttid måste anges tillsammans för att parametrarna ska användas. Om inget av dessa värden anges börjar semesterläget omedelbart och pågår i 14 dagar (om det inte tas bort tidigare).
- Ändring sparad och API-verifierad.
- Kommentar: Räknar upp de fyra datum-/tidsvärdena separat och klargör standardbeteendet när inga anges.

### `component::ecobee::services::create_vacation::fields::cool_temp::description`
- Befintlig svenska: Kyltemperatur under semesterläget.
- Granskad svenska: Kyltemperatur under semesterläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::cool_temp::name`
- Befintlig svenska: Kyltemperatur
- Granskad svenska: Kyltemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::end_date::description`
- Befintlig svenska: Datum då semestern avslutas i formatet YYYY-MM-DD (valfritt, 14 dagar framåt om det inte anges tillsammans med "End time").
- Granskad svenska: Datum då semesterläget slutar, i formatet YYYY-MM-DD (valfritt; om det inte anges tillsammans med sluttiden används datumet 14 dagar framåt).
- Ändring sparad och API-verifierad.
- Kommentar: Översätter det refererade fältnamnet End time och gör standarddatumet tydligt.

### `component::ecobee::services::create_vacation::fields::end_date::name`
- Befintlig svenska: Slutdatum
- Granskad svenska: Slutdatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::end_time::description`
- Befintlig svenska: Tidpunkt för semesterlägets slut, i termostatens lokala tid. Anges i 24-timmarsformatet "HH:MM:SS".
- Granskad svenska: Tidpunkt för semesterlägets slut, i termostatens lokala tid. Anges i 24-timmarsformatet "HH:MM:SS".
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::end_time::name`
- Befintlig svenska: Sluttid
- Granskad svenska: Sluttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::entity_id::description`
- Befintlig svenska: Ecobee-termostat på vilken semesterläget ska skapas.
- Granskad svenska: ecobee-termostat där semesterläget ska skapas.
- Ändring sparad och API-verifierad.
- Kommentar: Rätar upp svensk grammatik och bevarar varumärkets gemena stavning.

### `component::ecobee::services::create_vacation::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::fan_min_on_time::description`
- Befintlig svenska: Minsta antal minuter att köra fläkten varje timme under semesterläget.
- Granskad svenska: Minsta antal minuter som fläkten ska vara igång varje timme under semesterläget.
- Ändring sparad och API-verifierad.
- Kommentar: ”Vara igång” är naturligare för fläktens minsta drifttid.

### `component::ecobee::services::create_vacation::fields::fan_min_on_time::name`
- Befintlig svenska: Fläktens minsta drifttid
- Granskad svenska: Minsta drifttid för fläkten
- Ändring sparad och API-verifierad.
- Kommentar: Tydligare etikett för minimitiden som fläkten ska vara igång.

### `component::ecobee::services::create_vacation::fields::fan_mode::description`
- Befintlig svenska: Fläktläge på termostaten under semesterläget.
- Granskad svenska: Fläktläge på termostaten under semesterläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::fan_mode::name`
- Befintlig svenska: Fläktläge
- Granskad svenska: Fläktläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::heat_temp::description`
- Befintlig svenska: Uppvärmningstemperatur under semesterläget.
- Granskad svenska: Uppvärmningstemperatur under semesterläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::heat_temp::name`
- Befintlig svenska: Uppvärmningstemperatur
- Granskad svenska: Uppvärmningstemperatur
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::start_date::description`
- Befintlig svenska: Datum då semestern börjar i formatet YYYY-MM-DD (valfritt, omedelbart om det inte anges tillsammans med "Starttid").
- Granskad svenska: Datum då semesterläget börjar, i formatet YYYY-MM-DD (valfritt; om det inte anges tillsammans med starttiden börjar läget omedelbart).
- Ändring sparad och API-verifierad.
- Kommentar: Översätter Start time och skiljer datumfältets standardbeteende från formatangivelsen.

### `component::ecobee::services::create_vacation::fields::start_date::name`
- Befintlig svenska: Startdatum
- Granskad svenska: Startdatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::start_time::description`
- Befintlig svenska: Tidpunkt då semesterläget börjar, i termostatens lokala tid. Anges i 24-timmarsformatet "HH:MM:SS".
- Granskad svenska: Tidpunkt då semesterläget börjar, i termostatens lokala tid. Anges i 24-timmarsformatet "HH:MM:SS".
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::start_time::name`
- Befintlig svenska: Starttid
- Granskad svenska: Starttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::vacation_name::description`
- Befintlig svenska: Namn på semesterläget som ska skapas; måste vara unikt för termostaten.
- Granskad svenska: Namn på semesterläget som ska skapas; måste vara unikt för termostaten.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::create_vacation::fields::vacation_name::name`
- Befintlig svenska: Semesterlägets namn
- Granskad svenska: Namn på semesterläget
- Ändring sparad och API-verifierad.
- Kommentar: Tydligare svensk fältetikett; synkad till delete-aliaset.

### `component::ecobee::services::create_vacation::name`
- Befintlig svenska: Skapa semesterläge
- Granskad svenska: Skapa semesterläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::delete_vacation::description`
- Befintlig svenska: Tar bort ett semesterläge på den valda termostaten.
- Granskad svenska: Tar bort semesterläget från den valda termostaten.
- Ändring sparad och API-verifierad.
- Kommentar: En vacation tas bort från termostaten; lägesformuleringen harmoniseras med skapa-tjänsten.

### `component::ecobee::services::delete_vacation::fields::entity_id::description`
- Befintlig svenska: Ecobee-termostat på vilken du ska radera ett semesterläge.
- Granskad svenska: ecobee-termostat där semesterläget ska tas bort.
- Ändring sparad och API-verifierad.
- Kommentar: Korrigerar preposition och meningsbyggnad.

### `component::ecobee::services::delete_vacation::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::delete_vacation::fields::vacation_name::description`
- Befintlig svenska: Namn på det semesterläge som ska raderas.
- Granskad svenska: Namn på det semesterläge som ska raderas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::delete_vacation::fields::vacation_name::name`
- Befintlig svenska: Semesterlägets namn
- Granskad svenska: Namn på semesterläget
- Ändring sparad och API-verifierad.
- Kommentar: Synkat till det gemensamma fältnamnet semesterläge.

### `component::ecobee::services::delete_vacation::name`
- Befintlig svenska: Ta bort semesterläge
- Granskad svenska: Ta bort semesterläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::description`
- Befintlig svenska: Återupptar det programmerade schemat.
- Granskad svenska: Återupptar det programmerade schemat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::fields::entity_id::description`
- Befintlig svenska: Namn på entiteter som ska ändras.
- Granskad svenska: Namn på entiteter som ska ändras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::fields::resume_all::description`
- Befintlig svenska: Återuppta alla händelser och återgå till det schemalagda programmet.
- Granskad svenska: Återuppta alla händelser och återgå till det schemalagda programmet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::fields::resume_all::name`
- Befintlig svenska: Återuppta alla
- Granskad svenska: Återuppta alla
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::resume_program::name`
- Befintlig svenska: Återuppta program
- Granskad svenska: Återuppta program
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_dst_mode::description`
- Befintlig svenska: Aktiverar/inaktiverar automatisk sommartid.
- Granskad svenska: Aktiverar eller inaktiverar automatisk omställning till och från sommartid.
- Ändring sparad och API-verifierad.
- Kommentar: Uttrycker automatisk växling åt båda hållen mellan sommar- och vintertid.

### `component::ecobee::services::set_dst_mode::fields::dst_enabled::description`
- Befintlig svenska: Aktivera automatisk omställning till sommartid från vintertid.
- Granskad svenska: Aktivera automatisk omställning till och från sommartid.
- Ändring sparad och API-verifierad.
- Kommentar: Uttrycker att automatisk omställning sker till och från sommartid.

### `component::ecobee::services::set_dst_mode::fields::dst_enabled::name`
- Befintlig svenska: Sommartid aktiverad
- Granskad svenska: Sommartid aktiverad
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_dst_mode::name`
- Befintlig svenska: Ställ in läge för sommartid
- Granskad svenska: Ställ in läge för sommartid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_fan_min_on_time::description`
- Befintlig svenska: Ställer in den minsta tid som fläkten ska gå per timme.
- Granskad svenska: Ställer in den minsta tid som fläkten ska vara igång varje timme.
- Ändring sparad och API-verifierad.
- Kommentar: ”Vara igång” är naturligare i beskrivningen av minsta drifttid.

### `component::ecobee::services::set_fan_min_on_time::fields::entity_id::description`
- Befintlig svenska: Namn på entiteter som ska ändras.
- Granskad svenska: Namn på entiteter som ska ändras.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_fan_min_on_time::fields::entity_id::name`
- Befintlig svenska: Entitet
- Granskad svenska: Entitet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_fan_min_on_time::fields::fan_min_on_time::description`
- Befintlig svenska: Minsta antal minuter som fläkten ska köras varje timme.
- Granskad svenska: Minsta antal minuter som fläkten ska köras varje timme.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_fan_min_on_time::fields::fan_min_on_time::name`
- Befintlig svenska: Fläktens minsta drifttid
- Granskad svenska: Minsta drifttid för fläkten
- Ändring sparad och API-verifierad.
- Kommentar: Harmoniserat med Ecobees skapa-semester-fält.

### `component::ecobee::services::set_fan_min_on_time::name`
- Befintlig svenska: Ställ in fläktens minsta drifttid
- Granskad svenska: Ställ in fläktens minsta drifttid
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_mic_mode::description`
- Befintlig svenska: Aktiverar/inaktiverar Alexa-mikrofon (endast för Ecobee 4).
- Granskad svenska: Aktiverar eller inaktiverar mikrofonen för Alexa (endast på ecobee 4).
- Ändring sparad och API-verifierad.
- Kommentar: Naturligare svensk fras för att aktivera mikrofonen för Alexa.

### `component::ecobee::services::set_mic_mode::fields::mic_enabled::description`
- Befintlig svenska: Aktivera Alexa-mikrofon.
- Granskad svenska: Aktivera mikrofonen för Alexa.
- Ändring sparad och API-verifierad.
- Kommentar: Gör kopplingen mellan mikrofonen och Alexa tydlig.

### `component::ecobee::services::set_mic_mode::fields::mic_enabled::name`
- Befintlig svenska: Mikrofon aktiverad
- Granskad svenska: Mikrofon aktiverad
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_mic_mode::name`
- Befintlig svenska: Ställ in mikrofonläge
- Granskad svenska: Ställ in mikrofonläge
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_occupancy_modes::description`
- Befintlig svenska: Aktiverar/inaktiverar lägena Smart Home/Away och Follow Me.
- Granskad svenska: Aktiverar/inaktiverar lägena Smart Home/Away och Follow Me.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_occupancy_modes::fields::auto_away::description`
- Befintlig svenska: Aktivera Smart Home/Away-läge.
- Granskad svenska: Aktivera Smart Home/Away-läge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_occupancy_modes::fields::auto_away::name`
- Befintlig svenska: Auto bortaläge
- Granskad svenska: Automatiskt bortaläge
- Ändring sparad och API-verifierad.
- Kommentar: Svensk benämning i stället för den oidiomatiska ”Auto bortaläge”.

### `component::ecobee::services::set_occupancy_modes::fields::follow_me::description`
- Befintlig svenska: Aktivera Follow Me-läget.
- Granskad svenska: Aktivera Follow Me-läget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_occupancy_modes::fields::follow_me::name`
- Befintlig svenska: Följ mig
- Granskad svenska: Följ mig
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::ecobee::services::set_occupancy_modes::name`
- Befintlig svenska: Ställ in närvarolägen
- Granskad svenska: Ställ in närvarolägen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elgato::services::identify::description`
- Befintlig svenska: Identifierar en Elgato-lampa. Blinkar ljuset, vilket kan vara användbart som visuell avisering.
- Granskad svenska: Identifierar en Elgato-lampa genom att få den att blinka, till exempel för att ge en visuell avisering.
- Ändring sparad och API-verifierad.
- Kommentar: Rättar sakförhållandet: lampan blinkar för att identifieras.

### `component::elgato::services::identify::name`
- Befintlig svenska: Identifiera
- Granskad svenska: Identifiera
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_home_instant::description`
- Befintlig svenska: Aktiverar Elk-M1 i läge direkt hemma.
- Granskad svenska: Aktiverar Elk-M1 i hemmaläge utan inpasseringsfördröjning.
- Ändring sparad och API-verifierad.
- Kommentar: ELK-dokumentationen anger att instant-läget tar bort inpasseringsfördröjningen.

### `component::elkm1::services::alarm_arm_home_instant::fields::code::description`
- Befintlig svenska: Larmkod för att aktivera larmpanelen.
- Granskad svenska: Larmkod för att aktivera larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_home_instant::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_home_instant::name`
- Befintlig svenska: Aktivera larmet i hemmaläge direkt
- Granskad svenska: Aktivera larm i hemmaläge utan inpasseringsfördröjning
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver hemmaläget och att inpasseringsfördröjningen tas bort.

### `component::elkm1::services::alarm_arm_night_instant::description`
- Befintlig svenska: Aktiverar Elk-M1 i läge direkt natt.
- Granskad svenska: Aktiverar Elk-M1 i nattläge utan inpasseringsfördröjning.
- Ändring sparad och API-verifierad.
- Kommentar: ELK-dokumentationen anger att night instant tar bort inpasseringsfördröjningen.

### `component::elkm1::services::alarm_arm_night_instant::fields::code::description`
- Befintlig svenska: Larmkod för att aktivera larmpanelen.
- Granskad svenska: Larmkod för att aktivera larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_night_instant::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_night_instant::name`
- Befintlig svenska: Aktivera larmet i nattläge direkt
- Granskad svenska: Aktivera larm i nattläge utan inpasseringsfördröjning
- Ändring sparad och API-verifierad.
- Kommentar: Beskriver nattläget och att inpasseringsfördröjningen tas bort.

### `component::elkm1::services::alarm_arm_vacation::description`
- Befintlig svenska: Aktiverar Elk-M1 i semesterläge.
- Granskad svenska: Aktiverar Elk-M1 i semesterläge.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_vacation::fields::code::description`
- Befintlig svenska: Larmkod för att aktivera larmpanelen.
- Granskad svenska: Larmkod för att aktivera larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_vacation::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_arm_vacation::name`
- Befintlig svenska: Larma till semesterläge
- Granskad svenska: Aktivera semesterläge
- Ändring sparad och API-verifierad.
- Kommentar: Korrekt svensk tjänsteetikett för aktivering av semesterläge.

### `component::elkm1::services::alarm_bypass::description`
- Befintlig svenska: Förbikopplar alla zoner för området.
- Granskad svenska: Förbikopplar alla zoner för området.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_bypass::fields::code::description`
- Befintlig svenska: Larmkod för att tillåta förbikoppling av larmpanelen.
- Granskad svenska: Larmkod för att tillåta förbikoppling av larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_bypass::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_bypass::name`
- Befintlig svenska: Förbikoppling av larm
- Granskad svenska: Förbikoppling av larm
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_clear_bypass::description`
- Befintlig svenska: Tar bort förbikoppling på alla zoner för området.
- Granskad svenska: Tar bort förbikopplingen för alla zoner i området.
- Ändring sparad och API-verifierad.
- Kommentar: Klargör att förbikopplingen tas bort för områdets zoner.

### `component::elkm1::services::alarm_clear_bypass::fields::code::description`
- Befintlig svenska: Larmkod för att godkänna borttagning av förbikopplingen i larmpanelen.
- Granskad svenska: Larmkod för att godkänna borttagning av förbikopplingen i larmpanelen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_clear_bypass::fields::code::name`
- Befintlig svenska: Kod
- Granskad svenska: Kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_clear_bypass::name`
- Befintlig svenska: Rensa förbikoppling av larm
- Granskad svenska: Ta bort zonernas förbikoppling
- Ändring sparad och API-verifierad.
- Kommentar: Gör klart att tjänsten återställer zonerna genom att ta bort förbikopplingen.

### `component::elkm1::services::alarm_display_message::description`
- Befintlig svenska: Visar ett meddelande på alla Elk-M1-knappsatser för ett område.
- Granskad svenska: Visar ett meddelande på alla Elk-M1-knappsatser för ett område.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::beep::description`
- Befintlig svenska: 0=inget pip, 1=pip.
- Granskad svenska: 0=inget pip, 1=pip.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::beep::name`
- Befintlig svenska: Pip (ljudsignal)
- Granskad svenska: Pip (ljudsignal)
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::clear::description`
- Befintlig svenska: 0=rensa meddelande, 1=rensa meddelande med *-knappen, 2=visa tills tidsgränsen löper ut.
- Granskad svenska: 0 = rensa meddelandet, 1 = rensa meddelandet med *-knappen, 2 = visa det tills tidsgränsen löper ut.
- Ändring sparad och API-verifierad.
- Kommentar: Förtydligar instruktionerna för varje numeriskt alternativ.

### `component::elkm1::services::alarm_display_message::fields::clear::name`
- Befintlig svenska: Rensa
- Granskad svenska: Rensa
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::line1::description`
- Befintlig svenska: Upp till 16 texttecken (korta av om texten är längre).
- Granskad svenska: Högst 16 tecken. Längre text kortas av.
- Ändring sparad och API-verifierad.
- Kommentar: Klargör gränsen och vad som händer med längre text; line2-aliaset följer samma värde.

### `component::elkm1::services::alarm_display_message::fields::line1::name`
- Befintlig svenska: Rad 1
- Granskad svenska: Rad 1
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::line2::description`
- Befintlig svenska: Upp till 16 texttecken (korta av om texten är längre).
- Granskad svenska: Högst 16 tecken. Längre text kortas av.
- Ändring sparad och API-verifierad.
- Kommentar: Synkat med den gemensamma line1-beskrivningen.

### `component::elkm1::services::alarm_display_message::fields::line2::name`
- Befintlig svenska: Rad 2
- Granskad svenska: Rad 2
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::fields::timeout::description`
- Befintlig svenska: Hur länge meddelandet ska visas; 0=för alltid, högst 65535.
- Granskad svenska: Hur länge meddelandet ska visas; 0 = utan tidsgräns, högst 65 535.
- Ändring sparad och API-verifierad.
- Kommentar: Använder naturligt ”utan tidsgräns” och svensk siffergruppering.

### `component::elkm1::services::alarm_display_message::fields::timeout::name`
- Befintlig svenska: Tidsgräns
- Granskad svenska: Tidsgräns
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::alarm_display_message::name`
- Befintlig svenska: Meddelande på larmdisplayen
- Granskad svenska: Meddelande på larmdisplayen
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell källtext; befintlig översättning behölls.

### `component::elkm1::services::sensor_counter_refresh::description`
- Befintlig svenska: Uppdaterar värdet på en räknare från panelen.
- Granskad svenska: Uppdaterar räknarvärdet från larmpanelen.
- Ändring sparad och API-verifierad.
- Kommentar: Specificerar att värdet hämtas från larmpanelen.

## Historiska nycklar utan aktuell källväg

- Position 11945: `component::ebusd::services::write::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11946: `component::ebusd::services::write::fields::call::description` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11947: `component::ebusd::services::write::fields::call::name` (tidigare rapporterad; markerad för källvägsuppföljning)
- Position 11948: `component::ebusd::services::write::name` (tidigare rapporterad; markerad för källvägsuppföljning)

## Status

Nästa position: **12038**. Granskningen fortsätter; Core-omfattningen är inte färdig.
