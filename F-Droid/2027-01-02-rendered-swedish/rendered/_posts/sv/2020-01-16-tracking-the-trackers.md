---
author: eighthave
layout: post
title: 'Spåra spårarna – maskininlärning som stöd för etiska beslut'
---

F-Droid är en gemenskapsdriven appbutik för fri programvara som sedan 2010
arbetar för att synliggöra alla former av spårning och annonsering för
användarna. F-Droid har blivit ett välkänt namn för integritet på Android,
och apputvecklare som profilerar sig genom att värna integriteten gör en
extra ansträngning för att få med sina appar i samlingen på
F-Droid.org. Däribland finns
[Nextcloud](https://f-droid.org/packages/com.nextcloud.client/), Tor
Browser,
[TAZ.de](https://f-droid.org/packages/de.thecode.android.tazreader/) och
[Tutanota](https://f-droid.org/packages/de.tutao.tutanota/). Att granska
appar för spårning kräver mycket arbete och är förenat med risk för fel, men
behovet ökar. F-Droid har redan verktyg som hjälper bidragsgivarna med
arbetet, vilket syns i ärendesystemen för
[appinskickning](https://gitlab.com/fdroid/fdroiddata/merge_requests) och
[paketeringsförfrågningar (RFP)](https://gitlab.com/fdroid/rfp/issues). Vi
har också fungerande prototyper som visar hur maskininlärning kan påskynda
processen avsevärt genom att stödja människorna som arbetar med den i
stället för att ersätta dem.

Eftersom etisk programvarudistribution är det främsta motivet för
F-Droid-gemenskapen kommer algoritmer aldrig att ersätta människor i etiska
beslut. Vi har också undersökt hur maskininlärning kan upptäcka spårning mer
generellt, utan manuellt sammanställda listor över spårningsbibliotek. Med
denna finansiering ska vi förbättra F-Droids verktyg och göra dem allmänt
tillgängliga för alla som behöver upptäcka spårare i Android-appar på ett
tillförlitligt sätt. Arbetet bygger vidare på vårt [samarbete]({{
site.baseurl }}/2017/12/14/new-collaborations-on-exposing-tracking.html) med
[Exodus Privacy](https://exodus-privacy.eu.org/) och
[LibScout](https://github.com/reddr/LibScout).

Projektet växte fram ur ett arbete med att visa genomförbarheten som [Aaron
Kaplan](https://www.lo-res.org/~aaron/) och [Hans-Christoph
Steiner](https://gitlab.com/eighthave) gjorde tillsammans med studenter vid
Wiens ekonomihögskolas [Data Science
Lab](https://www.wu.ac.at/en/infobiz/teaching/sbwl-data-science). Vi
fokuserade på att använda maskininlärning med Android-appar, först för att
upptäcka skadlig programvara och sedan för att upptäcka
spårningsbibliotek. I grunden är det förstås en följd av
F-Droid-gemenskapens arbete och Guardian Projects finansierade insatser för
att bygga system helt utan spårning. Ett särskilt tack också till F-Droids
grundare [Ciaran Gultnieks](https://en.wikipedia.org/wiki/Ciaran_Gultnieks),
som redan [2010](https://f-droid.org/2010/09/30/no-free-beer.html) satte den
etiska tonen som inspirerade oss alla.


## Finansiering

Det här projektet på 44 500 euro finansieras av NLnets [Privacy & Trust
Enhancing Technologies (PET) Fund](https://nlnet.nl/PET/). F-Droid har fått
stora, dedikerade beräkningsresurser från [GCC Compile
Farm](https://cfarm.tetaneutral.net/machines/list/) samt en del delade
resurser från Aaron Kaplan. Hela budgeten ska användas för att täcka
arbetstiden för forskning, utveckling och integration:

* Programutveckling för att integrera de befintliga verktygen LibScout och
  Exodus Privacy fullt ut i F-Droids teknikstack.
* Forskning och utveckling inom maskininlärning.
* Gemenskapsarbete för att samordna arbetet med F-Droids bidragsgivare,
  apputvecklare, verktygsutvecklare, akademiska forskare med flera, samt för
  att främja användningen av verktygen.
* Färdigställa och paketera alla användbara delar av projektet, vilket också
  innebär att få med dem i Debian.


## Närliggande insatser

* Det allmänna tillvägagångssätt som vi använder här har visat sig fungera
  för webbsidor. Webbläsaren Brave använder [tekniker för
  maskininlärning](https://arxiv.org/pdf/1805.09155) för att blockera
  annonser och spårare på webbsidor. Idén liknar mycket det vi föreslår, men
  exemplet är inbyggt i en webbläsare och gäller bara webbplatser.

* Exodus Privacy har manuellt sammanställt en omfattande lista över
  spårningsbibliotek och domäner som tar emot användardata. Den används
  sedan för att skanna appar från Google Play. Resultaten redovisas på deras
  webbplats. Exodus Privacy skulle ha direkt nytta av arbetet eftersom de
  skulle kunna använda verktygen vi skapar.

* [Ghostery](https://www.wired.com/story/ghostery-deploys-ai-in-fight-against-ad-trackers/)
  använder AI-teknik för att dynamiskt blockera annonser på webbsidor.

* F-Droid har en egen `fdroid scanner` för kontroller som bygger på manuellt
  framtagna reguljära uttryck. Den kombinerades med Exodus Privacy i
  F-Droids [issuebot](https://gitlab.com/fdroid/rfp/issues), som automatiskt
  skannar appar som användare vill få tillagda i F-Droid.

* LibScout använder maskininlärning för att upptäcka vilka versioner av
  vilka bibliotek som ingår i en Android-app (APK). Med listan över
  bibliotek från Exodus Privacy arbetade vi tillsammans med LibScouts
  författare för att skapa en fungerande prototyp som upptäcker
  spårningsbibliotek.

* [Drebin](https://www.sec.cs.tu-bs.de/pubs/2014-ndss.pdf) visade tydligt
  att maskininlärning kan användas för att automatiskt klassificera
  Android-appar utifrån vissa aspekter av deras beteende. Målet var att
  hitta skadlig programvara. Tillsammans med CERT.at och WU Data Science Lab
  reproducerade vi resultaten från Drebins artikel.


## Utmaningarna

Projektets största löfte är också den största tekniska utmaningen. Vi
behöver hitta ett sätt att omvandla datamängder som visar vilka appar som
innehåller spårningsbibliotek (till exempel F-Droids manuella granskning,
LibScout och Exodus Privacy) till en mer generell metod för
maskininlärning. Vi måste undersöka ett brett spektrum av möjliga egenskaper
för maskininlärningen som skiljer sig från själva spårningsbiblioteken. Den
generella metoden gör spårningsdetekteringen mer automatiserad och minskar
underhållsarbetet med att köra om maskininlärningen på uppdaterade
datamängder när nya spårningsbibliotek börjar användas.

De tekniska metoderna för att avgöra om en app innehåller spårare är
välkända och dokumenterade. De kräver i dag kunskaper i
Android-utveckling. Maskininlärning har visat sig kunna upptäcka spårare i
appar tillförlitligt. Projektet ska omvandla fungerande prototyper till
produktionsprogramvara, integrera den i F-Droids gemenskapsdrivna processer
och göra de nya verktygen lättillgängliga för andra att använda för sina
specifika behov. Verktygssviten ska skanna både källkod och binärfiler. Det
är viktigt att skanna binära APK-filer även när källkoden finns tillgänglig,
eftersom F-Droids användare främst använder APK-filer. Då kan F-Droid
säkerställa att inga proprietära delar ingår, vare sig av misstag eller
genom dolda knep i byggsystemen.

För Android-appar som hämtats varifrån som helst ska de nya verktygen med
mycket hög säkerhet kunna markera vilka som innehåller någon form av
spårning. För den del av projektet som går ut på att använda LibScout har
idén redan bevisats med prototyper. Att tillämpa den handlar nu om att föra
en beprövad prototyp till produktion.

Organisationer som förlitar sig på appar som måste följa strikta
dataskyddskrav, till exempel banker som omfattas av [EU:s
dataskyddsförordning](https://gdpr.eu/), kan använda verktygen för att
säkerställa att apparna inte innehåller olaglig spårning och att sådan
spårning inte läggs till i framtida versioner.

Teknikerna kan också användas på andra plattformar, som progressiva
webbappar och Apple iOS. För att komma igång på en annan plattform krävs en
märkt träningsmängd av appar för maskininlärningen. F-Droid tillhandahåller
redan en sådan mängd och Android är världens mest populära operativsystem,
vilket gör Android till en idealisk plattform att inleda arbetet på.


## Människorna i centrum

F-Droid är ett gemenskapsdrivet projekt för fri programvara, helt i
Debianprojektets anda. Gemenskapen har alltid strävat efter att
tillhandahålla till 100 % verifierad fri programvara som byggts från
källkod. Från början har det också funnits ett intresse för andra etiska
överväganden. Dessa kommer till uttryck genom F-Droids
[antiegenskaper](https://f-droid.org/docs/Anti-Features/). Det är sådant som
märks med _Tracking_ (innehåller spårning), _Ads_ (innehåller annonser) och
_NonFreeNet_ (kräver en ofri nättjänst). Att säkerställa att apparna är helt
fria och att märka dem med de antiegenskaper som krävs är ett manuellt
arbete som många bidrar till och som får stöd av en hel del
automatisering. Det här projektet passar direkt in i det befintliga
ekosystemet. Det ska både snabbt förbättra bidragsgivarnas arbetsflöde
utifrån den befintliga prototypen och pröva sätt att kraftigt förbättra hela
arbetsflödet för alla som arbetar med att spåra spårare.

F-Droid har en mycket specifik roll i hela ekosystemet för Android-appar. Det är den enda källan som enbart distribuerar fri programvara och har välförtjänt fått rykte om sig att inte kompromissa med de etiska principer som vägleder gemenskapen. Detta har gjort det till den vedertagna ”rena datamängden” inom all slags forskning om skadlig programvara och spårning i Android. Många vetenskapliga artiklar om skadlig Android-programvara använder f-droid.org som källa till referensdata.

Avslutningsvis är det viktigt att betona att människan alltid måste stå i
centrum för dessa verktyg. Vi bygger verktyg som ska stödja människor utan
att ersätta dem. Eftersom F-Droid-gemenskapens främsta drivkraft är att
skapa etisk programdistribution kommer algoritmer aldrig att ersätta
människor i etiska beslut. Verktygen kan automatisera de tekniska detaljerna
så att bidragsgivarna kan hjälpa till på ett meningsfullt sätt utan att
behöva förstå dem.
