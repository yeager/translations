---
author: linsui
layout: post
title: 'Maven Central är inte så fritt som det ser ut'
---

F-Droid är alltid fast beslutet att distribuera fria Android-appar med öppen
källkod. Att bygga fri programvara från källkod för Android innebär andra
utmaningar än för GNU/Linux-distributioner som Debian. Android-appar
korskompileras: de byggs inte på samma operativsystem som de körs
på. Dessutom har Android bara en mycket begränsad uppsättning bibliotek
inbyggda. Liksom i Javas ekosystem förväntas appar hämta binärfiler för
bibliotek från Maven-förråd och bygga in dem i appen. För att säkerställa
att appen bara byggs med fria beroenden utvecklar vi ett skanningssystem i
_fdroidserver_ som begränsar varifrån beroenden får hämtas och hittar
problematiska beroenden.

F-Droid förbjuder okända Maven-förråd och litar bara på några välkända
sådana sedan
[2015](https://gitlab.com/fdroid/fdroidserver/-/commit/21117b77d228458b4d3b003c4af19a2ac236b784).
Sedan dess har
[några](https://gitlab.com/fdroid/fdroidserver/-/commit/d17da074e92e59bd543c362aff1bde3f087a0220)
[fler](https://gitlab.com/fdroid/fdroidserver/-/commit/a92f9a3a4c26e6b0b66f711891d342813d58cf48)
[förråd](https://gitlab.com/fdroid/fdroidserver/-/commit/1ff4f63de348ccca80dc3e773fcd2da58ffd07b2)
[lagts](https://gitlab.com/fdroid/fdroidserver/-/commit/c87cdb91db3e731384d67045563d056b03858728)
[till](https://gitlab.com/fdroid/fdroidserver/-/commit/c056b95fd5db81484d9e2b21d71975b12ffa9ac3)
[listan](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/102). För
närvarande litar vi på åtta Maven-förråd:

 * Maven Central
 * Google Maven-förråd
 * JCenter
 * OSS Sonatype
 * OSS JFrog
 * JitPack.io
 * Clojars
 * CommonsWare
 * Gradles insticksmodulsförråd

År 2020
[förbjöds](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/325) JAR-
och AAR-filer som bäddats in i källkoden, och dessa betrodda förråd blev den
sista svaga länken. Vi förlitar oss på att de bara tillhandahåller fria
bibliotek med öppen källkod. Det finns dock inga garantier för att något av
förråden gör det, och de har varit en stor källa till ofria bibliotek som
slunkit in i APK-filerna.

Maven Central är [”den största samlingen av Java och andra komponenter med
öppen
källkod”](https://central.sonatype.org/pages/about/#what-is-the-central-repository)
och en förvald källa för bibliotek i Maven och Gradle [”Serving Open Source
Components Since 2002”](https://central.sonatype.org/). De allra flesta
bibliotek som används i Android-appar, utöver Googles egna, hämtas från
Maven Central. Det är ett av de mest etablerade och välkända
Maven-förråden. Maven Central har strikta krav på att
[källkoden](https://central.sonatype.org/publish/requirements/#supply-javadoc-and-sources)
och [informationen om
versionshanteringssystemet](https://central.sonatype.org/publish/requirements/#scm-information)
ska tillhandahållas och att [licensen ska
anges](https://central.sonatype.org/publish/requirements/#license-information).
Det kräver också att grupp-ID:t motsvarar ägarens domän och att filerna
signeras. Dessutom [stöder Maven Central reproducerbara
byggen](https://Maven.apache.org/guides/mini/guide-reproducible-builds.html)
på ett föredömligt sätt, vilket hjälper mycket när man vill säkerställa att
appar är helt fri programvara.

Allt låter för bra för att vara sant. Tyvärr är det också det. Trots att de
beskriver Maven Central som [”OSS Repository
Hosting”](https://central.sonatype.org/publish/publish-guide/#introduction)
kräver de inte att biblioteken som lagras där är fri programvara med öppen
källkod. Ibland upptäcker vi att
[ett](https://gitlab.com/fdroid/fdroidserver/-/issues/628)
[ofritt](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/680)
[bibliotek](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/542) har
dragits tillbaka från Maven Central, och då måste vi inaktivera många
berörda versioner av publicerade appar.

Går det att lita på dessa bibliotek med öppen källkod på Maven Central? Nej,
egentligen inte. Vissa bibliotek är märkta med en fri licens med öppen
källkod men deras källkods-JAR-filer är tomma. Värre är att de till och med
uppmuntrar till att [ladda upp en tom platshållarfil i JAR-format för
källkoden för att uppfylla
kraven](https://central.sonatype.org/faq/closed-source/), vilket gör kraven
helt meningslösa. Den angivna licensinformationen kan [helt
enkelt](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1147)
[vara](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1150)
[felaktig](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1130),
och informationen om versionshanteringssystemet kan bara [peka på en
godtycklig
länk](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1130) eller
[ett förråd med enbart binära
JAR-filer](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1147).
Ett annat vanligt fall är att själva biblioteket har ”öppen källkod” men är
beroende av andra
[proprietära](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/712)
[bibliotek](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1150).

Även andra betrodda Maven-förråd har problem. Googles förråd innehåller
förstås många proprietära bibliotek, och biblioteken med öppen källkod kan
[bero på](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1011)
dessa proprietära bibliotek. Förråden OSS Sonatype och JCenter synkroniseras
med Maven Central och innehåller några extra bibliotek. JitPack.io lagrar
det som byggs från GitHub utan att [kontrollera
licensen](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1091)
eller ens om det finns någon binärfil i förrådet, och än mindre kontrollera
beroendena. Clojars och Gradles insticksmodulsförråd har inte heller något
licenskrav. Java-paketen från Debian och förrådet CommonsWare är rätt bra
men används knappt.

Med våra begränsade resurser och det rådande läget kan det här bli en ändlös kamp. Men vi får fler verktyg. Tack vare vår binärskanner har vi [hittat](https://gitlab.com/fdroid/fdroidserver/-/issues/1004) många bibliotek i dessa Maven-förråd som är beroende av ofria komponenter, varav de flesta kommer från Maven Central. I framtiden kanske vi kan skanna beroendekartan för att hitta dem före bygget. Det hjälper dock inte att hitta bibliotek med ofria licenser. De ofria biblioteken på vår blockeringslista har främst hittats av en slump och genom erfarenhet. Vi [arbetar nu med](https://gitlab.com/groups/fdroid/-/milestones/10#tab-issues) tillförlitligare metoder för framtiden.
