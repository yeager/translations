---
author: eighthave
layout: post
title: 'Fullständig, reproducerbar appdistribution uppnådd!'
---

F-Droid har arbetat för att skapa en komplett kanal för appdistribution som
kan bygga varje Android-app reproducerbart från källkoden. Det kan låta som
en vardaglig detalj, men det ger många konkreta fördelar. För det första kan
vem som helst kontrollera att appen de använder är till 100 % byggd från
källkoden, utan några tillägg. Det visar att appen verkligen är helt fri
programvara med öppen källkod.

Det visar också att ingen skadlig kod har lagts till i appen under
byggprocessen. Som
[visades](https://media.ccc.de/v/31c3_-_6240_-_en_-_saal_g_-_201412271400_-_reproducible_builds_-_mike_perry_-_seth_schoen_-_hans_steiner)
i [föredraget om reproducerbara byggen på
31c3](https://fahrplan.events.ccc.de/congress/2014/Fahrplan/events/6240.html)
räcker det att ändra en enda bit för att skapa ett användbart angrepp mot en
app.

F-Droid-projektet går i täten med sitt system för att publicera verifierade
byggen. Det bygger vidare på Guardian Projects första fullständiga exempel,
där [Lil’ Debi byggs
reproducerbart](https://guardianproject.info/2014/06/09/our-first-deterministic-build-lil-debi-0-4-7/).
Vi började med vårt enkla lilla verktyg
[Checkey](https://github.com/guardianproject/checkey), eftersom det har få
rörliga delar. Först får vi en app att fungera, sedan resten.

När du hämtar Checkey [från
f-droid.org](https://f-droid.org/repo/info.guardianproject.checkey_101.apk)
får du en APK som har signerats med [Guardian
Projects](https://guardianproject.info/releases/Checkey-0.1.1.apk)
officiella signeringsnyckel för offlinebruk och byggts av f-droid.org. Nej,
Guardian Project gav inte f-droid.org en kopia av vår nyckel. I stället
letar processen `fdroid publish` nu efter taggen `Binaries:` i
byggreceptet. Om den hittar taggen hämtar den APK-filen, bygger sedan appen
från källkoden och kontrollerar att de stämmer överens genom att jämföra
APK-filernas innehåll och kontrollera att signaturen på den officiella
APK-filen även är giltig för den som f-droid.org byggde.

Nu när vår lilla Checkey fungerar kan vi arbeta för att alla våra appar ska
kunna verifieras på samma sätt och därmed undanröja en hel kategori av
angrepp som vi annars måste oroa oss för. Du kan följa arbetet på sidan
[Reproducible
Builds](https://f-droid.org/wiki/page/Deterministic,_Reproducible_Builds) i
F-Droids wiki och läsa om en framtida tillämpning på sidan [Verification
Server](https://f-droid.org/wiki/page/Verification_Server).

Nästa två appar i arbetet med reproducerbara byggen är
[Bitmask](https://gitlab.com/fdroid/fdroiddata/-/blob/601ada1d675969702606768fdaa55e5e441dc727/metadata/se.leap.bitmaskclient.txt)
från [LEAP](https://leap.se/) och Guardian Projects
[LocationPrivacy](https://gitlab.com/fdroid/fdroiddata/-/blob/601ada1d675969702606768fdaa55e5e441dc727/metadata/info.guardianproject.locationprivacy.txt).
