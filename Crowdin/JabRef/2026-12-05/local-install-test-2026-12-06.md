# Lokal JabRef-test — 2026-12-06

- Installerad version: JabRef 3.8.2 (`/usr/share/jabref/JabRef-3.8.2.jar`).
- Testad med JVM-systemlokalen `sv_SE`.
- Standardpaketet innehöll `Menu_sv.properties`: `File=&Fil` och `Edit=&Editera`.
- Användarlokal resursöverlagring korrigerar menyn till `File=&Arkiv`, `Edit=&Redigera`, `Edit_entry=&Redigera_post`, `Edit_preamble=Redigera_&preamble` och `Edit_strings=Redigera_&strängar`. Huvudresursens `Edit=Redigera` uppdaterades också; dess `File=Fil` behålls eftersom det inte är menyetiketten.
- Alla fem förekomsterna av `Editera` i de två installerade svenska resursfilerna ersattes med `Redigera` i överlagringen.
- Kontrollerat genom Java `ResourceBundle` med överlagringskatalogen först i classpath: `Menu.File=&Arkiv`, samtliga redigeringsetiketter börjar med `Redigera`, och `JabRef.Edit=Redigera`.
- Överlagringen finns lokalt i `/home/yeager/.local/share/jabref-sv-l10n/`; startaren är `/home/yeager/.local/bin/jabref-sv`.
- System-JAR-filen ändrades inte. Den vanliga JabRef-processen som redan körs behåller resurserna den laddade vid start; korrigeringarna används när appen startas med `jabref-sv` efter att den befintliga instansen stängts.
