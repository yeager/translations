---
author: eighthave
layout: post
title: 'F-Droid-mätvärden och Clean Insights'
---

F-Droid-gemenskapen har länge diskuterat hur man kan mäta vilka appar som är
populära. [Från 2012 till
2015](https://gitlab.com/fdroid/fdroiddata/-/commits/078f32f6/stats/total_downloads_app.txt)
underhölls enkla nedladdningsräknare i _fdroiddata_. Vi skissade också på en
idé baserad på Debians ”[Popularity
Contest](https://gitlab.com/fdroid/fdroidclient/-/issues/396)”. Sedan kom vi
fram till ett säkert sätt att [samla in loggar]({% post_url
2019-04-15-privacy-preserving-analytics %}) från våra webbservrar.

En grundläggande idé har alltid varit att ett bra system för mätvärden för
F-Droid **aldrig** ska innehålla personidentifierande uppgifter (PII) som
telefonnummer, IP-adresser, MAC-adresser, SSID, IMSI, IMEI, användarkonton
och så vidare. Ytterligare datainsamling måste också kräva att användaren
aktivt väljer att delta, till exempel när klientprogramvara rapporterar
uppgifter.

Jag hade nyligen tid att utforska faktiska mätvärden, tack vare Guardian
Projects [Clean Insights](https://cleaninsights.org), ett projekt för
integritetsvänliga och
[etiska](https://guardianproject.info/2021/02/18/usability-the-wonderful-powerful-idea-that-betrayed-us/)
mätvärden. Nu finns det faktiska siffror att arbeta med!


## F-Droids webbplatser

Vi har lagt till ny integritetsbevarande loggning på alla våra webbservrar
utom
_f-droid.org_.
[Apache-konfigurationerna](https://guardianproject.info/2017/06/08/tracking-usage-without-tracking-people/)
använder formatet ”`privacy+geo`”, som reducerar datum, tid och tidszon till
enbart datum och tar bort IP-adressen, användaragenten och
hänvisaren. [nginx-konfigurationerna]({% post_url
2019-04-15-privacy-preserving-analytics %}) använder loggformatet
”`privacy+geo`” som också tar bort IP-adress, användaragent och
hänvisare. Den viktiga skillnaden är att det inte går att normalisera
datumet i _nginx_ loggkonfigurationer, så det lagras oförändrat. Loggarna
lagras sedan i högst två veckor och raderas därefter. Processen för
[metrics](https://gitlab.com/fdroid/metrics) körs på själva servern och
skickar sedan bara rensade data till [privata Git-arkiv för varje
webbplats](https://gitlab.com/fdroid/metrics-data). Endast projektets
kärnbidragsgivare har tillgång till dem ifall privata uppgifter läcker
ut. Sådana uppgifter kan då tas bort manuellt före publicering.

Det striktare Apache-loggformatet kommer så småningom till
_f-droid.org_. Tills vidare behåller vi den befintliga konfigurationen som
sparar Apaches standardloggar. Det är en stor webbplats och vi är ett litet
team, så vi behöver vara mycket försiktiga med ändringar där. Mätvärdena
från _f-droid.org_ bearbetas och granskas för närvarande
manuellt. Offentliga, rensade data för _f-droid.org_ genereras med samma
strikta process som för övriga webbplatser.

Alla dessa data sammanställs sedan och publiceras för allmänheten på
<https://fdroid.gitlab.io/metrics>. Det är för närvarande bara
JSON-datafiler. _index.json_ listar tillgängliga veckorapporter och varje
rapport namnges efter rapportens första dag, till exempel
_2021-02-15.json_. Rapporteringsperioden sträcker sig från måndag 00:00:00
till söndag 23:59:59.

Dessa rensade JSON-data laddas också upp till analysinstansen [Clean
Insights Matomo](https://metrics.cleaninsights.org/) (som drivs av Guardian
Project) för att undersöka om Matomo är ett användbart analysverktyg för
data utan personidentifierande uppgifter. Även om
[inskickningsskriptet](https://gitlab.com/fdroid/metrics/-/blob/22b56074/submit-to-cimp.py)
bara arbetar med rensade data skickas rapporterna till [Clean Insights
Matomo Proxy
(CIMP)](https://gitlab.com/cleaninsights/clean-insights-matomo-proxy/), som
tar bort onödig information, däribland IP-adressen, innan den skickas till
Matomo. CIMP skickar sedan de rensade uppgifterna till Matomo, som skapar
vyer över dem.


### Tolka uppgifterna

För alla webbservrar utom _f-droid.org_ är det en enkel konfiguration med en
enda server. Det innebär att webbserverloggarna innehåller alla anrop till
webbplatsen. För _f-droid.org_ är det mer
[komplicerat](https://gitlab.com/fdroid/wiki/-/wikis/Internal/Servers#f-droidorg).
De nuvarande mätvärdena kommer från den huvudsakliga webbservern. Det
innebär att de flesta anrop stannar vid cachningsservrarna och aldrig syns i
den huvudsakliga webbserverns loggar. Loggarna från cachningsservrarna
bearbetas eller publiceras för närvarande ingenstans.


## F-Droid-klienten

Det finns också [inskickning av
mätvärden](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/985) för
den officiella F-Droid-klienten för Android. I grunden samlar den in
information från föregående vecka, alltså den senast avslutade veckan, och
lägger den i en JSON-rapport. Rapporten skickas sedan till
<https://metrics.cleaninsights.org> med hänsyn till nätverksinställningar
som krav på Tor. Funktionen måste först aktiveras genom att slå på
”Expertläge”, sedan ”Behåll installationshistorik” och därefter ”Skicka till
F-Droid Metrics”. Det finns en rapportvisare i vyn
”Installationshistorik”. Om detta visar sig användbart och det inte finns
några integritetsläckor eller andra etiska problem kan funktionen
utökas. Den kommer dock alltid att kräva ett aktivt medgivande. Just nu är
det en global omkopplare. Vi undersöker medgivande per rapport och andra
idéer för att säkerställa att mätvärdena framför allt respekterar
användarens önskemål.


Här är ett verkligt men relativt enkelt exempel på en rapport:

```json
{
  "events" : [ {
    "action" : "isPrivilegedInstallerEnabled",
    "category" : "device",
    "name" : "true",
    "period_end" : 1613606400,
    "period_start" : 1613001600,
    "times" : 1
  }, {
    "action" : "Build.VERSION.SDK_INT",
    "category" : "device",
    "name" : "25",
    "period_end" : 1613606400,
    "period_start" : 1613001600,
    "times" : 1
  }, {
    "action" : "Build.SUPPORTED_ABIS",
    "category" : "device",
    "name" : "[armeabi-v7a, armeabi]",
    "period_end" : 1613606400,
    "period_start" : 1613001600,
    "times" : 1
  }, {
    "action" : "PackageInfo.firstInstall",
    "category" : "APK",
    "period_end" : 1614211200,
    "period_start" : 1613606400,
    "times" : 1
  }, {
    "action" : "PackageInfo.firstInstall",
    "category" : "APK",
    "name" : "org.fdroid.fdroid.privileged",
    "period_end" : 1614211200,
    "period_start" : 1613606400,
    "times" : 1
  }, {
    "action" : "PackageInfo.lastUpdateTime",
    "category" : "APK",
    "name" : "org.fdroid.fdroid.privileged",
    "period_end" : 1614211200,
    "period_start" : 1613606400,
    "times" : 1
  }, {
    "action" : "org.fdroid.fdroid.installer.Installer.action.INSTALL_STARTED",
    "category" : "package",
    "name" : "ryey.easer.beta",
    "period_end" : 1614211200,
    "period_start" : 1613606400,
    "times" : 1
  }, {
    "action" : "org.fdroid.fdroid.installer.Installer.action.INSTALL_COMPLETE",
    "category" : "package",
    "name" : "ryey.easer.beta",
    "period_end" : 1614211200,
    "period_start" : 1613606400,
    "times" : 1
  } ],
  "idsite" : 3,
  "lang" : "en",
  "ua" : "F-Droid 1.12-alpha1-4-gbc8ae2144-debug"
}

```

