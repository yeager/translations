---
author: eighthave
layout: post
title: 'Vi presenterar <tt>issuebot</tt>'
---

F-Droid är en robot med passion för fri programvara med öppen källkod
(FOSS), och nu har F-Droid en ny hjälpreda, _issuebot_! Det började som ett
hastigt hopkommet
[skript](https://gitlab.com/fdroid/rfp/blob/69a9e2b7a11dfbc492dbdd334f426bcbec257880/.issuebot.py)
som kördes i [RFP:s](https://gitlab.com/fdroid/rfp/issues) ärendehanterare
och gjorde automatiska kontroller av informationen som folk skickade in i
sina paketeringsförfrågningar. Som en del av projektet Tracking the Tracker
pratade vi med underhållare och bidragsgivare till F-Droids
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/issues) och RFP för att
ta reda på hur _issuebot_ kunde hjälpa dem. Ett viktigt mål var att göra det
möjligt för människor att bidra till appgranskningarna även om de inte alls
är Android-utvecklare. Det blir möjligt genom att låta _issuebot_
automatiskt köra så många centrala byggprocesser och granskningsverktyg som
möjligt. Sedan presenterar _issuebot_ informationen som ett svar i tråden
för RFP-ärendet eller sammanslagningsförfrågan i _fdroiddata_. Vi skissade
på flera sätt att presentera informationen och bestämde att det bästa
stället att integrera _issuebot_ var i det befintliga arbetsflöde där
F-Droids bidragsgivare och gemenskapsmedlemmar granskar appar, nämligen
GitLab-projekten. Informationen kan alltid få användningsområden vi inte
förutsåg, och eftersom uppgifterna redan samlades på ett ställe innehåller
_issuebot_ också ett JSON-API.

Nu är _issuebot_ en fullfjädrad automat som utgår från en källkodsadress,
bygger en APK-fil, skannar källkoden och APK-filen efter problem och
publicerar rapporter på gitlab.com. Det har redan effektiviserat granskarnas
arbete med att granska appbidrag och ge återkoppling till dem som skickar in
dem.


## RFP-ärenden

Vem som helst kan skicka en ”request for packaging” (RFP), en begäran om
paketering, eller en sammanslagningsförfrågan för en app till
F-Droid. Sättet att använda tjänsten är bekant för de flesta
internetanvändare eftersom den bygger på ett användarkonto och ett formulär
där man skickar in text. Därför används RFP:s ärendehanterare även av
personer med mindre teknisk erfarenhet. Med _issuebot_s relativt enkla
upplägg var målet att hjälpa granskarna att kommunicera med dem som skickar
in bidrag. Tekniskt kunniga bidragsgivare kan följa _issuebot_s inlägg. I
andra fall kan F-Droids bidragsgivare hänvisa mindre tekniskt kunniga
personer till information i rapporterna för att belysa problem. Så länge de
ger en länk till ett källkodsarkiv eller en Android-APK kan _issuebot_ på
egen hand ge användbara granskningar. Den visar också mycket information som
gör den mänskliga granskarens arbete enklare. Det finns RFP-ärenden, och
apparna som skickas in kan innehålla en mängd tekniska lösningar och
programmeringsmiljöer. Ingen granskare behärskar allt detta, så det är
viktigt att snabbt kunna hitta bidrag som man känner sig kvalificerad att
granska. Det finns också mycket som _issuebot_ kan upptäcka
automatiskt. Därför byggde vi ett system med färgade etiketter som
_issuebot_ lägger till på varje bidrag. Med hjälp av etiketterna kan en
granskare snabbt välja en plattform som de känner till, till exempel
Flutter. De kan också se om ett bidrag har tydliga problem som troligen
diskvalificerar det, till exempel krav på proprietära bibliotek eller kända
spårningstjänster.

<img alt="Etiketter från RFP:s issuebot" src="{% asset posts/2020-12-21-announcing-issuebot/rfp-labels.png %}" />

GitLabs ärendeetiketter ger också ett enkelt gränssnitt för att styra när
_issuebot_ körs på ett
ärende. [_issuebot_](https://gitlab.com/fdroid/issuebot) körs enligt ett
schema för att skanna alla nya bidrag och publicera rapporterna direkt i
ärendet eller sammanslagningsförfrågan. När _issuebot_ har publicerat
rapporten lägger den till etiketten `fdroid-bot` på ärendet. Det säger åt
_issuebot_ att ignorera ärendet vid framtida körningar. Ta bort etiketten
`fdroid-bot` för att låta _issuebot_ köra igen på ett ärende. Vid nästa
körning gör _issuebot_ hela granskningen från början.


## Sammanslagningsförfrågningar i _fdroiddata_

För sammanslagningsförfrågningar om appar fokuserade vi på dem som skickar
in, granskar och godkänner förfrågningarna. Vi förutsätter därför
grundläggande praktiska kunskaper om GitLab, Git och hur Android-appar
byggs. I det här fallet svarar _issuebot_ på ändringar i koden i
sammanslagningsförfrågan. När appar skickas in till _fdroiddata_ behöver de
ofta ändras för att kunna byggas korrekt och uppfylla F-Droids krav. Då
riktar sig _issuebot_s tekniska inlägg direkt till den som skickat in
appen. F-Droids bidragsgivare granskar regelbundet
sammanslagningsförfrågningarna och kan ge återkoppling och hjälp på det sätt
som deltagarna förväntar sig i en sådan förfrågan.

[Den här
sammanslagningsförfrågan](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/7514),
som lägger till tidningen [taz](https://taz.de/):s nya app, är ett bra
exempel. Den skickades in som ”Work In Progress” innan _issuebot_ började
granska sammanslagningsförfrågningar. Den fick granskning och återkoppling
från F-Droids bidragsgivare. Den som skickade in den gjorde ändringar,
varefter _issuebot_ började ge återkoppling vid varje uppdatering.

<img alt="issuebot granskar en sammanslagningsförfrågan" src="{% asset posts/2020-12-21-announcing-issuebot/merge-request-review.png %}" />

Tyvärr finns det för närvarande inga etiketter på
sammanslagningsförfrågningar. Tekniska begränsningar i GitLabs API gör att
det är svårt att lägga till etiketter som i RFP:s ärendehanterare. För att
lägga till etiketter på sammanslagningsförfrågningar krävs behörigheten
”Developer”, som också skulle låta _issuebot_-kontot ändra kod. För att
hålla _issuebot_s angreppsyta hanterbar lägger den därför inte till
etiketter än.


## JSON-API

_issuebot_ tillhandahåller också ett JSON-API ovanpå de befintliga
HTML-rapporterna, så att alla webbappar kan använda informationen i sitt
eget användargränssnitt. Detta API kan kombineras med våra andra API:er
under utveckling, som [status-API:et för
_buildserver_](https://f-droid.org/repo/status/running.json). Det finns två
ingångar:

* Källkodsadress:
  [RFP](https://fdroid.gitlab.io/rfp/issuebot/sourceUrls.json) /
  [_fdroiddata_](https://fdroid.gitlab.io/fdroiddata/issuebot/sourceUrls.json)
* App-ID: [RFP](https://fdroid.gitlab.io/rfp/issuebot/applicationIds.json) /
  [_fdroiddata_](https://fdroid.gitlab.io/fdroiddata/issuebot/applicationIds.json)

Här är ett utdrag från ingångspunkten för app-ID som visar _issuebot_s
körningar för en viss app. Det finns två körningar med den senaste
först. Den senare körningen har resultat från fler moduler som lades till
efter den första körningen.

```json
  "at.roteskreuz.stopcorona": [
    {
      "issueId": 1319,
      "jobId": "925261691",
      "modules": [
        "925261691/1319/active-hostnames.py.json",
        "925261691/1319/check-for-translation-service.py.json",
        "925261691/1319/dependencies-scrape.py.json",
        "925261691/1319/fastlane.py.json",
        "925261691/1319/fdroid-scan-apk.py.json",
        "925261691/1319/fdroid-scanner.py.json",
        "925261691/1319/gradle-productFlavors.py.json",
        "925261691/1319/gradle-wrapper.py.json",
        "925261691/1319/links-to-services.py.json",
        "925261691/1319/sdk.py.json",
        "925261691/1319/suspicious-names.py.json",
      ],
      "successfulBuilds": []
    },
    {
      "issueId": 1319,
      "jobId": "600681223",
      "modules": [
        "600681223/1319/check-for-translation-service.py.json",
        "600681223/1319/dependencies-scrape.py.json",
        "600681223/1319/fastlane.py.json",
        "600681223/1319/fdroid-scan-apk.py.json",
        "600681223/1319/fdroid-scanner.py.json",
        "600681223/1319/gradle-productFlavors.py.json",
        "600681223/1319/gradle-wrapper.py.json"
        "600681223/1319/sdk.py.json",
        "600681223/1319/suspicious-names.py.json",
      ]
    }
  ],
```

Den sista ingångspunkten ger en katalog över vad _issuebot_ såg i en viss
app under en körning som identifieras av GitLab CI-jobbets ID. Den
innehåller en lista över relativa sökvägar till JSON-utdata från de
_issuebot_-moduler som kördes. Det enklaste sättet att komma igång med
API:et just nu är att hämta hela samlingen av filer från GitLab
CI-jobbet. Gå till RFP:s
[pipelines](https://gitlab.com/fdroid/rfp/-/pipelines) och klicka på den
senaste hämtningslänken i kolumnen längst till höger.


## Framtida arbete

Nästa steg är att koppla samman fler viktiga informationsbitar för att
tillförlitligt och konkret kunna spåra spårnings-SDK:er och värdnamn. Exodus
Privacys databas tillhandahåller nu kodsignaturer, nätverkssignaturer och
API-nyckel-ID:n. _issuebot_-modulerna hämtar domännamn, biblioteksberoenden
och metadata från _AndroidManifest.xml_, som innehåller bland annat
API-nyckel-ID:n. Det finns många spännande möjligheter som bör vara ganska
enkla att genomföra nu när grunden finns på plats.

En av idéerna vi skissade på och som fortfarande verkar lovande är en
särskild webbapp för att skicka in appförfrågningar och få information om
granskningar, antiegenskaper, byggen, integritetsläckor med mera. Den skulle
kunna minska de tekniska kunskaper som krävs för att människor ska kunna
delta mer i arbetet med att få apparna de använder att gå igenom F-Droids
inlämnings- och granskningsprocess. Det står klart att detta skulle vara ett
ganska stort projekt i sig, så vi lade det åt sidan men hade det i åtanke
när vi byggde _issuebot_.

(_Det här arbetet stöddes av NLnets fond [NGI Zero
PET](https://nlnet.nl/thema/NGIZeroPET.html)._)
