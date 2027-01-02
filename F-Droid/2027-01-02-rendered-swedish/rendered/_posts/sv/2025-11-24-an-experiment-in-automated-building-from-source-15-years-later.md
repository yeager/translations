---
author: eighthave
layout: post
title: 'Ett experiment med automatiserade byggen från källkod, 15 år senare'
---

För 15 år sedan, just den här månaden, startade
[@CiaranG](https://gitlab.com/CiaranG) ”[ett experiment med automatiserade
byggen från
källkod](https://gitlab.com/fdroid/fdroidserver/-/commit/25057c119e4070771a995a375b6ccc0ad311884b)”.
Så började F-Droid automatisera byggena av alla våra appar från
källkod. Tidigare byggdes apparna antingen manuellt eller så hämtades
binärfilerna från betrodda utvecklare som Mozilla. Automatiseringen av
byggprocessen var ett viktigt tidigt steg som gav F-Droid en ledande roll
inom tillförlitlig datoranvändning. Sedan dess har vi börjat kräva att appar
byggs från källkod på våra servrar. Nu bygger vi så långt det går appar från
källkod och har utökat arbetet med antifunktioner, appgranskningar,
[integritetskontroller](https://f-droid.org/2017/12/14/new-collaborations-on-exposing-tracking.html),
reproducerbara byggen och mer.

Att bygga från källkod är förvisso inte det enklaste sättet att distribuera
programvara, men det är [det bästa
sättet](https://wiki.debian.org/UpstreamGuide#Why_get_your_software_into_Debian.3F).
Automatisering är avgörande för att göra det genomförbart. Utvecklarna
bygger redan APK-paketet lokalt som en del av utvecklingen, och enklast vore
det för dem att ladda upp APK-filen direkt till F-Droid. För att få alla
fördelar med fri programvara behöver APK-filerna byggas på våra servrar. Så
långt som möjligt låter vi datorer utföra de extra stegen. Genom att
integrera direkt med Git-arkivet för källkoden går det att automatisera
mycket. Under 15 år har vår automatisering gradvis utvecklats till att bygga
över 5 000 appar från källkod och hantera en mängd egenheter och
specialfall. Det har också gjort koden ganska svårhanterlig, eftersom den
till stor del har vuxit fram efter hand som F-Droid har utvidgats.

Därför har vi infört en ny struktur och börjat med att bygga om kommandot
`fdroid build`, som sköter byggdelen av publiceringscykeln. `fdroid build`
startar den virtuella maskinen för bygget, hämtar källkod, kör skripten som
bygger paketet, kontrollerar resultaten och hämtar det osignerade paketet så
att det kan läggas i publiceringskön. Huvudmålet är att skapa
funktionsmoduler som enkelt kan återanvändas. Internt kallas de
[underkommandon](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1709),
eftersom de är underkommandon till `fdroid`, till exempel `fdroid
fetch_repo` och `fdroid execute_sudo`.

Mycket av koden har omarbetats för att bli modulär, testbar och
begriplig. Den nya arkitekturen skiljer byggautomatiseringen från enskilda
virtualiserings- och containerplattformar. Vi började med en stor mängd
sammantrasslad, 15 år gammal kod som troget hade fortsatt att bygga appar
från källkod. Nu har vi delat upp allt i logiska moduler som är avsedda att
anslutas till virtualiserings- och automationsmiljöer som Buildbot, GitLab
CI, Podman och Vagrant. Om du tidigare tittat på den gamla byggkoden och
blivit avskräckt 😱 vill jag bjuda in dig att ta en [ny
titt](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/?state=merged&milestone_title=buildbot).

Dessa underkommandon är avsedda att anslutas till automatiserade byggen och
köras i skriptmiljöer. De är inte avsedda för interaktiv användning. Även om
de ibland kan vara användbara interaktivt kan det vara farligt att köra
vissa av dem på det sättet, eftersom de förutsätter en tillfällig miljö,
till exempel en container. De ändrar den lokala miljön eller kör till och
med kommandon som root. Därför listas de inte i hjälpen eller på andra
ställen där kommandon avsedda för människor listas.

De nya underkommandona fungerar mellan ett externt och ett internt API:

* Det externa API:et är en uppsättning underkommandon som används i ett
  bygghanteringssystem som Buildbot eller GitLab CI.
* Det interna API:et används för att implementera alternativa metoder för
  att köra byggen i containrar. För närvarande stöds Vagrant, vår äldre
  lösning, och Podman.

Ett viktigt nytt begrepp har införts. Varje underkommando för automatisering
arbetar bara med ett enda bygge åt gången. Det håller koden enkel och gör
det lätt att integrera den med bygghanteringssystem, som i regel har
liknande förutsättningar. Vart och ett av de nya underkommandona kräver
exakt ett par bestående av ett app-ID och en versionskod, till exempel
`org.fdroid.fdroid:1023051`. Det är den globalt unika identifieraren för ett
visst bygge och bygger på app-ID:t, den globalt unika identifieraren för en
Android-app.

Vi håller fortfarande på att avgöra exakt hur finfördelade modulerna ska
vara. Ett fall som verkar tydligt är att varje
[byggsteg](https://f-droid.org/docs/Build_Metadata_Reference/#Builds) kan
köras som ett eget underkommando. Till exempel kör `fdroid execute_sudo` det
som anges i byggfältet `sudo:`. När utformningen har satt sig dokumenteras
underkommandona i vår ordinarie dokumentation. Det finns redan många
anteckningar på
[utvecklingswikisidan](https://gitlab.com/fdroid/wiki/-/wikis/Internal/Buildbot)
för den som vill fördjupa sig.

Buildbot ger oss också ett beprövat system för att schemalägga olika jobb
parallellt över många virtuella maskiner, containrar och fysiska
datorer. Efter [sex
månader](https://f-droid.org/2025/05/21/making-reproducible-builds-visible.html#rewriting-the-buildserver)
med Buildbot har det visat sig vara ett stabilt system för
bygghantering. <https://verification.f-droid.org> kör denna automationsmiljö
på Podman. I produktionen behöll vi Vagrant eftersom det har fungerat
stabilt sedan 2012. Vagrants utvecklare [rör sig bort från fri
programvara](https://lists.debian.org/debian-release/2025/06/msg00484.html),
så vi behöver vara beredda att byta till något annat. Nu kan vi enkelt
stödja både virtuella maskiner och containrar, och det finns ett tydligt API
för integration med andra system. Vi har diskuterat _debvm_ och Docker som
ytterligare alternativ. Vilket system skulle du vilja bidra med stöd för? Vi
börjar med fyra parallella jobb på <https://verification.f-droid.org> och
planerar tre på produktionsvärden för _buildserver_.

Det här är nu grunden för det fortsatta arbetet. Jag hoppas att den här
arkitekturen kan ligga till grund för att dela upp hela processen bakom
f-droid.org i separata delar. Nästa del är `fdroid update`, som indexerar
alla appar, hittar lokaliserade butiksposter och bilder, kontrollerar
signaturer, tillämpar automatiserade inkluderingsregler och mer. Vi har
redan två prototyper på gång,
[`extract_icons`](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/972)
och
[`fetch_metadata`](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1442).
De kommande 15 åren med automatiserade byggen ser mycket ljusare ut!

_(Det här arbetet fick stöd av
[NLnet](https://nlnet.nl/project/Reproducible-F-Droid/) och era
donationer. Besök gärna [donationssidan](https://f-droid.org/donate/) och
bidra med det du kan så att F-Droid kan fortsätta arbetet.)_

