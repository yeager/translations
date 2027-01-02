---
layout: page
title: 'Snabbguide till att skicka in appar till F-Droid'
---

Det här är en stegvis guide till att paketera en app för F-Droid. Det verkar
vara det bästa sättet att få in en app i förrådet, eftersom du kan skicka en
direkt sammanslagningsbegäran med appens metadata och på så sätt underlätta
för underhållarna.

## Förberedelser och kontroll av efterlevnad

Innan du föreslår att en app ska inkluderas bör du noggrant kontrollera att
den följer [inkluderingspolicyn](../Inclusion_Policy). Här är en kort
checklista.

1. Appen bör ha ett offentligt källkodsförråd och en licensfil för fri programvara. Kontrollera
  att förrådet innehåller den verkliga, uppdaterade källkoden
  och inte bara några platshållarfiler.
2. Appen bör bara ha fria beroenden med öppen källkod. Firebase och GMS är tydliga exempel
  på ofria bibliotek som inte accepteras. Om appen kan fungera, åtminstone delvis, utan dem
  bör du skapa en byggvariant eller version utan dem.
  Byggverktygen bör också vara fria. Om en proprietär IDE krävs kan appen inte
  inkluderas. F-Droid bygger ändå med kommandoradsverktyg och bygganvisningar hjälper bidragsgivarna.
3. Appens upphovsperson har informerats och motsätter sig inte inkluderingen. Om du
  inte är upphovspersonen bör du öppna ett ärende i appens förråd och be upphovspersonen om
  tillstånd.
4. [Metadatafilerna för beskrivningarna](../All_About_Descriptions_Graphics_and_Screenshots)
  har lagts till i förrådet. Det är en enkel struktur med textfiler och bilder som alltid
  bör läggas till före inkluderingen. Mappstrukturen följer Fastlane/Triple-T, men
  själva verktygen behövs inte.

När alla dessa krav är uppfyllda bör appen vara redo att inkluderas.

### Metadata hos originalprojektet

Varje incheckning för en officiell utgåva i appens ursprungliga Git-förråd
bör ha en tagg. Om AndroidManifest exempelvis innehåller `versionName:
'1.0'` behöver incheckningen taggen `v1.0`. Vi rekommenderar starkt att du
också lägger till metadata i appens källkodsförråd:

* _fastlane/metadata/android/en-US/short_description.txt_ (färre än 80
  tecken, ingen avslutande punkt)
* _fastlane/metadata/android/en-US/full_description.txt_
* _fastlane/metadata/android/en-US/images/icon.png_
* _fastlane/metadata/android/en-US/images/phoneScreenshots/1.png_
* _fastlane/metadata/android/en-US/images/phoneScreenshots/2.png_

Om AndroidManifest innehåller `versionCode: 123` bör det finnas en
motsvarande förklaring av vad som är nytt i versionen:

* _fastlane/metadata/android/en-US/changelogs/123.txt_ (högst 500 tecken)

Bläddra i katalogen med [metadata för
F-Droid-klienten](https://gitlab.com/fdroid/fdroidclient/-/tree/master/metadata/en-US)
för att se ett verkligt exempel.

Andra format och platser för [beskrivningar, grafik och
skärmbilder](../All_About_Descriptions_Graphics_and_Screenshots/) stöds
också. Katalogen _metadata/en-US_ kan exempelvis i stället heta
_fastlane/metadata/android/en-US_.

Skicka en sammanslagningsbegäran till appens utvecklingsteam om förrådet
saknar dessa filer och öppna ett ärende om det saknar versionstaggar. Med
dessa metadata på plats får utvecklaren direkt kontroll över
dem. Utvecklarens uppdateringar och framtida översättningar hämtas
automatiskt.

## Förstå byggmetadata

Vi tittar på byggmetadata för den officiella F-Droid-klienten som
exempel. Filen finns på
<https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/org.fdroid.fdroid.yml>.
Förrådet fdroiddata innehåller [byggmetadata](../Build_Metadata_Reference)
för alla appar i F-Droids huvudförråd i katalogen `metadata`. Verktyget
[fdroidserver](https://gitlab.com/fdroid/fdroidserver) används för att
bearbeta dessa metadata och köra bygget. Metadatafilens namn, alltså
`org.fdroid.fdroid`, motsvarar appens ID.

Den första delen av metadata beskriver appen och omfattar `AntiFeatures`,
`Categories`, `AuthorName`, `AuthorEmail`, `AuthorWebSite`, `License`,
`WebSite`, `SourceCode`, `IssueTracker`, `Translation`, `Changelog`,
`Donate`, `Liberapay`, `OpenCollective`, `Bitcoin` och
`Litecoin`. Informationen visas i klienten och på webbplatsen.

Den andra delen styr hur APK-filen byggs. Den omfattar:

* `RepoType` och `Repo`, metadata om källkodens versionshanteringssystem
* `Builds`, en lista med byggblock som vart och ett motsvarar en APK-fil som
  har byggts eller ska byggas
* `Binaries` och `AllowedAPKSigningKeys`, metadata om referensbinärfilen för
  reproducerbara byggen

När det finns ett nytt byggblock i `Builds` startar _fdroidserver_ ett bygge
enligt blocket. Följande byggblock beskriver till exempel en sådan process:

```yaml
  - versionName: 1.23.2
    versionCode: 1023052
    commit: 0ea06b1c1d68765c4a434d0b676b3e0f23f04cb1
    subdir: app
    gradle:
      - full
    scandelete:
      - app/src/androidTest/assets
      - app/src/test/resources
      - libs/sharedTest/src/main/assets
      - libs/index/src/commonTest/resources
    gradleprops:
      - strict.release
```

Först klonas källkoden från `Repo`. Sedan checkas revisionen som `commit`
anger ut. Arbetskatalogen sätts till `app`. Före bygget körs skannern på
källkoden och binärfilerna på sökvägarna i `scandelete` tas bort. Därefter
kör _fdroidserver_ ett Gradle-kommando för att bygga appen:

```sh
  gradle assembleFullRelease -Pstrict.release
```

APK-filen finns på standardplatsen för ett Gradle-projekt och kontrolleras
så att `versionName` och `versionCode` stämmer. Till sist signeras och
publiceras APK-filen tillsammans med övriga APK-filer.

Den sista delen beskriver hur appen ska uppdateras och omfattar
`AutoUpdateMode`, `UpdateCheckMode`, `UpdateCheckIgnore`,
`VercodeOperation`, `UpdateCheckName`, `UpdateCheckData`, `CurrentVersion`
och `CurrentVersionCode`. Den automatiska kontrollen med `checkupdates` går
varje dag igenom förrådet och letar efter nya versioner. Om en ny version
hittas uppdateras metadata och en sammanslagningsbegäran öppnas.

Mer information om varje byggmetadatafält finns i [referensen för
byggmetadata](../Build_Metadata_Reference) och [stilguiden för
förråd](../Repository_Style_Guide).

## Skriv byggmetadata för en Gradle-app

I följande steg antar vi att appens ID är `com.example`. Använd ett unikt ID
för appen som motsvarar ditt domännamn. Gör en förgrening av `fdroiddata`,
klona förrådet och skapa en ny gren från master, exempelvis
`com.example`. Mer information finns i
<https://gitlab.com/fdroid/fdroiddata/-/blob/master/CONTRIBUTING.md>. Vi
rekommenderar också att du [installerar
fdroidserver](../Installing_the_Server_and_Repo_Tools) när du skriver
metadata. Det kan hjälpa dig att formatera och kontrollera dem. Skapa
metadatafilen `metadata/com.example.yml`. Öppna den i din redigerare och
börja skriva. Du kan också utgå från en mall. Bland tusentals
byggmetadatafiler finns det vanligtvis någon liknande som du kan använda som
grund. Om appen exempelvis använder Flutter kan du söka efter Flutter-appar
i förrådet `fdroiddata`. Det finns också exempel i katalogen
[templates](https://gitlab.com/fdroid/fdroiddata/-/tree/master/templates).
Du kan även använda `fdroid import` för att skapa en mall med
_fdroidserver_.

Nu har du en tom metadatafil eller en enkel mall. Ange så mycket beskrivande
information som möjligt så att användaren kan lära känna appen och dess
upphovsperson bättre.

Lägg sedan till informationen i `Repo` och ett byggblock i `Builds`. För
Gradle-appar är det enkelt. Vanliga verktygskedjor, exempelvis Flutter,
omfattas också av våra mallar. Om appen byggs med andra verktygskedjor och
du inte hittar något exempel i _fdroiddata_ kan du definiera alla byggsteg
manuellt med `sudo`, `prebuild` och `build`. `output` måste anges så att
_fdroidserver_ hittar APK-filen.

## Konfigurera automatisk uppdatering

Om du inte har särskilda skäl att styra uppdateringarna manuellt bör du
konfigurera automatisk uppdatering. Det minskar underhållsarbetet för både
dig och F-Droids underhållare. När automatisk uppdatering är aktiverad
behöver du bara höja versionsnumret och tagga en ny utgåva. F-Droid
kontrollerar förrådet regelbundet och uppdaterar metadata när en ny version
hittas. För Gradle-appar där `versionName` och `versionCode` finns på
standardplatsen, alltså i `android`-blocket eller `AndroidManifest.xml`,
behövs ingen särskild konfiguration. Om versionsuppgifterna finns någon
annanstans behöver du däremot hämta dem med
`UpdateCheckData`. Versionsuppgifterna kan inte sättas samman eller beräknas
dynamiskt, eftersom F-Droid bara använder reguljära uttryck för att hämta
dem och inte kör Gradle-koden.

## Konfigurera ABI-uppdelning

ABI-uppdelning är inget absolut krav, men vi rekommenderar det starkt om
APK-filen är stor och uppdelningen kan minska storleken avsevärt.

Det finns för närvarande inget särskilt stöd för ABI-uppdelning. Varje APK-fil
bör därför läggas till som ett byggblock med en egen versionskod
och egna byggsteg. Du kan använda olika Gradle-byggvarianter eller egenskaper för
att bygga olika bibliotek med maskinkod. Du kan också ändra koden
i `prebuild` för att styra ABI. APK-filerna med olika ABI:er byggs
en i taget. Observera att versionskoderna för olika ABI:er måste anges
på ett särskilt sätt. F-Droid-klienterna uppdaterar alltid appen till APK-filen med
högst versionskod som kan installeras på enheten. Versionskoderna bör därför generellt
följa ordningen armeabi-v7a < arm64-v8a < x86 < x86\_64. Eftersom _fdroidserver_
bara behåller APK-filerna med högst versionskoder i `repo` och flyttar övriga
till `archive` måste versionskoderna för en ny version vara högre än
för en gammal. Siffrorna som representerar ABI måste alltså ligga sist
i versionskoderna. `VercodeOperation` behöver anges för att beräkna versionskoderna, exempelvis:

```yaml
VercodeOperation:
  - 10 * %c + 1
  - 10 * %c + 2
  - 10 * %c + 3
  - 10 * %c + 4
```

## Konfigurera reproducerbara byggen

Reproducerbara byggen är inget krav för att appar ska finnas på F-Droid. Vi
betraktar dem ändå som bästa praxis. Tyvärr är det inte enkelt att gå över
till dem senare, eftersom Android inte tillåter uppdateringar med en annan
signeringsnyckel. Användarna skulle då behöva installera om appen. Därför
uppmuntrar vi framför allt utvecklare av nya appar att använda
reproducerbara byggen.

Poängen med reproducerbara byggen är att utvecklarens signatur från den
publicerade APK-filen garanterar att vårt bygge är identiskt med
utvecklarens och därmed inte innehåller något otillåtet. Samtidigt
verifierar vår byggserver att utvecklarens bygge motsvarar den publicerade
källkoden och därmed inte heller innehåller något otillåtet.

Det ökar förtroendet och försvårar angrepp mot leveranskedjan. Det gör också
att ett fel inte kan finnas enbart i F-Droid-versionen eller tvärtom. Med
utvecklarens nyckel kan utvecklaren dessutom själv ge användarna
uppdateringar om vi av någon anledning tillfälligt inte kan det.

Vissa appar, särskilt de som bara använder Kotlin eller Java och saknar
maskinkod, är mycket enkla att göra reproducerbara. Andra kan kräva mer
arbete. Tyvärr går det inte alls att göra vissa appar reproducerbara.

Vi hoppas att utvecklarna håller med om att det åtminstone är värt att
försöka göra apparna reproducerbara med tanke på fördelarna. Om de inte kan
eller vill lägga tid och resurser på det respekterar vi naturligtvis deras
beslut.

Mer information finns här:

* [Mot ett reproducerbart
  F-Droid](https://f-droid.org/2023/01/15/towards-a-reproducible-fdroid.html)
* [F-Droids dokumentation om reproducerbara byggen](../Reproducible_Builds)
* [Projektet Reproducible Builds](https://reproducible-builds.org/)
* [HOWTO: diff & fix APKs for Reproducible
  Builds](https://gitlab.com/fdroid/wiki/-/wikis/HOWTO:-diff-&-fix-APKs-for-Reproducible-Builds)

## Testa metadata

De första byggmetadatan kanske inte fungerar som väntat. Vi behöver testa dem.
Om du har _fdroidserver_ installerat kör du `fdroid lint <appid>` för att få
tips om allmänna problem och `fdroid rewritemeta <appid>` för att formatera metadatafilen. Sedan
kan vi prova att bygga APK-filen med dessa metadata. Om du
vill göra det manuellt kan du läsa [dokumentationen](../Build_Server_Setup) om hur du
kör bygget lokalt. Du kan i stället använda vår CI för
att enkelt testa dina metadata. Checka in och skicka ändringarna till
din förgrening. Pipelinerna startas automatiskt. Om alla lyckas har du fungerande
byggmetadata. Om några misslyckas läser du loggen och rättar metadata därefter.

### Byggmiljö

På en bärbar dator med Ubuntu 21.10 i februari 2022 krävdes 2 GB
nätverkstrafik och 5 GB diskutrymme för att konfigurera en
F-Droid-byggmiljö.

Nätverksbehov:

* 60 MB för att klona _fdroiddata_ och _fdroidserver_ ytligt
* 75 MB för att installera _docker.io_
* 1 000 MB för att läsa in containern
* 800 MB för att bygga

Lagringsbehov:

* 1 000 MB för att klona förråden och installera _docker.io_
* 4 000 MB för att läsa in containern och bygga

Hämta och starta den senaste versionen av containern med serververktygen:

```sh
git clone --depth=1 https://gitlab.com/fdroid/fdroidserver ~/fdroidserver
sudo sh -c 'apt-get update &&apt-get install -y docker.io'
sudo docker run --pull=always --rm -itu vagrant --entrypoint /bin/bash \
  -v ~/fdroiddata:/build:z \
  -v ~/fdroidserver:/home/vagrant/fdroidserver:Z \
  registry.gitlab.com/fdroid/fdroidserver:buildserver
```

I containern:

```sh
. /etc/profile
export PATH="$fdroidserver:$PATH" PYTHONPATH="$fdroidserver"
export serverwebroot=/build
export JAVA_HOME=$(java -XshowSettings:properties -version 2>&1 > /dev/null | grep 'java.home' | awk -F'=' '{print $2}' | tr -d ' ')
cd /build
fdroid readmeta
fdroid rewritemeta com.example
fdroid checkupdates --allow-dirty com.example
fdroid lint com.example
fdroid build com.example
```

Om något kommando, exempelvis `fdroid readmeta`, ger ett fel rättar du
_~/fdroiddata/metadata/com.example.yml_ och försöker köra kommandot
igen. När bygget lyckats lämnar du containern, checkar in metadatafilen med
etiketten `New App` och skickar den till din fork:

```sh
exit
cd ~/fdroiddata
git add metadata/com.example.yml
git commit -m "New App: com.example"
git push origin com.example
```

Skapa en
[sammanslagningsbegäran](https://gitlab.com/fdroid/fdroiddata/-/merge_requests)
i förrådet _fdroiddata_ och välj din källgren _com.example_. Vänta på att
paketerarna tar upp begäran. Håll reda på eventuella frågor från dem och
svara så snart som möjligt.

### Felsökning

Du kan [få hjälp med F-Droid](../../about/#contact) via IRC, Matrix, XMPP,
e-post och några andra kanaler.

## Granskningsprocessen för appar

När förslaget om inkludering har skickats in går appen igenom en granskning
där F-Droids personal undersöker källkoden och avgör om appen passar för
inkludering. Om den inte gör det avgör de vilka steg som behövs för att den
ska passa.

Eftersom F-Droid är ett programvaruförråd som lovar användarna fri
programvara ska granskningen säkerställa att alla appar som distribueras
från F-Droids huvudförråd är fri programvara.

Här är några exempel på vad en granskare gör:

* De går till ditt källkodsförråd och letar efter upphovsrättsmeddelanden i
  licensfiler, inklusive _README_, för att kontrollera att appen ges ut
  under en [erkänd licens för fri programvara eller
  OSI-licens](https://spdx.org/licenses/).
* De granskar byggskriptet för att se vilket byggsystem du använder och om
  F-Droids byggserver kan hantera det. Ant och Gradle är vanligast och
  enklast.
* De försöker hämta en kopia av källkoden.
* De granskar alla källkodsfiler för att kontrollera att licenserna stämmer
  överens med motsvarande licens- och README-filer.
* De kontrollerar om appen använder förkompilerade bibliotek eller andra
  binära datablock.
* De granskar filer som inte är källkod för att identifiera [ofria
  resurser](https://monitor.f-droid.org/anti-feature/NonFreeAssets) i appen.
* De ögnar igenom källkoden för att se om appen använder ofria beroenden,
  visar annonser, spårar användare, främjar eller är beroende av tjänster
  eller appar som är ofria eller inte går att byta ut, eller gör något som
  skadar användarna eller annars är oönskat.
* De sammanställer en lista över eventuella
  [antifunktioner](https://monitor.f-droid.org/anti-features) i appen.
* De försöker ändra appen så att eventuell användning av proprietär
  tredjepartsprogramvara tas bort.
* De försöker hitta en lämplig uppdateringsprocess för appen, exempelvis
  genom att se hur utgåvorna förhåller sig till taggar i versionshanteringen
  och/eller versionsinformation i _AndroidManifest.xml_, build.gradle.kts,
  pubspec.yaml eller någon annanstans.
* De försöker skriva en lämplig metadatafil för appen och lägga till den i
  en lokal instans av F-Droids byggserver. (`fdroid rewritemeta` och `fdroid
  lint` används för att säkerställa att metadata har rätt format.)
* De försöker bygga appen i en isolerad miljö för att se om processen lyckas
  och ger en fungerande APK-fil.
* Vanligtvis används GitLab CI, men för appar som kräver mer resurser
  _(lagring, minne, tid)_ än CI-körarna kan erbjuda kan lokala datorer
  användas för att förbereda och testa metadata.
* Om allt gick bra lägger de till en ny metadatafil i sitt lokala Git-förråd
  _fdroiddata_ och synkroniserar ändringen till GitLab.

Om appen inte klarade något steg i granskningen ges återkoppling i den
ursprungliga tråden i inskickningskön där förslaget publicerades.

När förrådet _fdroiddata_ har uppdaterats på GitLab är det mest en tidsfråga
innan F-Droids officiella byggserver hämtar, bygger och publicerar appen i
F-Droids huvudförråd.

Du kan bekräfta att appen inkluderats genom att titta i [revisionshistoriken
för fdroiddata på
GitLab](https://gitlab.com/fdroid/fdroiddata/commits/master).

## Byggprocess

När appens metadata har lagts till i GitLab-förrådet _fdroiddata_ är nästa
steg att F-Droids huvudbyggserver hämtar appens källkod och tillhörande
komponenter, bygger appen och publicerar den i F-Droids huvudförråd.

Byggprocessen körs inte enligt ett schema. En ny omgång startar när den
föregående har publicerats och apparna behandlas i grupper _(du kan
uppskatta den genomsnittliga frekvensen genom att titta på [tidigare
omgångar](https://gitlab.com/fdroid/f-droid.org-transparency-log/-/commits/master))_.
Stegen sker bakom kulisserna och är till största delen automatiska, så den
som skickat in appen behöver bara vänta tills processen är klar.

En redogörelse för ett lyckat bygge av en app finns på appens egen sida på
F-Droids webbplats, till exempel [byggloggen för
F-Droid-klienten](https://f-droid.org/packages/org.fdroid.fdroid/#latest).

För appar vars byggen misslyckas finns loggen under byggomgången på sidan
[F-Droid Monitor – Running](https://monitor.f-droid.org/builds/running)
eller, om felet inträffade under föregående omgång, på sidan
[Build](https://monitor.f-droid.org/builds/build). Den är till hjälp när du
ska felsöka oväntade byggfel.

## Vad du kan förvänta dig

När appens metadata har godkänts och lagts till i Git-förrådet _fdroiddata_
på GitLab **visas appen inte omedelbart** i F-Droids huvudförråd.

Om appen inte har några byggproblem tar det ungefär 24 till 48 timmar från
att ändringen lagts in i _fdroiddata_ tills appen visas i
huvudförrådet.[1](https://f-droid.org/forums/topic/how-fast-the-main-f-droid-repository-updates/)
Tidsåtgången beror på att signeringen av APK-filen kräver mänsklig medverkan
när nyckellagret
öppnas.[2](https://f-droid.org/forums/topic/encouraging-f-droid-participation-by-developers/#post-17868)

Efter publiceringen är apparna omedelbart tillgängliga i förrådet och alla
klienter kan uppdatera eller installera dem. Det tar en stund att generera
sidorna för nya och uppdaterade appar på alla språk på f-droid.org, så
webbplatsen uppdateras något senare.

## Externa länkar

* [Kön för appförslag på F-Droids
  GitLab](https://gitlab.com/fdroid/rfp/issues) (för nya förslag)
* [Kön för appförslag i F-Droids
  forum](https://f-droid.org/forums/forum/submission-queue/) (för
  uppföljning av äldre förslag)
* [GitLab-förrådet _fdroiddata_](https://gitlab.com/fdroid/fdroiddata/)
* [Revisionshistorik för
  _fdroiddata_](https://gitlab.com/fdroid/fdroiddata/commits/master)
