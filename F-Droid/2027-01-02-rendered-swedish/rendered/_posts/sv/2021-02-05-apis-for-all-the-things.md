---
author: eighthave
layout: post
title: 'API:er för allt!'
---

För att F-Droid ska vara trovärdigt måste vi vara öppna. Genom att göra det
lätt för människor att granska alla processer och system vi använder hjälper
vi till att hålla dem säkra. En sak som Debian och andra
GNU/Linux-distributioner har visat under de senaste årtiondena är att
öppenhet bidrar till säker programdistribution. Det säkerställer att apparna
och paketen som publiceras på f-droid.org enbart bygger på källkoden från
uppströmsutvecklarna. Genom att granska deras källkod hjälper vi också
utvecklarna att distribuera sin kod på ett säkert sätt. Dessa granskningar
är också grundläggande för hur F-Droid sätter användarnas intressen främst
vid publicering av programvara. För att nå dessa mål har vi gjort en stor
satsning på att publicera JSON-API:er med viktig information om alla delar
av processen för att publicera betrodd fri programvara som respekterar
användarna.


### Förrådets index

F-Droid bygger på ett signerat index över alla tillgängliga appar och
paket. Det är en JSON-fil, men snarare ett index än ett API eftersom all
information finns i en enda fil. Den är tillgänglig för alla
användningsområden och vissa projekt utnyttjar
den. [fossdroid.com](https://fossdroid.com/) är en alternativ webbvy över
alla appar som finns på _f-droid.org_. Aurora, [F-Droid Classic]({{
site.baseurl }}/packages/eu.bubu1.fdroidclassic/), G-Droid och M-Droid är
alternativa Android-klienter.

Förrådets index finns i en signerad JAR-fil som innehåller
_index-v1.json_. Det bästa sättet är att verifiera JAR-signaturen och sedan
extrahera _index-v1.json_ om signaturen är giltig. Python-biblioteket
_fdroidserver_ tillhandahåller `fdroidserver.download_repo_index()` för att
förenkla detta. Det går också att bara läsa _index-v1.json_ med valfritt
ZIP-bibliotek.

* <https://f-droid.org/repo/index-v1.jar>
* <https://f-droid.org/archive/index-v1.jar>


###  Metadata för appbyggen

Varje app på _f-droid.org_ har en motsvarande
[metadatafil för bygget]({{ site.baseurl }}/docs/Build_Metadata_Reference) i
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata). För att främja mer kreativ återanvändning lagrar vi
våra data i standardformat
på platser som är lätta
att hitta. Hela appsamlingen
finns i [YAML-format]({%
post_url 2019-09-11-yaml-metadata %}). Filen kan nås direkt med app-ID:t
via GitLabs rådataadress
`https://gitlab.com/fdroid/fdroiddata/-/raw/master/metadata/<ApplicationID>.yml`
(till exempel <https://gitlab.com/fdroid/fdroiddata/-/raw/master/metadata/org.fdroid.fdroid.yml>).
Förrådets index och [GitLabs API för förrådsfiler](https://docs.gitlab.com/ee/api/repository_files.html) kan användas för att ta reda på vilka app-ID:n som finns.


### Status för f-droid.orgs byggserver

Byggcykelns fyra huvudsakliga steg är följande: _checkupdates_, _build_,
_update_ och _deploy_. Det finns en JSON-fil med statusinformation för vart
och ett. Den publiceras när steget är klart. Information om steget som körs
just nu publiceras i _running_.

* <https://f-droid.org/repo/status/running.json>
* <https://f-droid.org/repo/status/checkupdates.json>
* <https://f-droid.org/repo/status/build.json>
* <https://f-droid.org/repo/status/update.json>
* <https://f-droid.org/repo/status/deploy.json>

Två exempel på hur dessa JSON-API:er kan användas är webbplatsen [F-Droid
Monitor](https://monitor.f-droid.org/) och appen [F-Droid Build Status]({{
site.baseurl }}/packages/de.storchp.fdroidbuildstatus/).


### Övervakning av speglar och förråd

[_mirror-monitor_](https://gitlab.com/fdroid/mirror-monitor) och
[_repo-monitor_](https://gitlab.com/fdroid/repo-monitor) är automatiserade
jobb som kontrollerar olika statistikuppgifter om speglar av _f-droid.org_
respektive förråd från tredje part. De tillhandahåller var sin stor
JSON-logg med en post för varje gång kontrollerna kördes:

* Status för speglar av _f-droid.org_:
  <https://fdroid.gitlab.io/mirror-monitor/report.json>
* Status för tredjepartsförråd:
  <https://fdroid.gitlab.io/repo-monitor/report.json>


### Reproducerbara byggen

_verification.f-droid.org_ är en tjänst som bygger om de officiella versionerna
från _f-droid.org_ och sedan kontrollerar om de har [byggts reproducerbart
](https://reproducible-builds.org/). För varje kontrollerad APK finns en JSON-fil vars namn följer
mönstret
`<ApplicationId>_<VersionCode>.apk.json`, till exempel
<https://verification.f-droid.org/org.fdroid.fdroid_1010050.apk.json>


### Loggar för binärtransparens

[Binärtransparens](https://wiki.mozilla.org/Security/Binary_Transparency)
innebär att alla utgivna paket bör loggas när de publiceras. Det gör det
möjligt att kontrollera om en viss binärfil producerades av utgivaren eller
kom från någon annanstans, till exempel som ett led i ett
angrepp. _fdroidserver_ har inbyggda verktyg för att hantera en logg för
binärtransparens för indexfilerna som en del av utgivningsprocessen. Den här
funktionen har aktiverats för Guardian Projects förråd:
<https://github.com/guardianproject/binary_transparency_log>

Det finns också en prototyp för att köra en logg för binärtransparens för
_f-droid.org_.
<https://gitlab.com/eighthave/f-droid.org-binary-transparency>

Eftersom Gradle och Googles Android Tools-team inte publicerar någon sådan
lista har F-Droid gjort det. Det grundläggande API:et är en JSON-fil med en
lista över alla webbadresser som enligt loggen har publicerats. För varje
webbadress finns sedan en lista med SHA-256-kontrollsummor som loggprocessen
har registrerat. Även andra filer spåras, beroende på vad utgivaren
tillhandahåller.

* <https://gitlab.com/fdroid/gradle-transparency-log/-/raw/master/checksums.json>
* <https://gitlab.com/fdroid/android-sdk-transparency-log/-/raw/master/checksums.json>


### <tt>issuebot</tt>

[_issuebot_](https://gitlab.com/fdroid/issuebot#json-rest-api) körs för
sammanslagningsförfrågningar om appar och förfrågningar om paketering (RFP)
för att ge granskarna information om appen. Mycket av informationen
publiceras också i JSON-format. Varje rapport består av data från moduler
som körs på en viss app. Det finns två ingångar:

* <https://fdroid.gitlab.io/rfp/issuebot/applicationIds.json>
* <https://fdroid.gitlab.io/rfp/issuebot/sourceUrls.json>


### Mätvärden

[Användningsdata]({% post_url 2019-04-15-privacy-preserving-analytics %})
samlas in från [olika
F-Droid-webbplatser](https://fdroid.gitlab.io/metrics/) och publiceras utan
personuppgifter som kan identifiera individer. Uppgifterna publiceras i en
JSON-fil per vecka, med en JSON-indexfil per webbplats. Här är till exempel
sökmätvärden för en vecka:
<https://fdroid.gitlab.io/metrics/search.f-droid.org/2021-01-18.json>


### Git-statistik

Varje _Git_-förråd har mycket intressanta metadata. Projektet _GitStats_
skapar fina diagram från dessa data. Det är inget regelrätt API, men det är
närbesläktat eftersom det bygger på offentliga projektdata. Förgenererade
sidor för vart och ett av de centrala Git-förråden finns här:
<https://fdroid.gitlab.io/>.
