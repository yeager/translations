---
layout: page
permalink: /docs/
title: Dokumentation
---

F-Droid är både ett förråd med verifierade fria Android-appar och en
komplett uppsättning verktyg för att skapa och driva en appbutik. Det är ett
projekt för fri programvara som drivs av gemenskapen och utvecklas av många
olika bidragsgivare. Här ingår också kompletta bygg- och utgivningsverktyg
som hanterar processen från apparnas källkod till publicerade byggen.

F-Droids serververktyg innehåller skript och verktyg för underhåll av
huvudförrådet med appar. Samma verktyg kan användas för att skapa ett eget
kompletterande eller alternativt förråd för publicering, eller för att
skapa, testa och skicka in metadata till huvudförrådet.


### Kom igång

* [Vanliga frågor – allmänt](FAQ_-_General) Vanliga frågor om F-Droid
* [Vanliga frågor – klienten](FAQ_-_Client) Vanliga frågor om hur
  F-Droid-appen används på Android.
* [Hämta F-Droid](Get_F-Droid) Så kommer du igång med F-Droid.
* [Antifunktioner](Anti-Features) Vad de är, vad de betyder och vilka appar
  som har dem.
* [Handledningar](../tutorials) Stegvisa handledningar för funktioner i
  F-Droid


### Mer information

* [Uppförandekod](Code_of_Conduct) Hur vi bemöter varandra inom F-Droid.
* [Policy för beslutsfattande](Decision-making_Policy) Hur beslut fattas
  inom F-Droid-projektet.
* [Policy för intressekonflikter](Conflict_of_Interest_Policy) Åtgärder för
  att skydda F-Droid-projektets integritet och oberoende.
* [Så kan du hjälpa till](How_to_Help) Olika sätt för alla att bidra till
  F-Droid-projektet.
* [Körning på äldre Android-versioner](Running_on_old_Android_versions) En
  lista över F-Droid-utgåvor för Android-versioner som inte längre stöds.
* [Kända förråd](https://forum.f-droid.org/t/721) En lista som försöker
  hålla reda på kända F-Droid-kompatibla förråd.
* [Utgivningskanaler och
  signeringsnycklar](Release_Channels_and_Signing_Keys) Här beskrivs
  kanalerna där F-Droid-program ges ut och hur utgåvorna kan verifieras med
  signeringsnycklar.
* [Säkerhetsmodell](Security_Model) En kort förklaring av hur F-Droid
  levererar programvara säkert till användarna.
* [Repomaker](../repomaker) Ett lättanvänt verktyg för att hantera egna
  förråd
* [Översättning och lokalanpassning](Translation_and_Localization) Hur alla
  delar av F-Droid översätts och lokalanpassas.
* [Tips och knep](https://forum.f-droid.org/c/wiki/tips-and-tricks) En
  samling användbara tips och knep som gör det enklare att använda F-Droid.
* [Alla våra API:er](All_our_APIs) Offentliga API-slutpunkter för data om
  _f-droid.org_, förråd, speglar, Android, Gradle och mer
* [Wiki](https://gitlab.com/fdroid/wiki/-/wikis/home) För allt annat som
  någon vill dokumentera.
* [Begäran om borttagning](Take-Down_Requests) Vår policy för begäran om att
  ta bort appar eller innehåll från _f-droid.org_.
* [Verifiera den hämtade F-Droid.apk](Verifying_Downloaded_APK) Så
  verifierar du den hämtade filen.
* [Licenser](Licenses) En översikt över licenser som används i projektet.
* [Myndighetsförfrågningar](Government_Requests) Förteckning över tillfällen
  då F-Droid enligt lag tvingats lämna ut användardata.


### För utvecklare

* [Vanliga frågor – apputvecklare](FAQ_-_App_Developers) Vanliga frågor om
  F-Droid
* [Vanliga frågor – förrådet](https://gitlab.com/fdroid/wiki/-/wikis/FAQ)
  Vanliga frågor om det officiella F-Droid-förrådet
* [Referens för byggmetadata](Build_Metadata_Reference) Allt om byggrecepten
* [Märken för Hämta på F-Droid](Badges) Så använder du märkena
* [Skicka in till F-Droid:
  snabbstartsguide](Submitting_to_F-Droid_Quick_Start_Guide) Lägg till en
  app på f-droid.org
* [Hantering av uppdateringar](Update_Processing) Hur uppdateringar upptäcks
  och läggs till.
* [Inkluderingspolicy](Inclusion_Policy) Reglerna för vilka appar som får
  ingå i vårt utbud.
* [Importera program](Importing_Applications) Använd `fdroid import` för att
  bygga ett nytt projekt.
* [Bygga program](Building_Applications) Använd `fdroid build` för att bygga
  en app.
* [Beskrivningar, grafik och
  skärmbilder](All_About_Descriptions_Graphics_and_Screenshots) Visa upp din
  app i F-Droid.
* [Publicera nattliga byggen](Publishing_Nightly_Builds) Skapa ett
  automatiserat förråd med nattliga byggen av din app.
* [Installera server- och
  förrådsverktygen](Installing_the_Server_and_Repo_Tools) Så installerar du
  fdroidserver, verktygen för att driva förråd och byggservrar.
* [Skapa ett F-Droid-appförråd](Setup_an_F-Droid_App_Repo) Så skapar du ett
  eget appförråd som användare enkelt kan lägga till i sin F-Droid-klient
  för att hämta dina appar direkt från källan.
* [Konfigurera en byggserver](Build_Server_Setup) Så konfigurerar du hela
  byggmiljön för f-droid.org på din egen dator.
* [Signeringsprocessen](Signing_Process) Så konfigurerar du kryptografiska
  signaturer med F-Droids verktyg
* [Reproducerbara byggen](Reproducible_Builds) Så gör F-Droids verktyg det
  enkelt att skapa reproducerbara byggen.
* [Bygga en signeringsserver](Building_a_Signing_Server) För högre säkerhet,
  håll signeringsnycklarna åtskilda från resten.
* [Verifieringsserver](Verification_Server) Konfigurera en server som
  verifierar att appbyggena är korrekta.
* [Byggen med eget varumärke](Whitelabel_Builds) anpassade F-Droid-byggen
* [Privileged
  Extension](https://gitlab.com/fdroid/privileged-extension/#f-droid-privileged-extension)
  Så använder användare och ROM-utvecklare F-Droid Privileged Extension
* [Driftsätta webbplatsen](Deploying_the_Website) Hur
  [fdroid-website.git](https://gitlab.com/fdroid/fdroid-website) blir
  [f-droid.org](https://f-droid.org)
* [Driva en spegel](Running_a_Mirror) Anvisningar för att konfigurera en
  förrådsspegel
* [MIA-processen](MIA_Process) Processen för att avlägsna underhållare som
  försvunnit (MIA, missing in action)
