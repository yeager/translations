# Home Assistant Core, batch 111: position 13958–14077

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 103 direkta källmatchningar, 13 referenser och fyra historiska nycklar utan aktiv källväg. Alla fyra historiska källnycklar var tidigare rapporterade; två aktiva nycklar hade också tidigare fullnyckelgranskats.

Tio rättelser sparades och API-lästes tillbaka. 106 av de 116 aktiva värdena behölls. Alla 13 aliasreferenser matchar sina åtta ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd; naturlighetspoängen var 10,0/10. Hunspell-SV kompletterades med Base64, Toon, Toon-display och ljusstyrkeintervall; 20 tester passerade, commit `5fee1ec`. Återstående Hunspell-flaggor är UTC-interpunktion och datumformat. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13958. `component::timer::services::change::description`
- Engelska: Changes a timer by adding or subtracting a given duration.
- Befintlig svenska: Ändrar en timer genom att lägga till eller dra ifrån en viss tid.
- Granskad svenska: Ändrar en timer genom att lägga till eller dra ifrån en viss tid.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13959. `component::timer::services::change::fields::duration::description`
- Engelska: Duration to add to or subtract from the running timer.
- Befintlig svenska: Varaktighet som ska läggas till eller dras ifrån den pågående timern.
- Granskad svenska: Varaktighet som ska läggas till eller dras ifrån den pågående timern.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13960. `component::timer::services::change::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13961. `component::timer::services::change::name`
- Engelska: Change timer
- Befintlig svenska: Ändra timern
- Granskad svenska: Ändra timern
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13962. `component::timer::services::finish::description`
- Engelska: Finishes a running timer earlier than scheduled.
- Befintlig svenska: Avslutar en pågående timer tidigare än planerat.
- Granskad svenska: Avslutar en pågående timer tidigare än planerat.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13963. `component::timer::services::finish::name`
- Engelska: Finish timer
- Befintlig svenska: Avsluta timern
- Granskad svenska: Avsluta timern
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13964. `component::timer::services::pause::description`
- Engelska: Pauses a running timer, retaining the remaining duration for later continuation.
- Befintlig svenska: Pausar en pågående timer och behåller den återstående tiden för senare fortsättning.
- Granskad svenska: Pausar en pågående timer och behåller den återstående tiden för senare fortsättning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13965. `component::timer::services::pause::name`
- Engelska: Pause timer
- Befintlig svenska: Pausa timern
- Granskad svenska: Pausa timern
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13966. `component::timer::services::start::description`
- Engelska: Starts a timer or restarts it with a provided duration.
- Befintlig svenska: Startar en timer eller startar om den med en angiven varaktighet.
- Granskad svenska: Startar en timer eller startar om den med en angiven varaktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13967. `component::timer::services::start::fields::duration::description`
- Engelska: Custom duration to restart the timer with.
- Befintlig svenska: Anpassad varaktighet för att starta om timern med.
- Granskad svenska: Tidslängd som timern ska startas om med.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör den svenska meningen idiomatisk och behåller betydelsen att den valfria tidslängden används vid omstart.

### 13968. `component::timer::services::start::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13969. `component::timer::services::start::name`
- Engelska: Start timer
- Befintlig svenska: Starta timern
- Granskad svenska: Starta timern
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13970. `component::todoist::services::new_task::description`
- Engelska: Creates a new task and adds it to a project.
- Befintlig svenska: Skapar en ny uppgift och lägger till den i ett projekt.
- Granskad svenska: Skapar en ny uppgift och lägger till den i ett projekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13971. `component::todoist::services::new_task::fields::assignee::description`
- Engelska: The username of a shared project's member to assign this task to.
- Befintlig svenska: Användarnamnet på medlemmen i det delade projekt som uppgiften ska tilldelas.
- Granskad svenska: Användarnamnet på medlemmen i det delade projekt som uppgiften ska tilldelas.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13972. `component::todoist::services::new_task::fields::assignee::name`
- Engelska: Assignee
- Befintlig svenska: Tilldelad person
- Granskad svenska: Tilldelad person
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13973. `component::todoist::services::new_task::fields::content::description`
- Engelska: The name of the task.
- Befintlig svenska: Namnet på uppgiften.
- Granskad svenska: Namnet på uppgiften.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13974. `component::todoist::services::new_task::fields::content::name`
- Engelska: Content
- Befintlig svenska: Innehåll
- Granskad svenska: Innehåll
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13975. `component::todoist::services::new_task::fields::due_date::description`
- Engelska: The time this task is due, in format YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS, in UTC timezone.
- Befintlig svenska: Tidpunkten då uppgiften ska vara klar, i formatet YYYY-MM-DD eller YYYY-MM-DDTHH:MM:SS, i UTC-tidszon.
- Granskad svenska: Tidpunkt då uppgiften ska förfalla, angiven som YYYY-MM-DD eller YYYY-MM-DDTHH:MM:SS i tidszonen UTC.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar den oidiomatiska formuleringen ”i UTC-tidszon” och förtydligar att datum/tid anges i UTC.

### 13976. `component::todoist::services::new_task::fields::due_date::name`
- Engelska: Due date
- Befintlig svenska: Förfallodatum
- Granskad svenska: Förfallodatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13977. `component::todoist::services::new_task::fields::due_date_lang::description`
- Engelska: The language of 'Due date string'.
- Befintlig svenska: Språket för 'Due date string'.
- Granskad svenska: Språket som ska användas för att tolka förfallodatumet i fritext.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver språkparameterns funktion i Todoist i stället för att lämna ett engelskt fältnamn oöversatt.

### 13978. `component::todoist::services::new_task::fields::due_date_lang::name`
- Engelska: Due date language
- Befintlig svenska: Förfallodatumsspråk
- Granskad svenska: Språk för förfallodatum
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter en svårläst sammansättning med en tydlig fältetikett.

### 13979. `component::todoist::services::new_task::fields::due_date_string::description`
- Engelska: The time this task is due, in natural language.
- Befintlig svenska: Tidpunkten då uppgiften ska vara klar, angiven på naturligt språk.
- Granskad svenska: Tidpunkten då uppgiften ska vara klar, angiven på naturligt språk.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13980. `component::todoist::services::new_task::fields::due_date_string::name`
- Engelska: Due date string
- Befintlig svenska: Förfallodatum som text
- Granskad svenska: Förfallodatum som text
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13981. `component::todoist::services::new_task::fields::labels::description`
- Engelska: Any labels that you want to apply to this task, separated by a comma.
- Befintlig svenska: Alla etiketter som du vill använda för den här uppgiften, åtskilda av ett kommatecken.
- Granskad svenska: Etiketter som du vill lägga till på uppgiften, åtskilda med kommatecken.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att etiketterna läggs till på uppgiften och rättar den missvisande singularformen ”ett kommatecken”.

### 13982. `component::todoist::services::new_task::fields::labels::name`
- Engelska: Labels
- Befintlig svenska: Etiketter
- Granskad svenska: Etiketter
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13983. `component::todoist::services::new_task::fields::priority::description`
- Engelska: The priority of this task, from 1 (normal) to 4 (urgent).
- Befintlig svenska: Prioriteten för denna uppgift, från 1 (normal) till 4 (brådskande).
- Granskad svenska: Prioriteten för denna uppgift, från 1 (normal) till 4 (brådskande).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13984. `component::todoist::services::new_task::fields::priority::name`
- Engelska: Priority
- Befintlig svenska: Prioritet
- Granskad svenska: Prioritet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13985. `component::todoist::services::new_task::fields::project::description`
- Engelska: The name of the project this task should belong to.
- Befintlig svenska: Namnet på det projekt som denna uppgift ska tillhöra.
- Granskad svenska: Namnet på det projekt som denna uppgift ska tillhöra.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13986. `component::todoist::services::new_task::fields::project::name`
- Engelska: Project
- Befintlig svenska: Projekt
- Granskad svenska: Projekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13987. `component::todoist::services::new_task::fields::reminder_date::description`
- Engelska: When the user should be reminded of this task, in format YYYY-MM-DDTHH:MM:SS, in UTC timezone.
- Befintlig svenska: Tidpunkten då användaren ska påminnas om uppgiften, i formatet YYYY-MM-DDTHH:MM:SS, i UTC-tidszon.
- Granskad svenska: Tidpunkt då användaren ska påminnas om uppgiften, angiven som YYYY-MM-DDTHH:MM:SS i tidszonen UTC.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar den oidiomatiska formuleringen ”i UTC-tidszon” och förtydligar UTC-formatet.

### 13988. `component::todoist::services::new_task::fields::reminder_date::name`
- Engelska: Reminder date
- Befintlig svenska: Påminnelsedatum
- Granskad svenska: Påminnelsedatum
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13989. `component::todoist::services::new_task::fields::reminder_date_lang::description`
- Engelska: The language of 'Reminder date string'.
- Befintlig svenska: Språket för 'Reminder date string'.
- Granskad svenska: Språket som ska användas för att tolka påminnelsetexten.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver språkparameterns funktion i stället för att lämna ett engelskt fältnamn oöversatt.

### 13990. `component::todoist::services::new_task::fields::reminder_date_lang::name`
- Engelska: Reminder date language
- Befintlig svenska: Påminnelsedatumsspråk
- Granskad svenska: Språk för påminnelsetext
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter en svårläst sammansättning med en tydlig fältetikett.

### 13991. `component::todoist::services::new_task::fields::reminder_date_string::description`
- Engelska: When the user should be reminded of this task, in natural language.
- Befintlig svenska: Tidpunkten då användaren ska påminnas om uppgiften, angiven på naturligt språk.
- Granskad svenska: Tidpunkten då användaren ska påminnas om uppgiften, angiven på naturligt språk.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13992. `component::todoist::services::new_task::fields::reminder_date_string::name`
- Engelska: Reminder date string
- Befintlig svenska: Påminnelsedatum som text
- Granskad svenska: Påminnelsedatum som text
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13993. `component::todoist::services::new_task::name`
- Engelska: Create task
- Befintlig svenska: Skapa uppgift
- Granskad svenska: Skapa uppgift
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13998. `component::totalconnect::services::arm_away_instant::description`
- Engelska: Arms away with zero entry delay.
- Befintlig svenska: Aktiverar bortaläge utan fördröjning.
- Granskad svenska: Aktiverar bortaläge utan fördröjning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13999. `component::totalconnect::services::arm_away_instant::name`
- Engelska: Arm away instant
- Befintlig svenska: Aktivera bortaläge omedelbart
- Granskad svenska: Aktivera bortaläge omedelbart
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14000. `component::totalconnect::services::arm_home_instant::description`
- Engelska: Arms home with zero entry delay.
- Befintlig svenska: Aktiverar hemmaläge utan fördröjning.
- Granskad svenska: Aktiverar hemmaläge utan fördröjning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14001. `component::totalconnect::services::arm_home_instant::name`
- Engelska: Arm home instant
- Befintlig svenska: Aktivera hemmaläge omedelbart
- Granskad svenska: Aktivera hemmaläge omedelbart
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14002. `component::tplink::services::random_effect::description`
- Engelska: Sets a random effect.
- Befintlig svenska: Ställer in en slumpmässig effekt.
- Granskad svenska: Ställer in en slumpmässig effekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14003. `component::tplink::services::random_effect::fields::backgrounds::description`
- Engelska: List of HSV sequences (Max 16).
- Befintlig svenska: Lista över HSV-sekvenser (högst 16).
- Granskad svenska: Lista över HSV-sekvenser (högst 16).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14004. `component::tplink::services::random_effect::fields::backgrounds::name`
- Engelska: Backgrounds
- Befintlig svenska: Bakgrunder
- Granskad svenska: Bakgrunder
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14005. `component::tplink::services::random_effect::fields::brightness::description`
- Engelska: Initial brightness.
- Befintlig svenska: Inledande ljusstyrka.
- Granskad svenska: Inledande ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14006. `component::tplink::services::random_effect::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14007. `component::tplink::services::random_effect::fields::brightness_range::description`
- Engelska: Range of brightness.
- Befintlig svenska: Intervall för ljusstyrka.
- Granskad svenska: Intervall för ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14008. `component::tplink::services::random_effect::fields::brightness_range::name`
- Engelska: Brightness range
- Befintlig svenska: Ljusstyrkeintervall
- Granskad svenska: Ljusstyrkeintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14009. `component::tplink::services::random_effect::fields::duration::description`
- Engelska: Duration.
- Befintlig svenska: Varaktighet.
- Granskad svenska: Varaktighet.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14010. `component::tplink::services::random_effect::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14011. `component::tplink::services::random_effect::fields::fadeoff::description`
- Engelska: Fade off.
- Befintlig svenska: Tona ut.
- Granskad svenska: Tona ut.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14012. `component::tplink::services::random_effect::fields::fadeoff::name`
- Engelska: Fade off
- Befintlig svenska: Tona ut
- Granskad svenska: Tona ut
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14013. `component::tplink::services::random_effect::fields::hue_range::description`
- Engelska: Range of hue.
- Befintlig svenska: Intervall för nyans.
- Granskad svenska: Intervall för nyans.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14014. `component::tplink::services::random_effect::fields::hue_range::name`
- Engelska: Hue range
- Befintlig svenska: Nyansintervall
- Granskad svenska: Nyansintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14015. `component::tplink::services::random_effect::fields::init_states::description`
- Engelska: Initial HSV sequence.
- Befintlig svenska: Initial HSV-sekvens.
- Granskad svenska: Initial HSV-sekvens.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14016. `component::tplink::services::random_effect::fields::init_states::name`
- Engelska: Initial states
- Befintlig svenska: Initiala tillstånd
- Granskad svenska: Initiala tillstånd
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14017. `component::tplink::services::random_effect::fields::random_seed::description`
- Engelska: Random seed.
- Befintlig svenska: Slumpfrö.
- Granskad svenska: Slumpfrö.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14018. `component::tplink::services::random_effect::fields::random_seed::name`
- Engelska: Random seed
- Befintlig svenska: Slumpfrö
- Granskad svenska: Slumpfrö
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14019. `component::tplink::services::random_effect::fields::saturation_range::description`
- Engelska: Range of saturation.
- Befintlig svenska: Mättnadsintervall.
- Granskad svenska: Mättnadsintervall.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14020. `component::tplink::services::random_effect::fields::saturation_range::name`
- Engelska: Saturation range
- Befintlig svenska: Mättnadsintervall
- Granskad svenska: Mättnadsintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14021. `component::tplink::services::random_effect::fields::segments::description`
- Engelska: List of segments (0 for all).
- Befintlig svenska: Lista över segment (0 för alla).
- Granskad svenska: Lista över segment (0 för alla).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14022. `component::tplink::services::random_effect::fields::segments::name`
- Engelska: Segments
- Befintlig svenska: Segment
- Granskad svenska: Segment
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14023. `component::tplink::services::random_effect::fields::transition::description`
- Engelska: Transition.
- Befintlig svenska: Övergång.
- Granskad svenska: Övergång.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14024. `component::tplink::services::random_effect::fields::transition::name`
- Engelska: Transition
- Befintlig svenska: Övergång
- Granskad svenska: Övergång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14025. `component::tplink::services::random_effect::fields::transition_range::description`
- Engelska: Range of transition.
- Befintlig svenska: Intervall för övergång.
- Granskad svenska: Intervall för övergång.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14026. `component::tplink::services::random_effect::fields::transition_range::name`
- Engelska: Transition range
- Befintlig svenska: Övergångsintervall
- Granskad svenska: Övergångsintervall
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14027. `component::tplink::services::random_effect::name`
- Engelska: Random effect
- Befintlig svenska: Slumpmässig effekt
- Granskad svenska: Slumpmässig effekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14028. `component::tplink::services::sequence_effect::description`
- Engelska: Sets a sequence effect.
- Befintlig svenska: Ställer in en sekvenseffekt.
- Granskad svenska: Ställer in en sekvenseffekt.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14029. `component::tplink::services::sequence_effect::fields::brightness::description`
- Engelska: Initial brightness.
- Befintlig svenska: Inledande ljusstyrka.
- Granskad svenska: Inledande ljusstyrka.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14030. `component::tplink::services::sequence_effect::fields::brightness::name`
- Engelska: Brightness
- Befintlig svenska: Ljusstyrka
- Granskad svenska: Ljusstyrka
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14031. `component::tplink::services::sequence_effect::fields::direction::description`
- Engelska: Direction.
- Befintlig svenska: Riktning.
- Granskad svenska: Riktning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14032. `component::tplink::services::sequence_effect::fields::direction::name`
- Engelska: Direction
- Befintlig svenska: Riktning
- Granskad svenska: Riktning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14033. `component::tplink::services::sequence_effect::fields::duration::description`
- Engelska: Duration.
- Befintlig svenska: Varaktighet.
- Granskad svenska: Varaktighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14034. `component::tplink::services::sequence_effect::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14035. `component::tplink::services::sequence_effect::fields::repeat_times::description`
- Engelska: Repetitions (0 for continuous).
- Befintlig svenska: Antal upprepningar (0 för kontinuerlig upprepning).
- Granskad svenska: Antal upprepningar (0 för kontinuerlig upprepning).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14036. `component::tplink::services::sequence_effect::fields::repeat_times::name`
- Engelska: Repetitions
- Befintlig svenska: Upprepningar
- Granskad svenska: Upprepningar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14037. `component::tplink::services::sequence_effect::fields::segments::description`
- Engelska: List of segments (0 for all).
- Befintlig svenska: Lista över segment (0 för alla).
- Granskad svenska: Lista över segment (0 för alla).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14038. `component::tplink::services::sequence_effect::fields::segments::name`
- Engelska: Segments
- Befintlig svenska: Segment
- Granskad svenska: Segment
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14039. `component::tplink::services::sequence_effect::fields::sequence::description`
- Engelska: List of HSV sequences (Max 16).
- Befintlig svenska: Lista över HSV-sekvenser (högst 16).
- Granskad svenska: Lista över HSV-sekvenser (högst 16).
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14040. `component::tplink::services::sequence_effect::fields::sequence::name`
- Engelska: Sequence
- Befintlig svenska: Sekvens
- Granskad svenska: Sekvens
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14041. `component::tplink::services::sequence_effect::fields::spread::description`
- Engelska: Speed of spread.
- Befintlig svenska: Spridningshastighet.
- Granskad svenska: Spridningshastighet.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14042. `component::tplink::services::sequence_effect::fields::spread::name`
- Engelska: Spread
- Befintlig svenska: Spridning
- Granskad svenska: Spridning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14043. `component::tplink::services::sequence_effect::fields::transition::description`
- Engelska: Transition.
- Befintlig svenska: Övergång.
- Granskad svenska: Övergång.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14044. `component::tplink::services::sequence_effect::fields::transition::name`
- Engelska: Transition
- Befintlig svenska: Övergång
- Granskad svenska: Övergång
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14045. `component::tplink::services::sequence_effect::name`
- Engelska: Sequence effect
- Befintlig svenska: Sekvenseffekt
- Granskad svenska: Sekvenseffekt
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14046. `component::transmission::services::add_torrent::description`
- Engelska: Adds a new torrent to download (URL, magnet link or Base64 encoded).
- Befintlig svenska: Lägger till en ny torrent att ladda ner (URL, magnetlänk eller Base64-kodad).
- Granskad svenska: Lägger till en torrent för nedladdning (URL, magnetlänk eller Base64-kodad data).
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Rättar den oidiomatiska konstruktionen ”torrent att ladda ner” och anger vad Base64-formen avser.

### 14047. `component::transmission::services::add_torrent::fields::entry_id::description`
- Engelska: ID of the config entry to use.
- Befintlig svenska: ID för den konfigurationspost som ska användas.
- Granskad svenska: ID för den konfigurationspost som ska användas.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 14048. `component::transmission::services::add_torrent::fields::entry_id::name`
- Engelska: Transmission entry
- Befintlig svenska: Transmission-konfigurationspost
- Granskad svenska: Transmission-konfigurationspost
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 14049. `component::transmission::services::add_torrent::fields::torrent::description`
- Engelska: URL, magnet link or Base64 encoded file.
- Befintlig svenska: URL, magnetlänk eller Base64-kodad fil.
- Granskad svenska: URL, magnetlänk eller Base64-kodad fil.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14050. `component::transmission::services::add_torrent::fields::torrent::name`
- Engelska: Torrent
- Befintlig svenska: Torrent
- Granskad svenska: Torrent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14051. `component::transmission::services::add_torrent::name`
- Engelska: Add torrent
- Befintlig svenska: Lägg till torrent
- Granskad svenska: Lägg till torrent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14052. `component::transmission::services::remove_torrent::description`
- Engelska: Removes a torrent.
- Befintlig svenska: Tar bort en torrent.
- Granskad svenska: Tar bort en torrent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14053. `component::transmission::services::remove_torrent::fields::delete_data::description`
- Engelska: Delete torrent data.
- Befintlig svenska: Tar bort torrentdata.
- Granskad svenska: Tar bort torrentdata.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14054. `component::transmission::services::remove_torrent::fields::delete_data::name`
- Engelska: Delete data
- Befintlig svenska: Ta bort data
- Granskad svenska: Ta bort data
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14055. `component::transmission::services::remove_torrent::fields::entry_id::description`
- Engelska: ID of the config entry to use.
- Befintlig svenska: ID för den konfigurationspost som ska användas.
- Granskad svenska: ID för den konfigurationspost som ska användas.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14056. `component::transmission::services::remove_torrent::fields::entry_id::name`
- Engelska: Transmission entry
- Befintlig svenska: Transmission-konfigurationspost
- Granskad svenska: Transmission-konfigurationspost
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14057. `component::transmission::services::remove_torrent::fields::id::description`
- Engelska: ID of a torrent.
- Befintlig svenska: ID för en torrent.
- Granskad svenska: ID för en torrent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14058. `component::transmission::services::remove_torrent::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14059. `component::transmission::services::remove_torrent::name`
- Engelska: Remove torrent
- Befintlig svenska: Ta bort torrent
- Granskad svenska: Ta bort torrent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14060. `component::transmission::services::start_torrent::description`
- Engelska: Starts a torrent.
- Befintlig svenska: Startar en torrent.
- Granskad svenska: Startar en torrent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14061. `component::transmission::services::start_torrent::fields::entry_id::description`
- Engelska: ID of the config entry to use.
- Befintlig svenska: ID för den konfigurationspost som ska användas.
- Granskad svenska: ID för den konfigurationspost som ska användas.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14062. `component::transmission::services::start_torrent::fields::entry_id::name`
- Engelska: Transmission entry
- Befintlig svenska: Transmission-konfigurationspost
- Granskad svenska: Transmission-konfigurationspost
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14063. `component::transmission::services::start_torrent::fields::id::description`
- Engelska: ID of a torrent.
- Befintlig svenska: ID för en torrent.
- Granskad svenska: ID för en torrent.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14064. `component::transmission::services::start_torrent::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14065. `component::transmission::services::start_torrent::name`
- Engelska: Start torrent
- Befintlig svenska: Starta torrent
- Granskad svenska: Starta torrent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14066. `component::transmission::services::stop_torrent::description`
- Engelska: Stops a torrent.
- Befintlig svenska: Stoppar en torrent.
- Granskad svenska: Stoppar en torrent.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14067. `component::transmission::services::stop_torrent::fields::entry_id::description`
- Engelska: ID of the config entry to use.
- Befintlig svenska: ID för den konfigurationspost som ska användas.
- Granskad svenska: ID för den konfigurationspost som ska användas.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14068. `component::transmission::services::stop_torrent::fields::entry_id::name`
- Engelska: Transmission entry
- Befintlig svenska: Transmission-konfigurationspost
- Granskad svenska: Transmission-konfigurationspost
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14069. `component::transmission::services::stop_torrent::fields::id::description`
- Engelska: ID of a torrent.
- Befintlig svenska: ID för en torrent.
- Granskad svenska: ID för en torrent.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14070. `component::transmission::services::stop_torrent::fields::id::name`
- Engelska: ID
- Befintlig svenska: ID
- Granskad svenska: ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14071. `component::transmission::services::stop_torrent::name`
- Engelska: Stop torrent
- Befintlig svenska: Stoppa torrent
- Granskad svenska: Stoppa torrent
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14072. `component::unifi::services::reconnect_client::description`
- Engelska: Tries to get wireless client to reconnect to UniFi Network.
- Befintlig svenska: Försöker få en trådlös klient att återansluta till UniFi-nätverket.
- Granskad svenska: Försöker få en trådlös klient att återansluta till UniFi-nätverket.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14073. `component::unifi::services::reconnect_client::fields::device_id::description`
- Engelska: The device that should be forced to reconnect to the wireless network.
- Befintlig svenska: Den enhet som ska tvingas att återansluta till det trådlösa nätverket.
- Granskad svenska: Den enhet som ska tvingas att återansluta till det trådlösa nätverket.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14074. `component::unifi::services::reconnect_client::fields::device_id::name`
- Engelska: Device
- Befintlig svenska: Enhet
- Granskad svenska: Enhet
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 14075. `component::unifi::services::reconnect_client::name`
- Engelska: Reconnect wireless client
- Befintlig svenska: Återanslut trådlös klient
- Granskad svenska: Återanslut trådlös klient
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 14076. `component::unifi::services::remove_clients::description`
- Engelska: Cleans up clients that have only been associated with the controller for a short period of time.
- Befintlig svenska: Rensar upp klienter som bara varit associerade med kontrollern en kort tid.
- Granskad svenska: Rensar bort klienter som bara varit kopplade till styrenheten för UniFi Network under en kort tid.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter den engelskpåverkade formuleringen ”associerade” och använder svensk term för controller.

### 14077. `component::unifi::services::remove_clients::name`
- Engelska: Remove clients from the UniFi Network
- Befintlig svenska: Tar bort klienter från UniFi-nätverket
- Granskad svenska: Tar bort klienter från UniFi-nätverket
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13994: `component::toon::services::update::description` — `Updates all entities with fresh data from Toon.` → `Uppdaterar alla entiteter med nya data från Toon.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13995: `component::toon::services::update::fields::display::description` — `Toon display to update.` → `Toon-display att uppdatera.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13996: `component::toon::services::update::fields::display::name` — `Display` → `Display`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13997: `component::toon::services::update::name` — `Update` → `Uppdatera`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53961 poster (91 nya och 29 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `0366a260794e61f2799aa28cbdced0e40be3919de733eef3edae9d75ace1a4ec`.

Nästa position: **14078**. Core-granskningen fortsätter; omfattningen är inte färdig.
