---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'F-Droid och Janus-sårbarheten'
---

[Janus-sårbarheten](https://www.guardsquare.com/en/blog/new-android-vulnerability-allows-attackers-modify-apps-without-affecting-their-signatures)
har dykt upp i Android-världen, och vi har agerat för att hålla den borta.

<p align="center">
  <img width="300" height="282" src="{% asset posts/2017-12-13-fdroid-and-janus/janus.png %}" />
</p>

Till att börja med genomsöktes _f-droid.org_, _guardianproject.info/fdroid_
och _apt.izzysoft.de/fdroid_ efter möjliga Janus-angrepp, och inga
hittades. Det bästa skyddet mot skadlig programvara på _f-droid.org_ är
kravet att allt måste byggas från källkod, att människor granskar alla appar
som läggs till och att ett källkodsarkiv för varje bygge sparas för
alltid. De som skriver angreppskod vill varken lämna ifrån sig källkoden
till sin skadliga programvara eller få sina aktiviteter permanent loggade i
_git_. Därför håller processen dem borta. Ingen skadlig programvara har
hittats på _f-droid.org_ under dess sju år i drift.

F-Droid är också ett öppet ekosystem, vilket innebär att många hämtar appar
från andra källor. Därför arbetar vi med att lägga till stöd för att
upptäcka Janus i F-Droids Android-klient. Om en APK med ett Janus-angrepp
upptäcks uppmanas användaren att avinstallera den på fliken
”Uppdateringar”. Om en sådan APK hämtas från ett förråd som har släppt
igenom den blockeras installationen.

Det finns också en oväntad god nyhet. Inget av de omkring tio Janus-exempel
vi har klarar `fdroid update`. De flesta kunde inte verifieras när `fdroid
update` anropade `aapt dump badging`. Den enda fil som klarade testerna var
den offentligt släppta [demonstrations-APK:n för
Janus](https://www.androidpolice.com/wp-content/uploads/janus-poc/HelloWorld-Janus.apk).
Den hade dock märkliga datum som `2042-14-03 00:62:15` i ZIP-posterna,
troligen på grund av de knep som behövdes för att sätta samman
DEX+ZIP-filen. Det fick `fdroid update` att krascha när datumet för
_AndroidManifest.xml_ skulle tolkas. Python klagar på att det inte finns
någon fjortonde månad. Kraschen hindrar APK-filen från att läggas till i
förrådet. Vi har också lagt till en [uttrycklig
blockering](https://gitlab.com/fdroid/fdroidserver/merge_requests/409) för
APK-filer som försöker utnyttja Janus.

Dessutom är _apksigner_ bättre på att verifiera APK-signaturer, och många
Janus-exempel underkändes. Om _apksigner_ är installerat använder `fdroid
build` det. Om en APK har signerats med APK-signatur version 2 är angrepp
som Janus inte möjliga. Installera därför _apksigner_ om du arbetar med
APK-filer som du inte har byggt från källkod.

Vi kan alltså med säkerhet säga att det vore svårt att av misstag lägga in
ett Janus-angrepp i ett F-Droid-förråd. Med de nya skydden i
Android-klienten kan ett förråd inte heller tvinga användaren att installera
ett sådant.
