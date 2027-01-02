---
author: tasn
layout: post
title: 'Lägga till React Native-appar i F-Droid'
---

[React Native](https://reactnative.dev/) är ett populärt ramverk med öppen
källkod för apputveckling. Det gör det enkelt att bygga plattformsoberoende
appar med plattformarnas egna gränssnittskomponenter. Det gör det till ett
bra val för utvecklare som bygger appar för alla plattformar.

Därför valde vi det när vi började arbeta med den nya appen [EteSync
Notes](https://github.com/etesync/etesync-notes/). Det gjorde att vi på
mycket kort tid kunde bygga en app som återanvänder 100 % av koden på
Android, iOS och webben, och även för datorer när vi släpper
skrivbordsklienterna.

Eftersom vi själva är ett projekt med öppen källkod och sedan länge är
mycket nöjda F-Droid-användare var en av våra viktigaste frågor inför
appbygget om React Native-appar kan byggas på F-Droid. Vi hittade inget
tydligt svar när vi sökte på nätet. I
[fdroiddata-förrådet](https://gitlab.com/fdroid/fdroiddata/) såg vi sedan
några omnämnanden av react-native, som ledde oss till React Native-appar som
finns på F-Droid. Vi vet alltså att det går, men saknade bara kunskapen om
hur.

Resten av inlägget förutsätter att du känner till F-Droids metadatafiler och
[hur man bygger vanliga
Android-appar](https://gitlab.com/fdroid/fdroiddata/blob/master/CONTRIBUTING.md).

Det finns några huvudsakliga utmaningar med att bygga React Native-appar på
F-Droid:

1. React Native-appar har två system för byggen och beroendehantering, ett
   för React Native och ett för Android.
2. React Native-appar kräver en nyare Node.js-miljö än den som finns på
   F-Droid.
3. React Native-appar har förbyggda beroenden som levereras via JavaScripts
   system för beroendehantering. Vi behöver tala om för F-Droid att
   komponenterna faktiskt är fri programvara med öppen källkod (FLOSS) och
   är förenliga med F-Droid.

Innan vi fortsätter att förklara de viktiga komponenterna och hur de
samverkar finns här den [fungerande specifikationsfilen för EteSync
Notes](https://gitlab.com/fdroid/fdroiddata/-/blob/master/metadata/com.etesync.notes.yml)
som referens.

Det första du behöver ta hand om är direktivet `subdir`. React Native-appar
har sitt Android-byggsystem i en underkatalog i förrådet i stället för i
rotkatalogen. Oftast är det `android/app`, men det kan vara annorlunda i din
konfiguration.

Nästa sak vi behöver, och som kanske inte krävs i ditt fall, är en
tillräckligt ny version av `node` och `yarn`. F-Droid använder Debian
Stretch för byggsystemet. Inte ens i distributionens backports fanns en
tillräckligt ny version av `node`. Det enklaste sättet att få tag på Node
var därför att använda en förbyggd binärfil, kontrollera dess kontrollsumma
och sedan installera `yarn` med `npm`. Så här ser det ut:

```yaml
    sudo:
      - curl -Lo node.tar.xz https://nodejs.org/dist/v10.18.1/node-v10.18.1-linux-x64.tar.xz
      - echo "8cc40f45c2c62529b15e83a6bbe0ac1febf57af3c5720df68067c96c0fddbbdf node.tar.xz"
        | sha256sum -c -
      - tar xJf node.tar.xz
      - cp -a node-v10.18.1-linux-x64/. /usr/local/
      - npm -g install yarn
```

Nästa steg är att installera alla JavaScript-beroenden. Det kan göras med
direktivet `init`, så här: `init: yarn install`.

Nu bör vi ha allt som behövs för att bygga vår React Native-app, men byggena
kommer fortfarande att misslyckas. Orsaken är att F-Droid automatiskt
upptäcker potentiellt ofria beroenden i bygget och stoppar det om sådana
hittas. Nästa steg är därför att låta F-Droid automatiskt ta bort de
potentiellt ofria beroenden som våra JavaScript-beroenden har hämtat, så
här:

```yaml
    scandelete:
      - node_modules/
```

Nu går det framåt och alla potentiellt ofria beroenden tas bort. Bygget
kommer dock fortfarande att misslyckas eftersom några av dessa beroenden
faktiskt behövdes! Nu är det vårt ansvar att hitta de beroenden vi behöver
och säkerställa att de verkligen är fria och har öppen källkod samt är
förenliga med F-Droid. Det vanligaste felet gäller ett ”okänt Maven-förråd”
som pekar på `../node_modules/...`. Om alla dina JavaScript-beroenden
verkligen är fria med öppen källkod kan du bortse från dessa fel. De betyder
bara att beroendena kommer från ett JavaScript-beroende i stället för via
Maven, vilket återigen är mycket vanligt. Vi återkommer till dem om ett
ögonblick. Det andra, allvarligare problemet gäller att filer med ändelserna
`.jar`, `.aar` och `.so` tas bort. Här måste du vara extra noggrann med att
kontrollera att filerna verkligen är fria med öppen källkod, kommer från en
betrodd källa och bara är förkompilerade för att förenkla
distributionen. När du har hittat alla förekomster av de två problemen ovan
kan du be F-Droid att ignorera dem:

```yaml
    scanignore:
      - android/build.gradle
      - node_modules/jsc-android
      - node_modules/react-native/android/com/facebook/react/react-native/*/
      - node_modules/react-native-appearance/android/build.gradle
      - node_modules/react-native-reanimated/android/build.gradle
      - node_modules/react-native-safe-area-context/android/build.gradle
      - node_modules/react-native-screens/android/build.gradle
      - node_modules/react-native-sodium/libsodium/*/lib/libsodium.so
      - node_modules/react-native-vector-icons/android/build.gradle
      - node_modules/@react-native-community/async-storage/android/build.gradle
      - node_modules/@react-native-community/masked-view/android/build.gradle
      - node_modules/@react-native-community/netinfo/android/build.gradle
```

De tre första raderna krävs av alla React Native-appar. De anger bara React
Natives centrala beroenden, som är fri programvara med öppen källkod. Resten
ska läggas till beroende på dina egna beroenden enligt beskrivningen
ovan. Observera att vissa [Expo](https://expo.io/)-moduler är beroende av
ofria komponenter och därför kan vara oförenliga med F-Droid.

Nu bör din app kunna byggas för F-Droid. Gå bara igenom [riktlinjerna för
bidrag](https://gitlab.com/fdroid/fdroiddata/blob/master/CONTRIBUTING.md)
för att se till att allt är i ordning.


## Avslutande kommentarer

Som du ser är det ganska enkelt att bygga React Native-appar på F-Droid när
man vet hur. Det finns dock några förbättringar som skulle kunna göras i
F-Droid för att underlätta processen. Det vore bra om F-Droids byggmaskiner
innehöll en aktuell version av Node och kanske även ett direktiv för att
automatiskt inkludera några av stegen ovan.

Det här är allt vi behövde göra för att [EteSync
Notes](https://github.com/etesync/etesync-notes/) skulle byggas korrekt på
F-Droid. Vi på EteSync försöker göra det enklare att bygga appar som är
fria, har öppen källkod, är krypterade från början till slut och respekterar
användarnas integritet. Därför släppte vi nyligen
[Etebase](https://www.etebase.com/). Om du delar vårt engagemang för att
skydda användarnas frihet och integritet får du gärna [gå med i vår
gemenskap](https://www.etebase.com/about/#contact).
