---
layout: page
title: 'Vanliga frågor – allmänt'
---

* Ta inte bort den här raden (den visas inte)
{:toc}

### Var ska jag ställa frågor?

Vi välkomnar alla frågor och det finns flera sätt att nå F-Droids gemenskap:

* via [forumet eller chattrummen](https://f-droid.org/about/#contact)
* [ärendehanteraren](https://gitlab.com/fdroid/fdroidclient/issues) för
  själva Android-appen, även kallad klienten
* [ärendehanteraren](https://gitlab.com/fdroid/fdroidserver/issues) för
  utvecklarverktygen, även kallade servern
* [ärendehanteraren](https://gitlab.com/fdroid/rfp/issues) för paketering av
  nya appar
* [ärendehanteraren](https://gitlab.com/fdroid/fdroiddata/issues) för
  problem med publicerade appar

### Varför finns inte min favoritapp med?

Några vanliga skäl:

* Den är inte [fri
  programvara](https://www.gnu.org/philosophy/free-sw.html).
* Vi försöker ta med den, men det finns ett problem som vi försöker
  lösa. Kontrollera de öppna
  [sammanslagningsbegärandena](https://gitlab.com/fdroid/fdroiddata/-/merge_requests).
* Vi känner till den men har inte hunnit med den ännu. Sök i
  [ärendena](https://gitlab.com/fdroid/rfp/-/issues).
* Vi känner inte till den. Se [reglerna för
  inkludering](../Inclusion_Policy).

Om du i stället tror att appen följer reglerna för inkludering och ingen på
forumet faktiskt har tagit upp den kan du försöka bli först med att ta upp
den. Se [snabbstartsguiden för inskickning till
F-Droid](../Submitting_to_F-Droid_Quick_Start_Guide).


### Hur kan jag hålla reda på nya appar?

Det finns flera sätt att följa vilka nya appar som läggs till:

* I klienten visar fliken ”Senaste” de 200 senast uppdaterade apparna som
  har bra [beskrivningar och
  grafik](../All_About_Descriptions_Graphics_and_Screenshots)
* Om du inte har något emot ett detaljerat och möjligen omfattande
  informationsflöde som också innehåller uppdateringar och andra ändringar
  kan du prenumerera på [det här
  flödet](https://gitlab.com/fdroid/fdroiddata/commits/master.atom)
* I TWIF-inläggen berättar vi om nya appar och andra nyheter. Du kan
  prenumerera på [det här flödet](https://f-droid.org/feed.xml).

Vi har ännu inget särskilt användarvänligt flöde för nya tillägg som du kan
prenumerera på, men bidrag för att förbättra detta är välkomna.


### Är er bygg- och signeringsprocess säker?

Byggning och signering sker i en säker **frånkopplad** miljö, det vill säga
en som inte kan nås från internet. Varje paket byggs i en helt ny isolerad
virtuell maskinmiljö som kastas när bygget är klart. Byggmiljön är dessutom
helt skild från signeringsmiljön.

Så ja, såvitt vi vet är den säker. Precis som med allt annat på webbplatsen
bör du dock komma ihåg att detta är ett litet gemenskapsprojekt som du
använder på egen risk. Var försiktig med de behörigheter som appar begär när
du installerar dem, precis som med appar från andra håll, inklusive Google
Play. Installera inte om du är osäker.

För appar som byggs reproducerbart och signeras av ursprungsutvecklaren kan
du läsa mer på [den särskilda
sidan](https://f-droid.org/docs/Reproducible_Builds/#publishing-apks-with-the-upstream-developers-signature).

### Varför finns inte F-Droid på Google Play?

Välj ditt favoritskäl. Båda är sanna och giltiga:

* Vi använder inte proprietär programvara: Google Play är proprietär
  programvara.
* F-Droid är en app som ”konkurrerar” med Google Play och strider därför mot
  deras [användarvillkor (punkt
  4.5)](https://play.google.com/about/developer-distribution-agreement.html).


### Hur kan jag rapportera fel eller önska funktioner?

Använd [ärendehanteraren](https://gitlab.com/fdroid/fdroidclient/issues)
eller skicka e-post till <team@f-droid.org>. Du kan också diskutera dem på
[forumet eller i chattrummen](https://f-droid.org/about/#contact).
