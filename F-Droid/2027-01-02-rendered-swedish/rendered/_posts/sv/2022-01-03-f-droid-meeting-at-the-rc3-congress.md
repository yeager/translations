---
author: ByteHamster
authorWebsite: https://github.com/ByteHamster
layout: post
title: 'F-Droid-träff på RC3-kongressen'
---

[Chaos Computer Clubs
kongress](https://en.wikipedia.org/wiki/Chaos_Communication_Congress) brukar
vara ett fysiskt evenemang, men pandemin tvingade den att bli ett virtuellt
evenemang som kallades RC3. Många som brinner för öppen källkod deltar, så
det är inte konstigt att det finns personer som älskar F-Droid och
Android-appar med fri och öppen källkod. År 2019 hade vi [redan en
F-Droid-träff](https://f-droid.org/2020/01/09/f-droid-at-36c3.html) på
kongressen. År 2021 planerade vi en virtuell träff den 30 december 2021 och
[annonserade den på F-Droids
forum](https://forum.f-droid.org/t/f-droid-meetup-at-the-rc3-congress-2021/16337)
samt på Mastodon och Twitter.

Omkring tio personer, främst underhållare av olika appar med öppen källkod,
deltog och pratade i nästan tre timmar. Det fanns förstås utvecklare från
själva F-Droid
([klientappen](https://f-droid.org/packages/org.fdroid.fdroid/),
[paketen](https://gitlab.com/fdroid/fdroiddata) och
[servern](https://gitlab.com/fdroid/fdroidserver)), men också från appar som
[K-9 Mail](https://f-droid.org/packages/com.fsck.k9/),
[AntennaPod](https://f-droid.org/packages/de.danoeh.antennapod/),
[Etar](https://f-droid.org/packages/ws.xsoh.etar/), [Event
Fahrplan](https://f-droid.org/packages/info.metadude.android.rc3.schedule/)
och [Tiny Weather
Forecast](https://f-droid.org/packages/de.kaffeemitkoffein.tinyweatherforecastgermany/).

Bland annat talade vi om följande mindre frågor:

* De flesta appar med öppen källkod utvecklas av frivilliga på deras
  fritid. För att utvecklarna ska kunna arbeta med apputveckling med öppen
  källkod på deltid behöver de en inkomstkälla. Bara en mycket liten andel
  kan leva på donationerna de får. Vi talade om allas erfarenheter av att ta
  emot donationer. Återkommande små donationer är mycket mer till hjälp än
  stora donationer med långa mellanrum, eftersom de gör det lättare att
  planera. Vi diskuterade hur man kan be användare om donationer utan att
  bli påträngande. F-Droid lagrar redan donationslänkar i apparnas metadata
  och visar dem på appens detaljsida i klienten. Problemet är att
  detaljsidan inte längre används aktivt efter nedladdningen. Vi var överens
  om att det vore bra att be om donationer på fliken ”Uppdateringar” i
  F-Droid-klienten. När en app har varit installerad länge skulle klienten
  kunna fråga om du vill donera för att göra apputvecklingen hållbar. Fliken
  har redan förberetts för den här typen av meddelanden, men det behövs
  fortfarande en utvecklare som genomför de sista delarna.
* Många F-Droid-användare kör ganska gamla Android-enheter. En möjlig orsak
  är att de värnar om miljön och inte vill slänga fungerande enheter. För
  att fortsätta stödja gamla Android-versioner måste apputvecklare lägga ned
  en hel del arbete. Ett exempel är att [det är svårt att stödja
  HTTPS-anslutningar på gamla
  Android-versioner](https://f-droid.org/2020/05/29/android-updates-and-tls-connections.html).
  HTTPS-anslutningar berör inte bara webbläsare utan också appar för
  väderprognoser och poddar. Det vore möjligt att låta varje app leverera
  koden som behövs för att ansluta till moderna HTTPS-servrar, men då skulle
  varje app bli ungefär 4 MB större. Det har redan funnits idéer om att låta
  bara en app leverera HTTPS-koden och sedan läsa in den i andra appar. Den
  viktigaste obesvarade frågan var vilken app som skulle vara tillräckligt
  betrodd för att leverera så säkerhetskritisk kod. Vi ansåg att det inte
  var en bra idé att inkludera den i F-Droid-klienten, eftersom appen redan
  är ganska komplex. Både enheter med Google Services och enheter med
  [microG](https://microg.org/) har redan en leverantör för den
  koden. Därför bestämde vi oss för att skriva ett bibliotek med öppen
  källkod som kommunicerar med den systemkomponenten. Biblioteket skulle i
  princip vara en ny implementation av Googles ProviderInstaller med öppen
  källkod och anropa [samma
  system-API:er](https://github.com/microg/GmsCore/blob/cb3592688b098e5a1870006797be665e3b083f3e/play-services-conscrypt-provider-core/src/main/java/com/google/android/gms/common/security/ProviderInstallerImpl.java#L72).
* I sällsynta fall begärs borttagning av appar från F-Droid, till exempel på
  grund av upphovsrättsanspråk. Då är det ofta svårt att kontakta apparnas
  upphovspersoner. Vissa appar använder Git-arkiv utan ärendehanterare och
  vi efterfrågar inte uttryckligen en kontaktadress när en ny app läggs till
  i F-Droids förråd. Vi diskuterade ett eget fält i apparnas metadata för en
  kontaktadress.
* Vissa appar använder många olika byggvarianter. Det är olika versioner av
  samma app som delar större delen av källkoden. F-Droid stöder att man
  anger vilken byggvariant som ska användas vid publicering, men har problem
  med metadata som skärmbilder och appbeskrivningar. Vi diskuterade olika
  sätt att hantera problemet.
* Ett problem som ofta drabbar apputvecklare är att uppdateringar av appar
  på F-Droid tar ganska lång tid. Byggservern måste först kompilera apparnas
  källkod. Sedan signeras apparna manuellt på en dator som inte är ansluten
  till internet. Ett sätt för apputvecklare att hantera detta är att använda
  reproducerbara byggen. Med reproducerbara byggen distribuerar F-Droid
  apparna med den ursprungliga utvecklarens signatur. Då kan användare växla
  mellan F-Droids version och utvecklarens version av en app utan att behöva
  avinstallera och installera om den. Apputvecklare kan sedan publicera
  kritiska uppdateringar på sin webbplats, inifrån appen eller i sitt eget
  F-Droid-förråd, och användarna kan fortfarande uppdatera appen direkt även
  om de ursprungligen installerade den från F-Droid.

Vi hoppas kunna träffas på plats igen nästa år.
