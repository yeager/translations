---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'F-Droid stöder APK-expansionsfiler, även kallade OBB'
---

Många spel, kartappar och andra appar behöver stora mängder data för att
fungera. APK-filen för en Android-app är begränsad till 100 MB, men en
kartfil för ett enda land är ofta betydligt större än så. För att användarna
ska komma igång så snabbt som möjligt bör de heller inte behöva vänta på att
stora mängder data hämtas innan de ens kan starta appen första gången.

Google skapade OBB-filer, även kallade ”[APK
Expansion](https://developer.android.com/google/play/expansion-files.html)”,
för att ge ett flexibelt sätt att distribuera stora mängder data. Det här
upplägget sparar också mycket bandbredd eftersom APK- och OBB-filerna kan
uppdateras var för sig. Ett spels resurser behöver till exempel sällan
ändras och kan därför distribueras som en OBB-fil. När själva appen, alltså
APK-filen, uppdateras behöver den då inte innehålla alla resurser som finns
i OBB-filen.

OBB-filer används av många appar, bland annat spel och MAPS.ME. F-Droid
stöder OBB genom att hämta och installera OBB-filen före APK-filen, så att
OBB-filerna redan finns på plats och är klara att användas när APK-filen har
installerats. F-Droid tillhandahåller också en metod med `Intent` för appar
som behöver hämta OBB-filernas adresser och själva hantera hämtning eller
uppdatering. Det liknar hur det fungerar i Google Play.

För att använda OBB-stödet behöver användarna minst F-Droid v0.102, och
förrådet måste använda _fdroidserver_ v0.7.0 eller senare. Det är enkelt att
lägga till OBB-filer i ett förråd. Kopiera dem bara till samma mapp som
APK-filerna, alltså _/path/to/fdroid/repo/_.

## Användning för utvecklare

En sak att tänka på när appar använder OBB-filer är att det inte är säkert
att appbutiken installerar dem. Det innebär att appen kan starta utan att de
förväntade OBB-filerna finns där. Då måste appen själv hämta och installera
OBB-filen. Google Play rekommenderar sin proprietära tjänst [Application
Licensing](https://developer.android.com/google/play/licensing/index.html)
för detta. F-Droid erbjuder en enkel metod som helt bygger på fri
programvara.

För att hämta adresserna till de två möjliga OBB-filerna skickar du ett
`Intent` till F-Droid med någon av följande _åtgärder_:

* `org.fdroid.fdroid.action.GET_OBB_MAIN_URL`
* `org.fdroid.fdroid.action.GET_OBB_PATCH_URL`

Hämta sedan filen från adressen med valfri metod och se till att filen till
sist hamnar i _Android/obb/[package.name]_ på enhetens externa lagring.
