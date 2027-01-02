---
layout: page
title: 'Vanliga frågor från apputvecklare'
---

* Ta inte bort den här raden (den visas inte)
{:toc}

### Hur får jag med min app?

Läs [reglerna för inkludering](../Inclusion_Policy) för att kontrollera att
din app passar i F-Droids officiella förråd. Det snabbaste sättet att få med
en app är att skapa en sammanslagningsbegäran till _fdroiddata_ enligt
[dessa
instruktioner](https://gitlab.com/fdroid/fdroiddata/blob/master/CONTRIBUTING.md#merge-requests).
Det finns också en [snabbstartsguide för att skicka in till
F-Droid](../Submitting_to_F-Droid_Quick_Start_Guide). Du kan lämna
paketeringsförfrågningar i ärendehanteraren för [Requests for
Packaging](https://gitlab.com/fdroid/rfp/issues).

Du kan också [skapa ett eget förråd](#Can_I_run_my_own_app_repo) och
distribuera appar själv, utanför F-Droid.org-förrådet.

### Hur ändrar jag beskrivningen och lägger till metainformation som skärmbilder?

Vi hämtar metadata från tre platser:

* appens ursprungsförråd enligt strukturen för
  [fastlane](https://github.com/fastlane/fastlane) eller [Triple-T
  play-insticksmodulen](https://github.com/Triple-T/gradle-play-publisher)
* F-Droids eget
  [metadataförråd](https://gitlab.com/fdroid/fdroiddata/blob/master/metadata)
* F-Droids eget mellanlagringsområde `repo` som publiceras på den offentliga
  F-Droid-servern

Den sista platsen kan du inte redigera, men vi välkomnar
sammanslagningsbegäranden som uppdaterar beskrivningen i
metadataförrådet. Skärmbilder hämtas däremot för närvarande bara från
ursprungsförrådet.

Vi hoppas kunna hämta mer innehåll, till exempel ändringsloggar, direkt från
ursprungsförrådet i framtiden. Då får apputvecklarna större kontroll över
hur appen visas i F-Droid. Vi kommer dock alltid att behålla ett eget
minimalt och auktoritativt metadataförråd.

### Hur licensierar jag min app?

Grovt sett finns två kategorier: copyleft och tillåtande licenser, där GPLv3
respektive Apache 2.0 är vanligast. Välj den första om du kräver att
bearbetningar har samma licens och den andra om du tillåter alla slags
återanvändning.

Den övergripande licensen måste vara förenlig med komponenternas
licenser. Vi ger dock visst utrymme för flexibilitet när det gäller
tillgångar och resurser. Om du till exempel har musik under en
icke-kommersiell Creative Commons-licens, alltså en ofri licens, accepterar
vi den. Det viktiga är att ange upphovsrätt för både resurser och källkod i
filhuvudena eller _README_, eller båda. Det är också till hjälp att ha en
kopia av licenserna i förrådets rot, i filerna _LICENSE_ eller
_COPYING_. Notera även upphovsrätt och licenser för externa resurser eller
program. Om appen ansluter till en fri tjänst kan du överväga att använda
Affero GPL. Se [reglerna för inkludering](../Inclusion_Policy) för mer
information.


### Hur hanteras donationer?

Apposter på F-Droid kan visa donationslänkar för användarna. De publiceras i
vår officiella Android-app och på webbplatsen. Vi accepterar länkar till
donationsavsnittet på din officiella webbplats. Tänk på att de flesta
användare troligen öppnar länken direkt från F-Droid-klienten på en
Android-enhet. Vi stöder också direktlänkar till konton på dina donations-
och betalningsplattformar. Informationen bör även vara tillgänglig inifrån
din app.

Kontakta oss om något av detta ändras eller om du slutar ta emot
donationerna. Du kan också kontakta oss om du börjar ta emot donationer på
nya sätt.

Om din app finns i vårt förråd men någon av uppgifterna ovan saknas bör du
se till att vi får veta det. Du kan också öppna en sammanslagningsbegäran på
[F-Droid Data](https://gitlab.com/fdroid/fdroiddata) för att uppdatera dina
[_Donate_](../Build_Metadata_Reference#Donate)-länkar.


### Vilka plattformar eller betaltjänster stöds för donationslänkar på F-Droid?

Följande URL-scheman är för närvarande tillåtna för
[_Donate_](../Build_Metadata_Reference#Donate)-länkar: `https://`,
`taler://`, `bitcoin:` och `litecoin:`.

Länkar till donationskonton på dessa fria plattformar eller protokoll med
öppen källkod får en användarvänlig formatering på F-Droids officiella
webbplats och i appen: Bitcoin, [Liberapay](https://liberapay.com),
Litecoin, [Open Collective](https://opencollective.com),
[Taler](https://taler.net).


### Hur kan jag ta emot Taler-donationer?

För att ta emot donationer med Taler behöver du registrera dig hos en GNU
Taler-handlare. I handlarens webbgränssnitt eller webb-API behöver du skapa
en _Template_. Det är Talers term för en beständig länk som kan användas för
att ta emot donationer. F-Droid stöder att lägga till den i appens
metadatafält [_Donate_](../Build_Metadata_Reference#Donate).

Vi känner för närvarande till följande Taler-handlare:

* https://taler-ops.ch (för närvarande endast tillgängligt för schweiziska
  medborgare)
* https://backend.demo.taler.net (endast för testning)

### Kommer min app att byggas från källkod?

Ja. Med mycket få undantag av tekniska eller historiska skäl bygger vi alla
appar direkt från källkoden. Det garanterar att källkoden finns tillgänglig
för den version som användarna har installerat. Vi antyder inte att just din
källkod är ofullständig, opublicerad eller föråldrad, men det förekommer
ofta.


### Hur fungerar versionshanteringen?

Android skiljer mellan två versionsuppgifter, versionName (en text för
användaren) och versionCode (ett heltal som jämförs för att avgöra vad som
faktiskt är en uppdatering). Mer information finns i [Androids
utvecklardokumentation](https://developer.android.com/studio/publish/versioning.html).
Se till att uppgifterna inte motsäger varandra, till exempel i
_AndroidManifest.xml_ och build.gradle.

Vi försöker bara bygga det du betraktar som utgåvor. Versionsnamnen och
framför allt versionskoderna ska stämma med de utgåvor du själv bygger, och
de ska byggas från samma kod. Det blir enklare om källkodshistoriken är
tydlig, till exempel om utgåvorna taggas eller märks på annat sätt. Om du
taggar utgåvor bör du behålla samma schema. Om du börjar använda prefixet
”v” bör du fortsätta med det.

Vi försöker undvika att bygga från en godtyckligt vald HEAD-version i
förrådet.


### Måste jag meddela er när jag uppdaterar?

Vi [upptäcker](../Build_Metadata_Reference#UpdateCheckMode) nya utgåvor av
din app och uppdaterar våra metadata därefter. Då kontrollerar vi koden och
lägger till nya byggen i vårt system. Taggar är till stor hjälp när nya
versioner ska läggas till, men kom ihåg att skicka dem till
ursprungsförrådet varje gång. Om du flyttar källkoden till en annan
webbplats bör du förstås meddela oss. Det finns för närvarande vissa problem
med att upptäcka nya versioner när _AndroidManifest.xml_ flyttas, så om det
är brådskande kan du meddela oss när det händer.

Vissa apputvecklare skickar sammanslagningsbegäranden med alla relevanta
byggdata när de släpper en utgåva. Du behöver inte göra det, men det kan
påskynda arbetet. Som ett litet gemenskapsprojekt har vi historiskt varit
långsammare på att behandla uppdateringar än vi skulle önska, men
situationen förbättras hela tiden.

Våra uppdateringskontroller är enkla och läser bara byggfilerna: vi kör
ingen byggkod, så använd inte tidsbaserad versionshantering eller andra sätt
att beräkna versionen vid byggning, till exempel att slå samman flera
delversioner eller använda komplicerade funktionsanrop.


### Jag har publicerat en ny utgåva. Varför finns den inte i förrådet?

När vi upptäcker en ny utgåva kan det ta några dagar innan den hamnar i
förrådet, eftersom byggprocessen [har flera
steg](https://gitlab.com/fdroid/wiki/-/wikis/FAQ#how-long-does-it-take-for-my-app-to-show-up-on-website-and-client)
och bara körs en gång om dagen. Innan bygget är klart visas appen på
övervakningssidan under [F-Droid Monitor – Need
updating](https://monitor.f-droid.org/builds/needsupdate). Så länge texten
under *Versions* med lydelsen ”The current (recommended) version is *xxx*
(version code *yyy*)” visar versionsnumren för din senaste utgåva har vi
upptäckt den och APK-filen bör snart bli tillgänglig. Ge det lite tid.

En annan anledning kan vara att appen inte gick att bygga. Du kan följa
byggprocessen på [F-Droid Monitor –
Running](https://monitor.f-droid.org/builds/running) och föregående omgång
under [Build](https://monitor.f-droid.org/builds/build).


### Hur fungerar signeringen?

Paket som inte har konfigurerats för [reproducerbara
byggen](https://f-droid.org/docs/Reproducible_Builds/) signeras med F-Droids
nycklar. F-Droid skapar en ny nyckel för varje app som tas med. Alla
APK-filer som byggs från olika versioner av samma app signeras med samma
appnyckel. Om en app också distribueras som en utvecklarsignerad APK, till
exempel i Google Play Butik, har F-Droids APK dock en annan signatur.

Android kräver att en app har samma signatur som den installerade versionen
för att kunna uppgraderas direkt. Det skyddar mot oavsiktlig installation av
en opålitlig eller oönskad uppgradering och skyddar också appens privata
data, som bara den appen eller en app med root-behörighet kan komma åt.

Det här är ett *mindre* besvär för användare som vill byta från en version
signerad av en part till en version signerad av en annan. Om en användare
till exempel har installerat en version via F-Droid och senare vill byta
till en version som du själv signerar och distribuerar på annat håll måste
användaren avinstallera och installera om appen. I sig är det knappast ens
ett mindre besvär, men vid avinstallationen raderas appens privata data,
också det av säkerhetsskäl. Användaren vill därför antagligen exportera dem
först och importera dem igen efteråt.

Vi stöder och uppmuntrar också att du förbereder appar för [reproducerbara
byggen](https://f-droid.org/docs/Reproducible_Builds/), så att vi kan bygga
från källkod och jämföra med din officiella utgåva. Om de stämmer överens
när signaturen undantas kan vi publicera din officiella APK med din
signatur. Det är ett mödosamt arbete eftersom vi måste standardisera
byggparametrar och verktyg, men det bör löna sig i längden. Vi försöker
också verifiera våra egna byggen och får många binära skillnader, se
[resultaten från vår
verifieringsserver](https://verification.f-droid.org/). Det kommer dock att
förbättras med tiden.


### Kan APK-filer signerade med min nyckel tas med?

Ja, för [reproducerbara byggen](../Reproducible_Builds) tar F-Droid med dina
signerade APK-filer i det officiella förrådet när de har verifierats. Om det
misslyckas, till exempel för att appen inte kan byggas reproducerbart eller
för att du vill distribuera en app med slutna komponenter eller API-nycklar,
kan du lägga vilken APK som helst i ditt eget
”[F-Droid-binärförråd](../Setup_an_F-Droid_App_Repo)”. Användarna kan då
lägga till förrådet i sin F-Droid-klient för att hämta dina APK-filer.


### Krävs reproducerbara byggen?

Nej. Vi anser dock att de är bästa praxis och hoppas att du överväger att
göra din app reproducerbar. Se vår [snabbstartsguide: skicka in till
F-Droid](../Submitting_to_F-Droid_Quick_Start_Guide) för mer information.


### Hur hanterar jag ”fsck error in packed object” för min app?

För att vår _buildserver_ ska få exakt samma incheckningar som du lade in i
_git_ är [`git fsck`](https://git-scm.com/docs/git-fsck#_fsck_messages)
aktiverat som standard när nya incheckningar hämtas. Aktiveringen av _git
fsck_
[säkerställer](https://web.archive.org/web/20230407012910/https://groups.google.com/g/binary-transparency/c/f-BI4o8HZW0)
att incheckningarna [matchar](https://git-scm.com/docs/git-fsck#_discussion)
sina SHA1-kontrollsummor. Ibland innehåller Git-förråd skadade men
användbara incheckningar som inte kan ändras eftersom hela historiken bygger
på dem. För sådana fall finns funktionen
[_skipList_](https://git-scm.com/docs/git-fsck#Documentation/git-fsck.txt-fsckskipList)
i
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/14014/diffs)


### Kan jag driva ett eget F-Droid-paketförråd?<a name="Can_I_run_my_own_app_repo"></a>

Ja! Du kan också konfigurera och driva ett eget F-Droid-förråd med appar och
andra paket. Om du även släpper din egen app via andra appbutiker, som
Google Play, rekommenderar vi att du tar med dessa utgåvor i ditt eget
binärförråd. Det ger bland annat en källa till APK-filer för [reproducerbara
byggen](../Reproducible_Builds). Förrådet kan vara ett ”[enkelt
binärförråd](../Setup_an_F-Droid_App_Repo)” som inte använder byggsystemet i
_fdroidserver_, eller så kan du stå värd för en egen spegel av hela
F-Droid.org-förrådet.


### Kan jag se vem som installerar min app?

Nej. Information och mätvärden om installationer skulle visserligen vara
intressanta och användbara för dig, men det skulle kräva att vi spårade och
övervakade våra användare, vilket vi inte gör. Vi har ingen information om
vilka appar eller versioner människor installerar, om de behåller dem,
vilken annan programvara eller OS-version de använder eller något annat
sådant. Vi kan därför inte vidarebefordra den informationen.


### Kan jag spåra användare från min app?

Det kan du, men om du tar med någon form av spårning eller analys i appen,
även sändning av kraschrapporter, måste användaren uttryckligen välja att
delta. Fråga vid första körningen innan något skickas någonstans, eller ha
en inställning som är avstängd som standard. I andra fall kan vi fortfarande
ta med appen, men den märks med antifunktionen ”Tracking”. Användarna ser då
appen bara om de väljer att visa sådana appar.

Observera också att analysbibliotek från tredje part i form av proprietär
programvara, till exempel Google Analytics eller Flurry, inte är tillåtna
här.


### Kan jag inkludera annonser?

Ja, men:

1. Många användare ogillar annonser och tycker att de är påträngande. Vi
   märker appar som innehåller annonser så att användarna vet vad de får. De
   kan välja om sådana appar ska visas.
2. Ofta läggs annonser till i en app genom proprietär programvara i form av
   ett binärt bibliotek, en jar-fil. Det skulle förstås göra att din app
   inte kan tas med.


### Vilka bibliotek och beroenden är bra att använda?

För att vara fri programvara med öppen källkod måste hela appen vara det,
inklusive beroendena. Om du använder ofria eller proprietära bibliotek kan
vi inte bygga appen, och den kan därför inte tas med i vårt huvudförråd. Se
”Kan jag driva ett eget appförråd?” i det fallet. Det utesluter tyvärr alla
bibliotek som ingår i ”Google repository” i SDK-hanteraren, till exempel
play-services, fabric och firebase. Endast ”Android support repository” är
tillåtet.

För externa resurser bör du hålla dig till ”välkända förråd”, till exempel
Maven Central eller OSS Sonatype. Se den fullständiga listan i avsnittet
”srclib” i [referensen för byggmetadata](../Build_Metadata_Reference). Dessa
förråd är värd för användarförråd också. De ingår inte i listan över
betrodda förråd.

Om du behöver beroenden som inte finns i dessa förråd bör du undvika att
använda binära jar-filer direkt och i stället erbjuda ett enkelt sätt att
bygga dem från källkod: du kan till exempel tillhandahålla ett
förbyggnadsskript, inkludera dem i själva byggprocessen med en
Gradle-uppgift och lägga till bibliotekets källkod i projektet, direkt eller
som undermodul.

Ersättningar för vanliga kända alternativ:

Alla följande förslag bygger på subjektiva bedömningar av popularitet. Det
kan finnas andra fria projekt med öppen källkod som passar dina behov
bättre.

* Crittercism, BugSense — ACRA, Bugmenot, Sentry
* Google Analytics — Piwik
* Google Maps — OpenStreetMap, e.g. through
  [mapsforge](http://www.mapsforge.org), [osmdroid](http://osmdroid.org) or
  [maplibre](https://maplibre.org/)

### Är inte Googles SDK och bibliotek fri programvara med öppen källkod?

Mycket av Android är fri programvara med öppen källkod, men mycket är det
inte alls. Google tillhandahåller Android SDK:s binärfiler under en
proprietär licens, men nästan all källkod för Android SDK finns under
Apache-licensen. Googles API:er som används för att bygga appar med
Google-tjänster som Maps och GCM är fria i den mån biblioteket är
förinstallerat på enheten. Nästan alla Googles bibliotek, som Play Services,
Google Admob och GCM, är proprietära och kan inte tas med i F-Droids
huvudförråd.


### Vilket byggsystem ska jag använda?

Vi har bra stöd för byggen baserade på ”ant” och ”gradle”, medan ”maven”
bara användes en kort tid och för beroenden. För andra byggsystem kan du
behöva ge oss detaljerad information om hur de ska hanteras, så att vi kan
konfigurera appen rätt eller kanske till och med införliva stödet i våra
serververktyg.

Särskild anmärkning om Cordova-, PhoneGap- och HTML-appar:

Vi kan inte bygga Cordova-appar direkt, men nyare versioner gör det möjligt
att exportera den plattformsspecifika koden, som kan byggas fristående med
”gradle”. För närvarande kräver vi därför att den koden finns i
källkodsförrådet och är uppdaterad.


### Hur får jag min app borttagen?

Vårt paketeringsteam brukar som god praxis se till att vi har
ursprungsutvecklarnas samtycke innan appar läggs till i det officiella
f-droid.org-förrådet. Om du av någon anledning vill att vi tar bort din app
därifrån kan du be paketeringsteamet om det. Det snabbaste sättet att få din
begäran behandlad är troligen att öppna ett ärende i vår [ärendehanterare
för data](https://gitlab.com/fdroid/fdroiddata/-/issues). Du kan också nå
teamet via våra [andra kommunikationskanaler]({{ site.baseurl
}}/about/#contact).


### Hur kan min app bli borttagen?

Ändringar i appen som bryter mot våra [regler för
inkludering](../Inclusion_Policy) gör att appen tas bort eller arkiveras. Du
kan till exempel välja en licens för framtida versioner som förbjuder andra
att distribuera dem eller införa proprietära binärfiler i källkoden. Båda
dessa saker gör att framtida versioner inte visas i vårt förråd. För att vi
faktiskt ska ta bort hela appen krävs dock betydligt mer, till exempel
allvarliga säkerhetsbrister i tidigare versioner i kombination med
opublicerad källkod och en ovilja att samarbeta.

I vissa sällsynta fall måste vi också följa [begäranden om
borttagning](../Take-Down_Requests) i enlighet med våra övriga
policyer. Generellt rekommenderar vi att du undviker varumärkes- och
upphovsrättsintrång.


### Jag ser appar i de stora butikerna som är uppenbara kopior. Vore det inte bättre att göra min app till sluten källkod?

För det första beror det på licensen. Om du inte använder en copyleftlicens
som GPLv3 kan andra göra vad de vill med källkoden, även om de kan behöva
byta namn och profil på den. Om din app är licensierad under GPLv3 och de
som plagierat appen inte publicerar källkoden, om deras versioner uppenbart
innehåller proprietära annonsbibliotek eller om alla tecken på ditt
upphovsmannaskap helt enkelt har tagits bort, bryter kopiorna mot lagen. Då
bör du [begära att Google](https://www.google.com/android_dmca.html) tar
bort dem från sin appbutik. Du kan om du vill hota med DMCA eller andra
lokala lagar. Om inget annat hjälper bör du, innan du väljer en proprietär
licens, väga förlusten och förvirringen för den fria appens användare och
underhållare mot känslan av rättvisa när de olagliga klonerna förlorar de få
ören i annonsintäkter som de annars skulle ha fått. På längre sikt vill vi
förbättra donationerna via F-Droid så att du kan få ekonomiskt stöd. Vi
stöder redan Bitcoin, Litecoin, Open Collective och Liberapay samt andra
betalningsmetoder som du kan föreslå via en webbplats.
