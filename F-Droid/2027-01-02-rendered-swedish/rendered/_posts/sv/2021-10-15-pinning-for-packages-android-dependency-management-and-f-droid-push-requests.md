---
author: eighthave
layout: post
title: 'Paketankring – beroendehantering i Android och F-Droids Push Requests'
---

En sak som gjorde GNU/Linux-distributioner så populära är att
beroendehanteringen är inbyggd i operativsystemet. I Debian paketeras all
installerad programvara som _.deb_ och installeras från Debians
paketförråd. Android har alltid saknat den här typen av beroendehantering,
något som många av oss verkligen saknar. Androids modell innebär att alla
beroenden ska ingå i appens APK-fil, medan operativsystemet bara
tillhandahåller de mest grundläggande API:erna. Många appar är beroende av
att andra appar är installerade. Varken Android eller Google Play har något
sätt att uttrycka det.

Under årens lopp har det gjorts
[flera](https://guardianproject.info/2011/06/18/lil-debi-easy-installer-for-debian-on-android/)
[försök](https://sven-ola.commando.de/repo/debian-kit-en.html) att införa
bra beroendehantering i Android. F-Droids senaste försök med
beroendehantering var ”[Push
Requests](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/707)”.
Grundidén var en beroendelista per förråd. Eftersom alla Guardian Projects
appar stöder Tor skulle det exempelvis kunna vara rimligt att Tor
installerades automatiskt när man använde Guardian Projects
förråd. Erfarenheterna från de senaste åren har visat att detta hanteras
bättre på andra sätt. Appar kan kontrollera om nödvändiga appar är
installerade. Appen bör fråga användarna om de vill ha Tor och sedan vägleda
dem genom installationen. När Push Requests infördes fanns det inga
ROM-projekt som hade F-Droid inbyggt. Nu är det klart att det är bättre att
inkludera Tor i ROM:en än att använda Push Requests. CalyxOS
[konfigurationsguide](https://gitlab.com/CalyxOS/platform_packages_apps_SetupWizard)
ger en bra upplevelse som är anpassad för Android när de grundläggande
beroendena konfigureras.

Vi [tar nu bort
stödet](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1063) för
Push Requests från den officiella F-Droid-klienten. Andra lösningar passar
tydligt bättre i Android, så det är bättre att undanröja de små men verkliga
säkerhetsriskerna med funktionen. Den underliggande koden för Push Requests
blir kvar i kodbasen så att [varumärkesanpassade]({{ site.baseurl
}}/docs/Whitelabel_Builds/) versioner av klienten fortfarande kan använda
den. Den är fortfarande användbar för exempelvis helt automatiserade
appbutiker utan grafiskt gränssnitt eller automatisk installation som del av
en standardkonfiguration.
