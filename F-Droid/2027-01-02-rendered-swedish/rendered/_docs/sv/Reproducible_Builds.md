---
layout: page
title: 'Reproducerbara byggen'
---


### Inledning

F-Droid arbetar för att sprida [reproducerbara
byggen](https://reproducible-builds.org/docs/definition/) inom ekosystemet
för fri Android-programvara. Målet är byggprocesser som vem som helst kan
köra upprepade gånger och som ger exakt samma APK-fil som den ursprungliga
utgåvan. Arbetet är inriktat på tre huvudområden:

* Vår
  [byggmiljö](https://gitlab.com/fdroid/fdroidserver/-/tree/master/buildserver)
  är utformad för att underlätta reproduktion av byggen och är själv
  reproducerbar och möjlig att granska.
* Vi följer problem i byggverktygen som hindrar reproducerbara byggen,
  hjälper verktygens underhållare att rätta dem och samlar tillfälliga
  lösningar för apputvecklare på den här sidan.
* Vi hjälper utvecklare av appar som distribueras på <tt>f-droid.org</tt>
  att lösa problem med reproducerbara byggen genom utvecklarstöd,
  ärenderapporter och förslag på ändringar i källkoden.

F-Droid verifierar reproducerbara byggen genom att [kopiera
APK-signaturen](#reproducible-signatures) mellan originalutvecklarens bygge
och vårt ombygge. För att se om vår byggserver kan reproducera en app
kontrollerar du dess ”[Reproducibility
Status](https://f-droid.org/packages/org.fdroid.fdroid/#reproducibility_status)”
på appens sida. Det kan hjälpa oss att identifiera faktorer som förändras
över tid.

Den högsta standarden för reproducerbara byggen för att motverka problem med
[Trusting
Trust](https://www.cs.cmu.edu/~rdriley/487/papers/Thompson_1984_ReflectionsonTrustingTrust.pdf)
är [Diverse
Double-Compiling](https://dwheeler.com/trusting-trust/). Grundidén är att
använda två helt skilda uppsättningar byggverktyg för att skapa exakt samma
binärfil. Det är en svår men värdefull standard att uppnå. En del av arbetet
kan göras stegvis. Som ett led i detta kan F-Droid reproducera APK-filer som
originalutvecklaren byggt i sin egen miljö. De byggs ofta med andra
verktygskedjor eller operativsystem. För att se vilka appar som använder
detta tillvägagångssätt granskar du deras
[byggmetadata](https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/{packageName}.yml)
efter fälten
[`Binaries:`](https://f-droid.org/docs/Build_Metadata_Reference/#Binaries)
eller
[`binary:`](https://f-droid.org/docs/Build_Metadata_Reference/#build_binary).

#### Reproducerbara signaturer

F-Droid verifierar reproducerbara byggen med hjälp av
[APK-signaturen](https://source.android.com/docs/security/features/apksigning),
en form av [inbäddad
signatur](https://reproducible-builds.org/docs/embedded-signatures/). Det
kräver att man [kopierar](https://github.com/obfusk/apksigcopier) signaturen
från en signerad APK-fil till en osignerad och sedan kontrollerar om den
senare kan verifieras. De äldre v1-signaturerna för JAR täcker bara
APK-filens *innehåll*, så ZIP-metadata och ordningsföljd saknar
betydelse. V2- och v3-signaturer täcker däremot *alla andra byte i
APK-filen*. Därför måste APK-filerna vara helt identiska *före* och *efter*
signering, bortsett från signaturen, för att verifieringen ska lyckas.

När signaturen kopieras används samma algoritm som `apksigner` använder vid
signering av en APK-fil. Det är därför viktigt att originalutvecklarna gör
likadant när de signerar APK-filer, helst genom att använda
`apksigner`. `apksigner` byggs också reproducerbart [i
Debian](https://tests.reproducible-builds.org/debian/rb-pkg/trixie/amd64/android-platform-tools-apksig.html).

#### Verifieringsbyggen

Många personer och organisationer vill reproducera byggen för att
säkerställa att byggena på f-droid.org motsvarar originalkällkoden och att
inget har ändrats. I sådana fall publiceras inte de resulterande APK-filerna
för installation. [Verifieringsservern](../Verification_Server)
automatiserar processen.


#### Nuläge

Ganska många byggen kan redan verifieras utan extra arbete eftersom olika
Java-versioner ofta kompilerar kod till samma bytekod. Android SDK:s
`build-tools` skapar skillnader i de resulterande XML- och PNG-filerna och
så vidare. Det är vanligtvis inget problem eftersom `build.gradle` anger
exakt vilken version av `build-tools` som ska användas.

Allt som byggs med NDK är betydligt känsligare. Även om byggen använder
exakt samma NDK-version, exempelvis `r13b`, kan binärfilerna skilja sig åt
om de byggs på olika plattformar, exempelvis macOS och Ubuntu.

Dessutom måste vi se upp med sådant som innehåller tidsstämplar eller
byggsökvägar, är känsligt för sorteringsordningen och så vidare.

Google arbetar också för reproducerbara byggen av Android-appar, så det
hjälper att använda aktuella versioner av Android SDK. Ett konkret exempel
är att Gradles Android-insticksmodul automatiskt nollställer tidsstämplarna
i APK-filens ZIP-metadata från och med version 2.2.2.

### Publicera APK-filer med originalutvecklarens signatur

En app kan konfigureras så att originalutvecklarens signerade binärfiler
publiceras efter att man verifierat att de motsvarar dem som byggts med ett
byggrecept i _fdroiddata_. Publicering sker bara om de verkligen stämmer
överens. På så sätt kan F-Droid verifiera att en app är fri programvara och
ändå använda originalutvecklarens APK-signaturer. Förfarandet ingår i
[`fdroid
publish`](https://gitlab.com/fdroid/fdroidserver/-/blob/master/fdroidserver/publish.py).
Reproducerbarhetskontrollen vid publiceringen följer denna logik:

![Flödesschema för reproducerbarhetskontroll]({% asset
docs/reproducible-builds/publish.png %})

#### Publicera enbart APK-filer signerade av originalutvecklaren

Med den här metoden ska allt i metadata vara som vanligt, med tillägg av
direktivet [`Binaries`](../Build_Metadata_Reference/#Binaries) eller
[`Builds.binary`](../Build_Metadata_Reference/#build_binary) som anger var
binärfilerna (APK-filerna) hämtas och direktivet
[`AllowedAPKSigningKeys`](../Build_Metadata_Reference/#AllowedAPKSigningKeys)
som säkerställer att rätt signeringsnyckel används. F-Droid försöker då
aldrig publicera APK-filer signerade av F-Droid. Om `fdroid publish` kan
verifiera att den hämtade APK-filen motsvarar den som byggts från receptet i
_fdroiddata_ publiceras den hämtade filen. Annars hoppar F-Droid över
publiceringen av den appversionen.

#### Publicera både APK-filer signerade av originalutvecklaren och APK-filer signerade av F-Droid

Den här metoden tillåter publicering av både APK-filer signerade av
originalutvecklaren och APK-filer signerade av F-Droid. Det gör att vi kan
leverera uppdateringar till användare som installerat appar från andra
källor än F-Droid, exempelvis Play Store, samtidigt som vi levererar
uppdateringar till appar som byggts och signerats av F-Droid.

Det kräver att originalutvecklarens signaturer extraheras och läggs till i
_fdroiddata_. Signaturerna kopieras sedan till den osignerade APK-fil som
byggts från receptet i _fdroiddata_. Vi tillhandahåller ett kommando för att
enkelt extrahera signaturer från APK-filer:

```console
$ cd /path/to/fdroiddata
$ fdroid signatures F-Droid.apk
```

I stället för lokala filer kan du också ange HTTPS-URL:er till `fdroid
signatures`.

Signaturfilerna extraheras till appens metadatakatalog och kan sedan
användas med `fdroid publish`. En signatur består av 2–6 filer. Det kan vara
en v1-signatur med manifest, signaturfil och signaturblockfil och/eller en
v2/v3-signatur med APK Signing Block och dess position. Om APK-filen
signerades med v1 av exempelvis `signflinger` i stället för `apksigner`
finns också en `differences.json`. Resultatet av extraheringen kan se ut så
här:

```console
$ ls metadata/org.fdroid.fdroid/signatures/1000012/  # v1 signature only
CIARANG.RSA  CIARANG.SF  MANIFEST.MF
$ ls metadata/your.app/signatures/42/                # v1 + v2/v3 signature
APKSigningBlock  APKSigningBlockOffset  MANIFEST.MF  YOURKEY.RSA  YOURKEY.SF
```

### Verktyg

#### Jämföra APK-filer

Vi rekommenderar [`diffoscope`](https://diffoscope.org/) för att enkelt
hitta skillnader mellan referens-APK-filen från apputvecklaren och APK-filen
som `fdroidserver` skapade.

APK-filen som `fdroidserver` skapade finns till exempel under
`fdroiddata/build/com.example.app/app/build/outputs/apk/prod/release/example-1.0.0-prod-release-unsigned.apk`
när du kör lokalt, eller bland pipeline-artefakterna när du använder GitLab
CI. Anpassa sökvägen efter behov, exempelvis för andra byggvarianter än
`prod`.

#### Prioritera och rätta skillnader

[HOWTO: diff & fix APKs for Reproducible
Builds](https://gitlab.com/fdroid/wiki/-/wikis/HOWTO:-diff-&-fix-APKs-for-Reproducible-Builds)
på F-Droids wiki beskriver olika vanliga skillnader, vilka som normalt bör
prioriteras vid felsökning och hur vanliga problem kan rättas.

Där visas också hur du använder olika specialverktyg som kan ge bättre
resultat när `diffoscope` inte räcker till.

#### Verktyg för reproducerbara APK-filer

Skripten från
[reproducible-apk-tools](https://github.com/obfusk/reproducible-apk-tools),
som finns i _fdroiddata_ som en `srclib`, kan hjälpa till att göra byggen
reproducerbara. De kan exempelvis rätta radslut (CRLF respektive LF) eller
göra ordningen i ZIP-filer deterministisk om det inte är realistiskt att
undanröja orsaken till skillnaderna. Beroende på omständigheterna behöver
originalutvecklarna använda skripten innan de signerar APK-filerna,
byggreceptet i _fdroiddata_ använda dem eller båda delarna.

[disorderfs](https://salsa.debian.org/reproducible-builds/disorderfs)
skapades ursprungligen för att införa icke-determinism i byggprocesser. Det
kan också göra motsatsen och göra läsning från filsystemet deterministisk. I
vissa fall kan detta exempelvis göra `resources.arsc` reproducerbar. Här är
ett exempel från ett befintligt byggrecept:

```console
$ mv my.app my.app_underlying
$ disorderfs --sort-dirents=yes --reverse-dirents=no my.app_underlying my.app
```


### Möjliga orsaker till att byggen inte är reproducerbara

Det finns flera sätt som byggen kan bli omöjliga att reproducera exakt
på. Vissa är relativt enkla att undvika och andra svåra att rätta. Nedan
listar vi några vanliga orsaker.

Se även [det här
GitLab-ärendet](https://gitlab.com/fdroid/fdroiddata/-/issues/2816).


#### Fel: Android Studio ger icke-deterministisk ZIP-ordning

[Icke-deterministisk ordning på ZIP-poster i APK-filer gör byggen omöjliga
att reproducera](https://issuetracker.google.com/issues/265653160) (kan
kräva ett Google-konto).

Obs! Detta bör vara rättat i Gradle-insticksmodulen för Android
(`com.android.tools.build:gradle` / `com.android.application`) från `7.1.X`
och senare.

När du bygger APK-filer med Android Studio kan ordningen på ZIP-posterna
skilja sig från den i APK-filer som byggts genom att köra `gradle`
direkt. Det påverkar reproducerbarheten. Ordningen kan vara helt
icke-deterministisk och till och med skilja sig mellan byggen av samma
källkod.

En tillfällig lösning för äldre versioner är att köra `gradle` direkt, som
vid F-Droid- eller CI-byggen, utan Android Studio:

```console
$ ./gradlew assembleRelease
```

Obs! Beroende på signeringskonfigurationen kan du behöva signera APK-filen
med `apksigner` efteråt eftersom Android Studio inte signerar den i det här
fallet.


#### `apksigner` från build-tools >= 35.0.0-rc1 ger APK-filer som inte kan verifieras

Med `apksigner` från build-tools version 34 skapas APK-filer som kan
verifieras med `apksigcopier`, men med nyare versioner misslyckas
verifieringen. Vi följer problemet i
[#3299](https://gitlab.com/fdroid/fdroiddata/-/issues/3299) och mer
information finns i [ärende 105 för
apksigcopier](https://github.com/obfusk/apksigcopier/issues/105).
Ubuntu-avbildningarna för GitHub Actions CI har sedan juli 2024 version 35,
så du behöver manuellt välja `apksigner` från version 34 i stället för
standardvärdet ”latest version” i mallen.


#### Fel: baseline.prof är inte deterministisk

Ibland går filen `baselin.prof` inte att reproducera. Det finns några
möjliga tillfälliga lösningar:

1. Kör bygget igen tills filerna stämmer överens.
1. Använd samma antal processorkärnor som originalutvecklaren.
1. Inaktivera basprofilen.
  Lägg till detta i `build.gradle`:

  ```groovy
  tasks.whenTaskAdded { task ->
      if (task.name.contains("ArtProfile")) {
          task.enabled = false
      }
  }
  ```

  eller detta i `build.gradle.kts`:

  ```kotlin
  tasks.whenTaskAdded {
    if (name.contains("ArtProfile")) {
        enabled = false
    }
  }
  ```

#### Fel: baseline.profm är inte deterministisk

[Instabil
`assets/dexopt/baseline.profm`](https://issuetracker.google.com/issues/231837768)
(kan kräva ett Google-konto).

Se även [den här beskrivningen av tillfälliga
lösningar](https://gist.github.com/obfusk/61046e09cee352ae6dd109911534b12e).


#### Fel: coreLibraryDesugaring är inte deterministisk

Obs! Detta bör vara rättat i R8 (`com.android.tools:r8`) från `3.0.69` och
senare.

I vissa fall är byggen inte reproducerbara på grund av ett [fel i
`coreLibraryDesugaring`](https://issuetracker.google.com/issues/195968520)
(kan kräva ett Google-konto). Det här [påverkade
NewPipe](https://github.com/TeamNewPipe/NewPipe/issues/6486).


#### Fel: olika radslut i byggen på Windows och Linux

[Skillnader i radslut mellan byggen på Windows och Linux gör att byggen inte
kan reproduceras](https://issuetracker.google.com/issues/266109851) (kan
kräva ett Google-konto).

En tillfällig lösning är att köra
[`fix-newlines.py`](https://github.com/obfusk/reproducible-apk-tools#fix-newlinespy)
på den *osignerade* APK-filen med ”fel” radslut för att ändra dem från LF
till CRLF, eller tvärtom med `--from-crlf`, och sedan köra `zipalign` igen.


#### Parallell körning – reproducerbarheten kan bero på antalet processorer eller kärnor

Det kan påverka `.dex`-filer, även om det verkar ovanligt, eller
plattformsspecifik maskinkod, exempelvis kod kompilerad från Rust.

Begränsa till en CPU-kärna som tillfällig lösning:

```console
export CPUS_MAX=1
export CPUS=$(getconf _NPROCESSORS_ONLN)
for (( c=$CPUS_MAX; c<$CPUS; c++ )) ; do echo 0 > /sys/devices/system/cpu/cpu$c/online; done
```

Obs! Den här lösningen påverkar hela datorn, så vi rekommenderar att du
använder den i en tillfällig virtuell maskin eller container.

För Rust-kod kan du ange [`codegen-units =
1`](https://doc.rust-lang.org/rustc/codegen-options/index.html#codegen-units).

Se även [det här
GitLab-ärendet](https://gitlab.com/fdroid/rfp/-/issues/1519#note_1226216164).


#### Inbäddade byggsökvägar

Inbäddade [byggsökvägar](https://reproducible-builds.org/docs/build-path/)
orsakar reproducerbarhetsproblem för appar som byggs med exempelvis Flutter
eller python-for-android eller använder maskinkod, såsom Rust, C/C++ eller
valfri `libfoo.so`. Appar som helt skrivits i Java eller Kotlin brukar inte
påverkas.

Ofta är den enklaste lösningen att alltid använda samma arbetskatalog när du
bygger, exempelvis `/builds/fdroid/fdroiddata/build/your.app.id` för F-Droid
CI, `/home/vagrant/build/your.app.id` för F-Droids byggserver eller
`/tmp/build`. Du kan också skapa en katalog som motsvarar den som
ursprungsprojektet använder, exempelvis `/Users/runner` för macOS.

Obs! En underkatalog i den globalt skrivbara katalogen `/tmp` kan innebära
säkerhetsrisker på fleranvändarsystem.

Om SDK-sökvägen bäddas in i Flutter kan du flytta SDK:n till den sökvägen i byggreceptet
och konfigurera den med `flutter config --android-sdk <path>`. 
Det kanske inte räcker att ange `ANDROID_SDK_ROOT`.

Om biblioteket inte har rensats ordentligt kan felsökningsinformation finnas
kvar, och den innehåller ofta många sökvägar. Aktivera rensning med strip
för att ta bort dem. Det går att göra genom att ange rätt NDK-version eller
skicka `-s` till länkaren. Du kan också göra det manuellt, exempelvis med
`llvm-strip`.

#### Inbäddade tidsstämplar

Inbäddade [tidsstämplar](https://reproducible-builds.org/docs/timestamps/)
är den vanligaste orsaken till reproducerbarhetsproblem och bör undvikas.


#### Rensning av inbyggda bibliotek

Borttagning av symboler från bibliotek med maskinkod, exempelvis
`libfoo.so`, verkar ibland orsaka reproducerbarhetsproblem. Det är viktigt
att använda exakt rätt NDK-version när du bygger om, exempelvis
`r21e`. Ibland hjälper det att stänga av rensningen. Gradle verkar som
standard ta bort symboler från delade bibliotek även när appen får dem via
ett AAR-bibliotek. Så här stänger du av den här funktionen i Gradle:

```groovy
android {
    packagingOptions {
        doNotStrip '**/*.so'
    }
}
```


#### NDK:s `build-id`

På olika byggdatorer används olika sökvägar till NDK och projektet, och
därmed till dess `jni`-katalog. Det ger olika sökvägar till källfilerna i
felsökningssymbolerna. Länkaren skapar då ett annat `build-id` som finns
kvar när felsökningssymbolerna har tagits bort.

En möjlig lösning är att skicka `--build-id=none` till länkaren, vilket
stänger av genereringen av `build-id` helt.


#### NDK:s hashstil

LLVM anger olika standardvärden för länkare på olika plattformar. Efter att
[den här
incheckningen](https://github.com/llvm/llvm-project/commit/95dcaef00379e893dabc61cf598fe51c9d03414e#diff-061e3e32cfa3dd06717856cc16465106a3b72520eb9b0c2954513f194bd1696f)
införlivades i NDK används `--hash-style=gnu` som standard på Debian. För
att ändra hashstilen kan du skicka `--hash-style=gnu` till länkaren.


#### NDK:s Clang-versionssträng i avsnittet .comment

Sedan NDK r26 skiljer sig Clang-versionssträngen i kommentarsavsnittet
mellan byggen på macOS och Linux. Den ser ut så här

```
Android (12027248, +pgo, -bolt, +lto, +mlgo, based on r522817) clang version 18.0.1 (https://android.googlesource.com/toolchain/llvm-project d8003a456d14a3deb8054cdaa529ffbf02d9b262)
```

Det beror på att olika optimeringar är aktiverade för olika
plattformar. Hela avsnittet .comment kan tas bort med

```console
objcopy --remove-section .comment <file>
```


#### Revisioner av _platform_

År 2014 [ändrades](https://issuetracker.google.com/issues/37132313) Android
SDK-verktygen så att de [lade
in](https://android.googlesource.com/platform/frameworks/base/+/ad2d07d%5E!/)
två
[dataelement](https://android.googlesource.com/platform/frameworks/base/+/5283fab%5E!/)
i `AndroidManifest.xml` under byggprocessen, `platformBuildVersionName` och
`platformBuildVersionCode`. `platformBuildVersionName` innehåller revisionen
av _platform_-paketet som bygget riktas mot, exempelvis `android-23`. Olika
revisioner av samma _platform_-paket kan dock inte installeras
parallellt. SDK-verktygen stöder inte heller att den önskade revisionen
anges i byggprocessen. Det leder ofta till att attributet
`platformBuildVersionName` är den enda skillnaden mellan byggen som i övrigt
är reproducerbara.

_platform_ är den del av Android SDK som motsvarar standardbiblioteket på
telefonen. Versionen har två delar, en versionskod, ett heltal som anger
SDK-utgåvan, och en revision som anger felrättningsversionen för varje
plattform. Versionerna syns i den medföljande filen `build.prop`. Varje
revision har ett annat nummer i `ro.build.version.incremental`. Gradle kan
inte ange revisionen i `compileSdkVersion` eller `targetSdkVersion`. Bara en
`platform-23` kan vara installerad åt gången, till skillnad från
`build-tools` där varje utgåva kan installeras parallellt.

Här är två exempel där alla skillnader misstänks bero på olika revisioner av
plattformen:

* <https://verification.f-droid.org/de.nico.ha_manager_25.apk.diffoscope.html>
* <https://verification.f-droid.org/de.nico.asura_12.apk.diffoscope.html>


#### PNG-optimering

En vanlig del av Androids byggprocess är att köra ett
PNG-optimeringsverktyg, exempelvis `aapt singleCrunch`, `pngcrush`,
`zopflipng` eller `optipng`. De ger icke-deterministiska resultat och det är
fortfarande oklart varför. Eftersom PNG-filer normalt checkas in i
källkodsförrådet kan du som tillfällig lösning köra valfritt verktyg på
filerna och sedan checka in ändringarna, exempelvis med `git`. Stäng
därefter av standardoptimeringen av PNG genom att lägga till följande i
`build.gradle`:

```groovy
android {
    aaptOptions {
        cruncherEnabled = false
    }
}
```

Observera att verktyg som `svgo` kan göra liknande optimeringar av
SVG-filer.


#### PNG-filer från vektorritbara resurser

[Androids Gradle-insticksmodul skapar PNG-resurser från vektorritbara
resurser för äldre
Android-versioner](https://developer.android.com/reference/tools/gradle-api/7.3/com/android/build/api/dsl/VectorDrawables#generateddensities).
De skapade PNG-filerna är tyvärr inte reproducerbara.

Du kan stänga av genereringen av PNG-filer genom att lägga till detta i
`build.gradle`:

```groovy
android {
    defaultConfig {
        vectorDrawables.generatedDensities = []
    }
}
```


#### R8-optimeraren

Vissa R8-optimeringar verkar vara icke-deterministiska och ger olika bytekod
vid olika byggen.

R8 försöker till exempel optimera användningen av `ServiceLoader` genom att
skapa en statisk lista över alla tjänster i koden. Ordningen i listan kan
variera mellan byggena, och listan kan till och med vara ofullständig. Det
enda sättet att undvika detta beteende är att stänga av sådana optimeringar
genom att ange vilka klasser som optimeras i `proguard-rules.pro`:

```proguard
-keep class kotlinx.coroutines.CoroutineExceptionHandler
-keep class kotlinx.coroutines.internal.MainDispatcherFactory
```

Var försiktig med R8. Testa alltid byggena flera gånger och stäng av
optimeringar som ger icke-deterministiska resultat.

Om DEX-bytekoden skiljer sig åt beroende på antalet processorkärnor kan du
prova att uppdatera R8 till version 8.6.33, 8.7.20, 8.8 eller senare. Vissa
problem med detta har rättats.

#### DEX-klasser i fel ordning

Även om innehållet stämmer går bygget inte att reproducera om klassfilerna
har fått varandras namn. Detta rättades för paket i AGP 8.8, men vi har sett
problemet även för APK-filer. Prova först med en nyare AGP.

#### Resursminskning

Det går att minska APK-filens storlek genom att ta bort oanvända resurser ur
paketet. Det är användbart när ett projekt beror på stora bibliotek som
AppCompat, särskilt när R8 eller ProGuard används för att minska kodmängden.

Resursminskningen kan dock öka APK-filens storlek på olika plattformar,
särskilt om det finns få resurser att ta bort. Då används den ursprungliga
APK-filen i stället för den med färre resurser. Det är ett
icke-deterministiskt beteende hos Gradle-insticksmodulen. Undvik
resursminskning om den inte minskar APK-filens storlek avsevärt.


#### Versionshanteringsinformation

Från och med version 8.3 av Gradle-insticksmodulen för Android genereras
versionshanteringsinformation som standard och inkluderas i APK-filen i
`META-INF/version-control-info.textproto`, till exempel

```Proto
repositories {
  system: GIT
  local_root_path: "$PROJECT_DIR"
  revision: "3a443877cd53e37d85cbc52adc8cfd558919d373"
}
```

Vi förstår att utvecklare bygger och testar under det vanliga arbetet, men
ladda upp APK-filer för utgåvor som byggts efter taggningen, från ett rent
arbetsområde vid incheckningen som taggen pekar på, utan lokala ändringar
eller kvarvarande filer från tidigare byggen. Stäng bara i undantagsfall av
`vcsInfo` när det inte går att göra så, eftersom informationen annars kan
orsaka problem. Det gör du så här:

```groovy
    buildTypes {
        release {
           vcsInfo.include false
        }
    }
```


#### ZIP-metadata

APK-filer använder ZIP-formatet, som ursprungligen utformades för
MSDOS-filsystemet FAT. UNIX-filbehörigheter lades till som ett
tillägg. APK-filer behöver bara det enklaste ZIP-formatet utan
tillägg. Tilläggen tas ofta bort när den slutliga utgåvan signeras, men
byggprocessen kan lägga till dem. Till exempel:

```diff
--- a2dp.Vol_137.apk
+++ sigcp_a2dp.Vol_137.apk
@@ -1,50 +1,50 @@
--rw----     2.0 fat     8976 bX defN 79-Nov-30 00:00 AndroidManifest.xml
--rw----     2.0 fat  1958312 bX defN 79-Nov-30 00:00 classes.dex
--rw----     1.0 fat    78984 bx stor 79-Nov-30 00:00 resources.arsc
+-rw-rw-rw-  2.3 unx     8976 b- defN 80-000-00 00:00 AndroidManifest.xml
+-rw----     2.4 fat  1958312 b- defN 80-000-00 00:00 classes.dex
+-rw-rw-rw-  2.3 unx    78984 b- stor 80-000-00 00:00 resources.arsc
```

#### Verktygskedjor som skiljer sig åt

Olika verktygskedjor kan ge olika binärfiler. Ett vanligt fall är att flera
JDK-versioner eller JDK-distributioner används för att bygga
APK-filen. Ibland kan till och med Gradle blanda JDK-versioner när det
bygger en APK-fil. Ta bort oanvända JDK-versioner för att undvika sådana
problem.

Jämförelsen av APK-filerna visar poster i `classes.dex`-filerna som dessa,
exempelvis för Java 17 jämfört med Java 11:

```diff
-    .annotation system Ldalvik/annotation/Signature;
-        value = {
-            "()V"
-        }
-    .end annotation
```

Eller så här, exempelvis för Java 17 jämfört med Java 21

```diff
-    .annotation system Ldalvik/annotation/MethodParameters;
-        accessFlags = {
-            0x8010
-        }
-        names = {
-            null
-        }
-    .end annotation
```

Olika NDK-versioner ger också olika binärfiler. Det går vanligtvis att se
via metadata, exempelvis LLD-versionen, i biblioteken med maskinkod. Sedan
NDK r26d har dock ett märkligt beteende observerats. Ibland ändras bara
`.shstrtab`-avsnitten i bibliotekens ELF-filer när NDK är
installerat. Biblioteken kan byggas tillsammans med appen eller hämtas från
ett Maven-förråd. Om AGP hittar en installerad NDK använder det NDK för att
rensa biblioteket, men i praktiken ändras bara
`.shstrtab`-avsnittet. Kontrollera noga att NDK-konfigurationen motsvarar
originalutvecklarens, inklusive NDK-versionen och om AGP använder den.

F-Droids byggserver stöder för närvarande följande JDK-versioner:

* 25 från Debian Trixie
* 21 från Debian Trixie
* 17 från Debian Bookworm
* 11 från Debian Bullseye
* 8 från Debian Sid

Observera att versioner som inte finns i den aktuella stabila Debian-utgåvan
(Trixie) kan bli otillgängliga med tiden. Vi rekommenderar därför att du
uppdaterar så långt det går.

#### Stöd för sidstorlekar på 16 KB

Från och med Android 15 stöder Android enheter som är konfigurerade med en
sidstorlek på 16 KB. Om appen använder NDK-bibliotek, direkt eller indirekt
via ett SDK, behöver du bygga om den för att den ska fungera på dessa
enheter. Mer information finns
[här](https://developer.android.com/guide/practices/page-sizes).


#### Språkspecifika anvisningar

Bibliotek med maskinkod kan byggas med olika verktyg och språk. De kan ha
liknande problem med reproducerbara byggen, men metoderna för att rätta dem
skiljer sig åt. Nedan finns några kända lösningar.


##### ndk-build

Du kan lägga till `LOCAL_CFLAGS += <compiler args>` och `LOCAL_LDFLAGS += -Wl,<linker args>`
i `Android.mk` -filer eller i `build.gradle` /`build.gradle.kts`:

```groovy
android {
    defaultConfig {
        externalNativeBuild {
            ndkBuild {
                arguments "LOCAL_CFLAGS+=<compiler args> LOCAL_LDFLAGS+=-Wl,<linker args>"
            }
        }
    }
}
```

##### CMake

För CMake 3.13 och senare kan du lägga till `add_compile_options("<compiler args>")` och `add_link_options(LINKER:<linker args>)`
globalt i `CMakeLists.txt`, exempelvis för att ta bort `build-id`:

```cmake
add_link_options("LINKER:--build-id=none")
```

Kommandot fungerar bara för bibliotek som läggs till efter att det
har anropats, så det bör anropas i början av CMake-filen. För
CMake-versioner före 3.13 kan du i stället använda `target_compile_options(<target> PRIVATE <compiler args>)` och
`target_link_libraries(<target> LINKER:<linker args>)` för varje mål. Det kan också anges i Gradle-filer:

```groovy
android {
    defaultConfig {
        externalNativeBuild.cmake {
          cFlags "<compiler args> -Wl,<linker args>" // or
          arguments "-DCMAKE_C_FLAGS=<compiler args> -DCMAKE_SHARED_LINKER_FLAGS=-Wl,<linker args>"
        }
    }
}
```

Det här kan också användas för att ändra beteendet hos bibliotek från pub
för Flutter-appar, exempelvis paketet `jni`:

```kotlin
import com.android.build.gradle.LibraryExtension
subprojects {
    plugins.withId("com.android.library") {
        if (name == "jni") {
            extensions.configure<LibraryExtension>("android") {
                defaultConfig {
                    externalNativeBuild {
                        cmake {
                            arguments += "-DCMAKE_SHARED_LINKER_FLAGS=-Wl,--build-id=none"
                        }
                    }
                }
            }
        }
    }
}
```

Flaggan `-ffile-prefix-map` kan användas för att ta bort inbäddade
byggsökvägar. Den kan läggas till direkt i `CMakeLists.txt`:

```cmake
add_compile_options("-ffile-prefix-map=${CMAKE_CURRENT_SOURCE_DIR}=.")
```

eller i `build.gradle`:

```groovy
externalNativeBuild {
    cmake {
        cFlags "-ffile-prefix-map=${rootDir}=."
        cppFlags "-ffile-prefix-map=${rootDir}=."
    }
}
```

##### Go

Länkarargument kan läggas till i `CGO_LDFLAGS`. Några andra användbara
argument för `go build` är `-ldflags="-buildid="`, `-trimpath` för att
undvika inbäddade byggsökvägar och `-buildvcs=false`.

##### Rust

Kompilator- och länkarargument kan läggas till i [Cargo `build.rustflags` ](https://doc.rust-lang.org/cargo/reference/config.html#buildrustflags)
och [rustc Codegen Options](https://doc.rust-lang.org/rustc/codegen-options/index.html). Länkarargument kan läggas till med `-C link-args=-Wl,<linker args>`
och `--remap-path-prefix=<old>=<new>` kan läggas till för att ta bort byggsökvägar.

En instabil funktion,
[trim-paths](https://doc.rust-lang.org/cargo/reference/unstable.html#profile-trim-paths-option),
har lagts till i Cargo för att ta bort alla absoluta sökvägar i Rust.

Rusts verktygskedja bör låsas till samma version som originalutvecklarens. Det kan du göra när du installerar rustup med `rustup-init.sh -y --default-toolchain <version>`.

När paketet `openssl` använder en medföljande version av OpenSSL som byggs
från källkod behöver OpenSSL-biblioteket konfigureras särskilt för att bli
reproducerbart. Du kan ange `SOURCE_DATE_EPOCH` för att ta bort inbäddade
tidsstämplar och sätta `CARGO_TARGET_DIR` till en absolut sökväg, exempelvis
`/tmp/build`, så att den inbäddade sökvägen blir densamma på olika
datorer. NDK måste också finnas på samma sökväg, vilket kan lösas genom att
länka till samma sökväg.

Sökvägen till `CARGO_HOME` spelar också en viktig roll och hamnar i de
byggda biblioteken. Vi rekommenderar att du använder samma sökväg i alla
byggen, exempelvis genom att exportera variabeln innan du kör `rustup` eller
andra byggkommandon. Glöm inte heller att läsa in `env` därifrån.

#### Biblioteksspecifika anvisningar

Vissa bibliotek genererar icke-deterministisk kod på grund av tidsstämplar,
osorterade iterationer med mera. Nedan dokumenteras några kända lösningar:

##### AboutLibraries-insticksmodulen för Gradle

Du kan hindra den här insticksmodulen (`com.mikepenz.aboutlibraries.plugin`)
från att lägga till en tidsstämpel i JSON-filen den genererar genom att
lägga till följande i `build.gradle`:

```groovy
aboutLibraries {
    // Remove the "generated" timestamp to allow for reproducible builds
    excludeFields = ["generated"]
}
```

För `build.gradle.kts` lägger du till detta i stället:

```kotlin
aboutLibraries {
    // Remove the "generated" timestamp to allow for reproducible builds
    excludeFields = arrayOf("generated")
}
```

##### EventBus

Det genererar [icke-deterministisk
kod](https://github.com/greenrobot/EventBus/issues/715) som kan sorteras
efter att klasserna har skapats. Detaljerade anvisningar finns i [Eternitys
källkod](https://codeberg.org/Bazsalanszky/Eternity/commit/05123c70682e5988ad5f0ff111f97b66a87d8806).


### Migrering till reproducerbara byggen

#### Att göra

* Sorteringsordning i JAR-filer för APK-filer
* Olika versioner av `aapt` ger olika resultat, bland annat i XML och i
  namnen på underkatalogerna i _res/_


#### Källor

* <https://gitlab.com/fdroid/fdroidserver/commit/8568805866dadbdcc6c07449ca6b84b80d0ab03c>
* [Verification Server](../Verification_Server)
* <https://verification.f-droid.org>
* <https://reproducible-builds.org>
* <https://wiki.debian.org/ReproducibleBuilds>
* <https://gitian.org/>
* [Google-ärende #70292819 – platform-27\_r01.zip skrevs över av en ny
  uppdatering](https://issuetracker.google.com/issues/70292819)
* [Google-ärende #37132313 – platformBuildVersionName försvårar
  reproducerbara byggen och skapar onödiga
  skillnader](https://issuetracker.google.com/issues/37132313)
* [Google-ärende #110237303 – icke-deterministisk byggning av resources.arsc
  förhindrar reproducerbara
  APK-byggen](https://issuetracker.google.com/issues/110237303)
* [Icke-reproducerbar eller icke-deterministisk kodgenerering med
  navigation.safeargs.kotlin](https://issuetracker.google.com/issues/189498001)
* [Onödiga skillnader i DEX-koden beroende på antalet processorer som
  används vid bygget](https://issuetracker.google.com/issues/269181868)
* [När AssembleBundleTask sammanställer paketet hamnar DEX-filerna i fel
  ordning, vilket ger en avvikande
  kontrollsumma](https://issuetracker.google.com/issues/384870255)
* [Olika DEX-bytekod beroende på antalet processorkärnor förstör
  reproducerbara byggen](https://issuetracker.google.com/issues/366412380)
* [Onödiga skillnader i DEX-koden beroende på antalet processorer som
  används vid bygget](https://issuetracker.google.com/issues/269181868)
