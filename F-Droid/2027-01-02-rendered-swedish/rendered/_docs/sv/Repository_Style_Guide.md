---
layout: page
title: 'Stilguide för förråd'
---

Den här sidan är __under arbete__ och behöver ses över av ämnesexperter,
särskilt när det gäller faktakontroll.

Guiden ger mer detaljerad information om vad som ska anges i
metadatafälten. De flesta uppgifterna är inaktuella och kommer efter hand
att slås samman med handboken.

### Källkod

* *Till exempel* <https://gitlab.com/fdroid/fdroidclient/tree/master>

F-Droid-servern publicerar inte en APK-fil direkt på nätet. I stället
behöver servern källkod som går att bygga en APK-fil från. På så sätt
säkerställer servern att den resulterande APK-filen korrekt återger
källkoden utan dolda antifunktioner.

Eftersom F-Droid bygger varje app från källkoden med Android SDK och ant,
gradle eller maven, ibland med hjälp av Android NDK, vanliga
GNU/Linux-program och lite förbehandling i Bash, är chansen stor att F-Droid
kan bygga appen om du ser en fil som heter _AndroidManifest.xml_ eller
_build.gradle_ i källkoden.

Observera att de flesta projekt använder färdigbyggda bibliotek. Deras
källkod finns på annat håll. För ant finns biblioteken i `libs/` och externa
bibliotek anges i _project.properties_-filerna. För gradle anges de i
_build.gradle_ och hämtas vanligtvis från <http://mvnrepository.com>. För
maven finns `pom.xml`-filer som beskriver beroendena. Om färdigbyggda
bibliotek med inbyggd kod används finns de ofta i `res/raw/` eller
`assets/`. De bör nämnas i _README_. Exemplet ovan har ett JAR-beroende med
en texthänvisning och använder inga externa bibliotek, så inga ytterligare
hänvisningar behövs.


### Licens

- *Till exempel* Övergripande licens:
<https://gitlab.com/fdroid/fdroidclient/blob/master/LICENSE> (hela källkoden
omfattas av *GPLv3+*); - *Till exempel* Källkodshuvud:
<https://gitlab.com/fdroid/fdroidclient/blob/master/app/src/main/java/org/fdroid/fdroid/AppDetails.java>
(filhuvudet anger *GPLv3+*); - *Till exempel* Bibliotek:
<https://gitlab.com/fdroid/fdroidclient/tree/master/libs> (se filen
_LICENSE_ med *Apache License, Version 2.0* för biblioteket); - *Till
exempel* Grafik: <https://f-droid.org/about> (se licensen *CC BY-SA 3.0* för
grafiken)

Alla appar i F-Droids förråd *måste* vara FOSS, fri programvara med öppen
källkod. Om programvaran inte tydligt anger en licens som finns med som fri
programvarulicens i [GNU:s
licenslista](http://www.gnu.org/licenses/license-list.html#SoftwareLicenses)
är den förmodligen inte fri.

Om appens källkod saknar _README_ och _LICENSE_ är det mycket svårt för
F-Droid-gemenskapen att verifiera att hela källkoden, biblioteken och
grafiken var för sig har en lämplig fri licens med öppen
källkod. Kontrollera därför gärna att varje källkodsfil har ett filhuvud,
att bibliotekskatalogen har en textfil och att det finns ett tydligt besked
i källkoden eller på appens officiella webbplats om licenserna för allt som
hör till appen.

*Obs!* Det behövs ett förtydligande om användningen av
*GNU General Public License **v2***. Androids stödbibliotek och
de flesta andra Android-bibliotek har *Apache-licens*. Av tekniska
och juridiska skäl kan dessa inte kombineras med
*GNU General Public License **v2***. För en app
som ges ut under *GPL**v2*** är det bara juridiskt
godtagbart om källkodens filhuvuden anger ”GPLv2 **eller
senare**”. Då kan vi välja *GPL**v3*** som
övergripande licens, eftersom GPLv3 är juridiskt förenlig
med Androids stödbibliotek och de andra biblioteken.


### Sammanfattningar

Sammanfattningen bör så kort som möjligt beskriva vad appen gör eller låter
användaren göra. Använd till exempel ”Ta emot och skicka e-post” i stället
för ”E-postklient”.


### Beskrivningar

Beskrivningar bör skrivas objektivt och neutralt. Minst det första stycket
bör beskriva vad appen är och vilka funktioner den har. Därefter kan du ge
kortfattad hjälp för särskilda funktioner eller problem och länka till
externa resurser. Ta vid behov också med länkar till relaterade, kompatibla
eller nödvändiga appar, men inte till appar som utgör alternativ.

Några andra kommentarer:

-   Formuleringar som ”en app för anteckningar på Android” bör aldrig
    förekomma. Det framgår redan att den är för Android och att det är en
    app.
-   Säg på samma sätt inte ”det är fri programvara” eller ”den har öppen
    källkod”, eftersom det redan framgår.
-   Ta inte med kompatibilitetsuppgifter, exempelvis ”för Android 2.3+”,
    eftersom de hanteras automatiskt. Ta bara med dem när klientappen inte
    automatiskt kan identifiera kompatibiliteten.
-   Sammanfattningen visas alltid tillsammans med beskrivningen, så undvik
    att upprepa den.
-   Om F-Droid-bygget skiljer sig från ett vanligt bygge bör du beskriva
    skillnaderna.
-   Texten bör aldrig skrivas ur utvecklarens perspektiv, till exempel ”Jag
    skrev den här kattgalleriappen för att jag gillar katter”.

Annan information som är värd att nämna:

-   Kräver appen root-behörighet?
-   Kan den samverka med andra appar?
-   Hur lätt är den att använda?


### Donationer

Om ett projekt tar emot donationer går den bästa donationslänken till en
särskild sida som projektet underhåller för ändamålet. Om en sådan sida
saknas går det att länka till en sida där det finns en donationsikon eller
liknande. Det ger dock en sämre upplevelse om någon väljer ”Donera” i
F-Droid-klienten och sedan måste leta efter uppgifterna på sidan. Uppmuntra
om möjligt utvecklarna att skapa en särskild donationssida.


### Antifunktioner

Vissa program, även fri programvara med öppen källkod, kan ha egenskaper som
anses oönskade och som vi kallar
[_antifunktioner_](https://monitor.f-droid.org/anti-features). När det är
möjligt tar F-Droid-gemenskapen ändå med dessa appar i förrådet, men
markerar och katalogiserar antifunktionerna för att varna användarna i
F-Droid-klienten och webbens förrådsvisare. Även om programvara med
antifunktioner kan inkluderas i F-Droid är den ofta inte helt fri
programvara med öppen källkod. Annonsering och spårning av användaraktivitet
möjliggörs till exempel ofta av ofria binärbibliotek, vilket kan äventyra
appens inkludering i F-Droids förråd.


### Uppdatera

* <https://gitlab.com/fdroid/fdroidclient/graphs/master>
* <https://gitlab.com/fdroid/fdroidclient/network/master>
* <https://f-droid.org/news-and-reviews>

Arbetet är inte klart när appen har lagts till i förrådet. Vi måste hålla
versioner, beskrivningar och URL:er uppdaterade.

Det viktigaste är att veta när nya versioner publiceras. Vi har tre
automatiska metoder och en manuell. Vi kan använda taggar, kontrollera
_AndroidManifest.xml_ i förrådets senaste revision eller kontrollera Google
Play. Om de metoderna inte fungerar måste vi kontrollera versionen av
paketet som de ursprungliga utvecklarna publicerar, antingen genom att öppna
Google Play-sidan eller genom att hämta en APK-fil och kontrollera dess
version. Taggar är det naturliga sättet att märka nya versioner. Leta efter
dem under ”releases”, till exempel på
[github.com](https://github.com/dschuermann/document-viewer/releases), eller
i katalogen ”tags” för SVN-förråd. Om du inte hittar några taggar kan du
hjälpa till genom att öppna ett ärende om det. I exemplet länkar vi till en
ändringslogg som reservkontroll. Andra möjligheter är en nedladdningssida på
Google Code eller en Google Play-länk.
