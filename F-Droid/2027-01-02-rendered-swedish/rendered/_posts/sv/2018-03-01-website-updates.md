---
author: F-Droid
layout: post
title: 'Uppdateringar av webbplatsen'
---

Webbplatsen har fått ett par viktiga uppdateringar. För det första har det
länge framförts klagomål på att bara F-Droids egna donationsknappar syns
tydligt, medan apparna saknar lika framträdande knappar. Vi vill stödja så
många apputvecklare som möjligt, så appsidorna har uppdaterats för att
framhäva respektive apps donationsalternativ. Se [Mastalab]({{ site.baseurl
}}/packages/fr.gouv.etalab.mastodon/), [Telegram]({{ site.baseurl
}}/packages/org.telegram.messenger/) eller [F-Droid självt]({{ site.baseurl
}}/packages/org.fdroid.fdroid/) för att se den nya layouten.

Sökfältet drivs nu av vår egen
[söktjänst](https://gitlab.com/fdroid/fdroid-website-search). Det gör att
alla delar av webbplatsen fungerar med eller utan JavaScript och stöder så
många enheter och webbläsare som möjligt, inklusive Tor Browser och
webbläsare på billiga mobila enheter. Den nya söktjänsten har också ett
betydligt mer komplett index, så det går nu att söka utifrån alla metadata,
till exempel efter licens:

* <https://search.f-droid.org/?q=gpl-3.0>
* <https://search.f-droid.org/?q=apache-2.0>

Det finns mycket som kan förbättras i sökningen och vi välkomnar bidrag! Det
vore till exempel trevligt att fortfarande erbjuda den gamla popup-rutan med
sökresultat i realtid. Det enda som behövs är att någon löser [det här
ärendet](https://gitlab.com/fdroid/fdroid-website/issues/175).

Eftersom utvecklarna skickar in alla appbeskrivningar och all grafik behöver
webbplatsen extra skydd så att texten och grafiken från apputvecklarna inte
kan användas för att angripa webbplatsens besökare. Läs mer om våra
säkerhetsåtgärder i avsnittet ”Initial Install” i [säkerhetsmodellen]({{
site.baseurl }}/docs/Security_Model).

Dessutom: * Fältet Senast uppdaterad ändras nu korrekt * behörighetslistan
per appversion kan nu fällas ihop * avsnittet för donationer till F-Droid
visas inte i sidofältet på appsidor
