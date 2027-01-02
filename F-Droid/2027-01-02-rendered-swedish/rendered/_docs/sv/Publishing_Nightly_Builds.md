---
layout: page
title: 'Publicera nattliga byggen'
---

När användare kör nattliga byggen får du snabbt återkoppling på den pågående
utvecklingen. Ett viktigt sätt att få sådan återkoppling är att göra det så
enkelt som möjligt att installera och hålla de nattliga byggena
uppdaterade. F-Droids verktyg låter dig nu automatisera hela processen för
appar som använder GitLab CI.

F-Droids förråd för nattliga byggen bygger på den vanliga Android-filen
_~/.android/debug.keystore_ som Android-verktygen skapar
automatiskt. Signeringsnyckeln används för att signera både de nattliga
byggena och förrådsindexet. Det ska vara enkelt att konfigurera och hantera,
men säkerhetsnivån är __inte__ densamma som i ett vanligt F-Droid-förråd!

Eftersom syftet är att underlätta utvecklingen är det också rimligt att
återanvända en gemensam _debug.keystore_ i teamet. Då går alla
felsökningsbyggen att byta ut mot varandra. Vissa problem blir mycket
enklare att felsöka eftersom appens tillstånd kan bevaras när du installerar
egna felsökningsbyggen, till exempel för att lägga till loggning.

## Automatiska versionskoder

För nattliga byggen fungerar det vanliga sättet att ange `versionCode` i Git
för varje utgåva inte längre särskilt bra. För att Android ska behandla
varje nytt bygge som en möjlig uppdatering måste `versionCode` öka, men det
är inte rimligt att checka in en ändring varje gång. Därför behövs en
automatisk mekanism för att ange `versionCode`:

* En tidsstämpel i sekunder (`date +%s`) ökar alltid.
* Öka `versionCode` för den senaste utgåvan, exempelvis 104030034,
  104030035, 104030036.
* Antalet Git-incheckningar (`git rev-list --first-parent --count HEAD`) ger
  en uppfattning om var i koden bygget gjordes.

För många appar är en kombination bäst. I F-Droid har vi variabeln
`DB_VERSION` för den interna databasen. Vi hanterar bara uppgraderingar av
databasen, aldrig nedgraderingar. Därför måste den vara den viktigaste delen
av `versionCode`. Ett bygge med `DB_VERSION = 77` ska inte uppgraderas av
ett bygge med `DB_VERSION = 75`. Den mindre betydelsefulla delen är sedan
antalet incheckningar. Koderna kan då se ut så här, 7502543, 7502544,
7702601 och så vidare. De första två siffrorna anger `DB_VERSION` och de
sista fem anger antalet incheckningar, utfyllt med nollor.

## Konfigurera GitLab CI

Det här förutsätter att appen redan har en _.gitlab-ci.yml_ och att byggen
körs i GitLab CI. Det fungerar också för forkar av huvudprojektet som har
_.gitlab-ci.yml_.

1. Kör `fdroid nightly --show-secret-var` i det lokala Git-förrådet som du
   konfigurerar, till exempel _fdroid/fdroidclient_. Kommandot skriver ut
   den publika SSH-nyckeln. Med `--show-secret-var` skrivs även base64-kodad
   text ut som du ska klistra in i den hemliga variabeln
   `DEBUG_KEYSTORE`. Var försiktig! Texten är hela _debug.keystore_ och
   måste skyddas därefter!

2. Skapa ett nytt ”projekt” på GitLab genom att lägga till _-nightly_ i
   namnet. Exempelvis blir <https://gitlab.com/fdroid/fdroidclient> till
   <https://gitlab.com/fdroid/fdroidclient-nightly> och
   <https://gitlab.com/eighthave/fdroidclient> till
   <https://gitlab.com/eighthave/fdroidclient-nightly>.

3. Lägg i det nya projektets förrådsinställningar till den publika
   SSH-nyckeln från _debug.keystore_ som en driftsättningsnyckel, exempelvis
   `https://gitlab.com/eighthave/fdroidclient-nightly/settings/repository`.

4. Klistra i CI/CD-inställningarna för projektet som byggs in värdet i en
   hemlig GitLab CI-variabel med namnet `DEBUG_KEYSTORE`, exempelvis på
   `https://gitlab.com/eighthave/fdroidclient/settings/ci_cd`.

5. Konfigurera sedan grenen _master_ i avsnittet för skyddade grenar på
   samma sida för att minska risken att _debug.keystore_ läcker. Om det inte
   går att tvångspusha till _master_ skrivs alla försök att hämta de lagrade
   hemligheterna permanent in i Git-historiken. Utan skyddet kan någon med
   pushbehörighet lägga en incheckning på en gren som skriver ut
   hemligheterna och sedan ta bort incheckningen för att dölja sina
   handlingar.

6. Lägg till ett _deploy_-steg i _.gitlab-ci.yml_ som bara skapar nattbygget
   som ska publiceras och sedan kör `fdroid nightly`. Till exempel:

```yaml
deploy_nightly:
  stage: deploy
  only:
    - master
  script:
    - ./gradlew assembleDebug
    - pip3 install fdroidserver
    - export PATH=~/.local/bin:$PATH
    - fdroid nightly
```

För ett verkligt exempel med _gitlab-ci_, se _fdroidclient_

* <https://gitlab.com/fdroid/fdroidclient-nightly>
* <https://gitlab.com/fdroid/fdroidclient/blob/master/.gitlab-ci.yml>

## Konfigurera för GitHub Actions

GitHub och GitHub Actions är båda proprietära plattformar som används
flitigt för att utveckla fri programvara. Eftersom F-Droid inte främjar
proprietär programvara finns inget officiellt stöd för GitHub Actions. Alla
F-Droids verktyg är fri programvara, så bidragsgivare har skapat en GitHub
Action baserad på F-Droids verktyg.

1. Kör `fdroid nightly --show-secret-var` i det lokala Git-förrådet som du
   konfigurerar, till exempel _fdroid/fdroidclient_. Kommandot skriver ut
   den publika SSH-nyckeln. Med `--show-secret-var` skrivs även base64-kodad
   text ut som du ska klistra in i den hemliga variabeln
   `DEBUG_KEYSTORE`. Var försiktig! Texten är hela _debug.keystore_ och
   måste skyddas därefter!

2. Skapa ett nytt ”projekt” på GitHub genom att lägga till _-nightly_ i
   namnet. Exempelvis blir <https://github.com/f-droid/fdroidclient> till
   <https://github.com/f-droid/fdroidclient-nightly> och
   <https://github.com/eighthave/fdroidclient> till
   <https://github.com/eighthave/fdroidclient-nightly>.

3. Lägg i det nya projektets säkerhetsinställningar till den publika
   SSH-nyckeln från _debug.keystore_ som en driftsättningsnyckel, exempelvis
   `https://github.com/eighthave/fdroidclient-nightly/settings/keys`.

4. Öppna inställningarna för projektet som byggs och välj ”Actions” under
   ”Secrets” i avsnittet ”Security”. Klistra in hela utdataraden för
   `DEBUG_KEYSTORE` som en ny förrådshemlighet med namnet `DEBUG_KEYSTORE`,
   exempelvis på
   `https://github.com/eighthave/fdroidclient/settings/secrets/actions`.

5. Lägg till ett _nightly_-steg i _.github/workflows/_ som bara skapar
   nattbygget som ska publiceras och sedan kör `fdroid nightly`. Till
   exempel:

```yaml
name: Publish nightly build
on:
  push:
    branches:
      - main
jobs:
  nightly:
    name: Publish nightly build
    runs-on: ubuntu-latest
    environment: nightly
    steps:
      - name: Checkout
        uses: actions/checkout@v4
      - name: Gradle Wrapper Validation
        uses: gradle/wrapper-validation-action@v3
      - name: Set up JDK 17
        uses: actions/setup-java@v2
        with:
          distribution: 'adopt'
          java-version: 17
      - name: Build
        run: |
          # use timestamp as Version Code
          export versionCode=$(date '+%s')
          sed -i "s,^|(|s*versionCode|)  *[0-9].*,|1 $versionCode," app/build.gradle*
          ./gradlew assembleDebug
      - name: fdroid nightly
        run: |
          sudo add-apt-repository ppa:fdroid/fdroidserver
          sudo apt-get update
          sudo apt-get install apksigner fdroidserver --no-install-recommends
          export DEBUG_KEYSTORE=${{ secrets.DEBUG_KEYSTORE }}
          fdroid nightly --archive-older 10
```

Det finns ett alternativ baserat på Docker som underhålls av @wardvl,
[wardvl/f-droid-nightly-action](https://github.com/wardvl/f-droid-nightly-action/).

## Konfigurera för GitHub och Travis CI

1. Skapa en ny _debug.keystore_ för varje app eftersom GitHub bara tillåter
   att en driftsättningsnyckel används i ett förråd. Förvara filen säkert
   eftersom den innehåller signeringsnyckeln för ditt nattliga bygge.

```bash
keytool -genkey -v -keystore im.zom.messenger-debug.keystore \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -alias androiddebugkey -storepass android -keypass android \
  -dname "CN=Android Debug,O=Android,C=US"
```

2. Ange en driftsättningsnyckel på GitHub för
  `https://github.com/zom/zom-android-nightly` genom att gå till
  `https://github.com/zom/zom-android-nightly/settings/keys`. Den
  publika SSH-nyckeln skrivs ut när du kör:

```bash
fdroid nightly --keystore im.zom.messenger-debug.keystore
```

3. Markera _Allow write access_ i GitHubs inställningar för
   driftsättningsnyckeln
4. Använd `--show-secret-var` för att skriva ut innehållet i den hemliga
   variabeln. Var försiktig! Texten är hela _debug.keystore_ och måste
   skyddas därefter! Kommandot skriver ut base64-kodad text som du ska
   klistra in i en ”Environment Variable” i Travis CI på
   `https://travis-ci.org/zom/Zom-Android/settings`. Döp variabeln till
   `DEBUG_KEYSTORE` och kontrollera att ”Display value in build log” är
   __OFF__.

```bash
fdroid nightly --keystore im.zom.messenger-debug.keystore --show-secret-var
```

Här är ett enkelt exempel på hur du lägger till _fdroidserver_ i Travis CI
så att APK-filen driftsätts efter ett lyckat test:

```yaml
sudo: required
language: android

addons:
  apt:
    sources:
      - sourceline: 'ppa:fdroid/fdroidserver'
    packages:
      - fdroidserver
      - openssh-client

android:
  components:
    - tools
    - platform-tools
    - build-tools-26.0.2
    - android-25
  licenses:
    - 'android-sdk-license-.+'

script:
  - ./gradlew test

after_success:
  - fdroid nightly -v
```

För ett verkligt exempel, se _Zom_:

* <https://github.com/zom/Zom-Android-nightly>
* <https://github.com/zom/Zom-Android/blob/master/.travis.yml>
* <https://travis-ci.org/zom/Zom-Android>
