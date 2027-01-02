---
author: ByteHamster
authorWebsite: https://github.com/ByteHamster
layout: post
title: 'Android-uppdateringar och TLS-anslutningar'
---

Leverantörer av Android-enheter är kända för sina korta supportperioder. De
tillhandahåller uppdateringar under en begränsad tid eller levererar till
och med enheter med gamla Android-versioner. Utvecklarna måste då hantera
att många olika Android-versioner används. Android 4.x används fortfarande
av omkring 2 % av de aktiva enheterna på Google Play. Gamla telefoner har
ofta fortfarande godtagbar prestanda och med anpassade ROM:ar kan de fungera
bra än i dag. Tyvärr stöder inte alla enheter anpassade ROM:ar, och alla
användare vill inte besvära sig med att installera en.

[AntennaPod](https://antennapod.org/) är en poddhanterare med öppen källkod
för Android som jag underhåller. AntennaPod förlitar sig inte på en central
server utan hämtar poddflödena direkt med hjälp av användarens enhet. Det är
bra för användarnas integritet eftersom ingen får en fullständig lista över
deras prenumerationer. Tyvärr får allt fler användare med gamla
Android-versioner problem med vissa poddflöden. Orsaken är att servrar
uppdateras till nyare TLS-versioner som inte finns på dessa enheter. Att
uppgradera servrarnas TLS-version är definitivt bra eftersom det gör
kommunikationen säkrare. Därför levererar de flesta webbläsare en egen
teknikstack som de kan uppdatera oberoende av enhetsleverantörerna. Alla
andra appar som är beroende av anslutningar till många servrar de inte
kontrollerar, som AntennaPod, får tyvärr fortfarande problem. Användarna får
då hämtningsfel som detta: `Failure in SSL Library, usually a protocol
error`. Det är illa eftersom användarna hindras från att lyssna på
poddar. Även om detta i grunden är enhetsleverantörens fel drabbar det till
slut apputvecklarna.

`TLSv1.1` och `TLSv1.2` stöds från Android 4.1 och aktiverades som standard
i Android 5.0. Det finns också ett antal chifferuppsättningar och certifikat
som inte stöds i Android 4.x. Även om problemet för närvarande bara drabbar
användare av Android 4.x kommer fler att drabbas framöver när servrar
uppgraderas till `TLSv1.3`. `TLSv1.3` levererades först med Android 10, som
körs på omkring 8 % av de aktiva enheterna på Google Play. Mer information
om SSL-stödet i Android finns på [referenssidan för
SSLSocket](https://developer.android.com/reference/javax/net/ssl/SSLSocket).
Utvecklarna måste nu hantera följderna av att leverantörerna försummar
programuppdateringar.

Det här är ett känt problem, så Google publicerade ett bibliotek som heter
`ProviderInstaller`. Det är ganska enkelt att använda
(`ProviderInstaller.installIfNeeded(context);`) och löser alla dessa problem
direkt. Eftersom leverantören hålls uppdaterad via Google Play Services
oberoende av appen behöver apputvecklarna inte längre bekymra sig om det.

Det låter för bra för att vara sant, eller hur? Googles `ProviderInstaller`
har en ganska stor nackdel. Bibliotekets källkod är sluten, så det kan inte
användas i appar som publiceras på F-Droid. AntennaPod byggs för närvarande
i två varianter, en med 100 % fri programvara för F-Droid och en med
biblioteket `ProviderInstaller` för Google Play Butik. Det innebär att
användarna på F-Droid hamnar efter. De får fortfarande anslutningsproblem
med vissa servrar och betraktar det som ett fel i AntennaPod.

Ett alternativ som fungerar med F-Droid är att inkludera biblioteket med
öppen källkod [`Conscrypt`](https://github.com/google/conscrypt/). Att
paketera biblioteket med AntennaPod föreslogs först av @Slinger i en [pull
request för
AntennaPod](https://github.com/AntennaPod/AntennaPod/pull/4077). Att
paketera `Conscrypt` med en app är lika enkelt som att använda Googles
`ProviderInstaller`, men det har två stora nackdelar:

* Apputvecklarna måste uppdatera säkerhetsprovidern regelbundet. Det är
  extra arbete för underhållarna och kan ställa till problem för appar med
  en långsam utvecklingscykel.
* Att paketera `Conscrypt` ökar APK-filens storlek. För AntennaPod innebär
  det att appen blir omkring 4 MB större, en ökning med 40 % bara för denna
  till största delen osynliga ändring. Tänk nu att varje app skulle behöva
  göra det för att få en uppdaterad TLS-stack. Om varje app på F-Droid som
  använder nätverket måste inkludera ytterligare 4 MB TLS-bibliotek skulle
  användningen av lagringsutrymme öka märkbart.

Lyckligtvis finns det en lösning! Idén är att skriva en leverantörsapp med
öppen källkod, precis som Googles leverantör, som enbart paketerar
`Conscrypt` och tillhandahåller ett stabilt API som låter andra appar ladda
det. Den kan då uppdateras oberoende av appar som AntennaPod och
F-Droid. Leverantörsappen skulle helt enkelt kunna ha en klass med något i
stil med detta:

```java
public static void install() {
    Security.insertProviderAt(Conscrypt.newProvider(), 1);
    Log.d(TAG, "Provider installed.");
}
```

Vi skulle sedan kunna utveckla ett bibliotek med öppen källkod som använder
`ClassLoader` för att inkludera biblioteket `Conscrypt` från
leverantörsappen.

```java
Context targetContext = context.createPackageContext("com.bytehamster.providerinstaller",
        Context.CONTEXT_INCLUDE_CODE | Context.CONTEXT_IGNORE_SECURITY);
ClassLoader classLoader = targetContext.getClassLoader();
Class installClass = classLoader.loadClass("com.bytehamster.providerinstaller.ProviderInstallerImpl");
Method installMethod = installClass.getMethod("install", new Class[]{ });
installMethod.invoke(null);
installed = true;
```

Kodexempel finns också, något mer detaljerade, på [GitHub
Gist](https://gist.github.com/ByteHamster/f488f9993eeb6679c2b5f0180615d518).

Det är förstås en säkerhetsrisk att bara inkludera kod från en annan
app. När du inkluderar leverantören kör du främmande kod i din egen
applikations kontext. Hur kontrollerar du att leverantören inte är skadlig?
Det finns några sätt att kontrollera att leverantören är tillförlitlig:

* Låt en betrodd applikation vara leverantör. Själva F-Droid-applikationen
  skulle kunna paketera leverantören, hålla den uppdaterad och
  tillhandahålla det stabila API:et. Appar skulle då kunna hårdkoda F-Droids
  paketnamn och verifiera dess signatur. Problemet är att användare som
  bygger F-Droid själva eller använder alternativ som
  [G-Droid](https://f-droid.org/packages/org.gdroid.gdroid/) inte skulle
  kunna använda de uppdaterade biblioteken.
* Biblioteket skulle kunna fråga Android-systemet efter kompatibla appar som
  tillhandahåller `Conscrypt` och inkludera en av dem. För att säkerställa
  att det är säkert skulle biblioteket kunna begränsas till att bara
  inkludera leverantören om den är en systemapp. Då skulle F-Droids
  privilegierade tillägg kunna paketera och tillhandahålla
  `Conscrypt`. Många F-Droid-användare använder dock troligen inte det
  privilegierade tillägget, så vi skulle fortfarande inte nå alla användare.
* För mig verkar den bästa lösningen vara en fristående app (som
  `org.fdroid.securityprovider`) som tillhandahåller `Conscrypt`. Detta
  diskuterades också på [F-Droids
  forum](https://forum.f-droid.org/t/lack-of-tls-1-2-breaking-apps-in-older-androids/9823)
  och föreslogs ursprungligen av `@bubu`. En betrodd aktör som F-Droid
  skulle kunna bygga leverantören och signera den med sina
  nycklar. Nycklarna skulle sedan kunna verifieras av de anropande appar som
  vill inkludera `Conscrypt`.

Jag skulle gärna se att något hände på det här området. Vi bör definitivt
undersöka möjligheterna med en säkerhetsleverantörsapp med helt öppen
källkod. Tyvärr är jag ganska upptagen med att underhålla AntennaPod och kan
därför inte underhålla biblioteket och installationsappen. Det finns en
konceptdemonstration på [GitHub
Gist](https://gist.github.com/ByteHamster/f488f9993eeb6679c2b5f0180615d518),
men det saknar säkerhetskontroller. Det vore också bra att lägga till enkla
sätt att uppmana användarna att installera leverantören vid TLS-fel. Om du
är intresserad av att möjliggöra en leverantör med öppen källkod kan du
titta på [F-Droids
forum](https://forum.f-droid.org/t/lack-of-tls-1-2-breaking-apps-in-older-androids/9823).

Några kommentarer

* Det här inlägget skrevs ur en apputvecklares perspektiv. Jag försöker få
  AntennaPod att fungera så bra som möjligt för alla användare, även för dem
  med Android 4.x. Som användare bör du fundera på om du fortfarande vill
  använda gamla Android-versioner som 4.x. Android 4.4 släpptes 2014, för
  sex år sedan. Många kritiska säkerhetsproblem har rättats sedan dess. Att
  exponera en så gammal enhet mot internet kan vara en stor säkerhetsrisk,
  oberoende av vilka TLS-bibliotek som ingår i apparna.
* Innan jag undersökte detta visste jag inte att man kan använda
  `ClassLoader` för att köra en annan apps kod. Det är ganska praktiskt och
  kan användas till exempelvis insticksmoduler. Jag skulle gärna se vad
  andra utvecklare bygger med det.
