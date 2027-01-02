---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'Nya bibliotek presenteras: F-Droid Update Channels'
---

För att komplettera F-Droids distributionsekosystem presenterar vi
[__F-Droid Update
Channels__](https://gitlab.com/fdroid/update-channels). Det är en samling
bibliotek som hjälper appar att hitta uppdateringar, oavsett var de
ursprungligen hämtades. I många delar av världen är det mycket vanligt att
hämta Android-APK:er utanför de appbutiker där utvecklarna laddar upp dem.

* Appbutiker från tredje part hämtar APK-filer genom att skrapa innehållet i
  andra appbutiker
* APK-filer skickas via Bluetooth, hämtas direkt och så vidare
* Användare delar APK-filer via tjänster som Aptoide

För att din app alltid ska kunna hitta uppdateringar presenterar vi två
särskilda bibliotek:


### ”Get F-Droid”, även kallat [org.fdroid.getfdroid](https://gitlab.com/fdroid/update-channels/tree/master/getfdroid#f-droid-installer)

Kontrollerar om F-Droid är installerat. Om det saknas hjälper biblioteket
användaren att hämta och installera F-Droid på ett säkert sätt. F-Droid
tillhandahåller sedan uppdateringskanalen för alla appar som finns i
F-Droid.


### ”App Updater”, även kallat [org.fdroid.appupdater](https://gitlab.com/fdroid/update-channels/tree/master/appupdater#f-droid-update-detector)

Håller appen uppdaterad genom att kontrollera det hårdkodade appförrådet som
utvecklaren har angett. Det liknar det populära biblioteket ”App Updater”,
men hanterar allt säkert med metadata som signerats av F-Droid. Verktygen i
_fdroidserver_ skapar och underhåller appförrådet.


#### Förenligt med användarvillkoren för Google Play

Båda biblioteken kontrollerar också om Google Play är installerat och
inaktiverar sig i så fall. Appar kan därför inkludera biblioteket i
APK-filer som laddas upp till Google Play utan att bryta mot Google Plays
användarvillkor.
