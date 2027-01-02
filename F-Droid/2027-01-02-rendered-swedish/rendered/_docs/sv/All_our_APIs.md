---
layout: page
title: 'Alla våra API:er'
---


För att F-Droid ska vara tillförlitligt behöver vi vara öppna. Genom att
göra det enkelt för människor att följa alla processer och system vi
använder bidrar vi till att hålla oss säkra. Här är API:erna med viktig
information om publiceringsprocessen.


## Aktiva paket

Det finns ett API för enskilda appar på
`https://f-droid.org/api/v1/packages`. Det kan användas för att fråga efter
information om apparna i huvudförrådet. JSON-API:et listar för närvarande
publicerade och föreslagna versioner. Arkiverade appar och paket är inte
tillgängliga via detta API.

**Obs:** Detta API är endast avsett för att visa information,
till exempel märken. Det är inte avsett för att hämta eller verifiera
appar. För användningsfall som kan innebära säkerhetsrisker rekommenderar vi
att du använder de [signerade indexfilerna](#the-repo-index) och verifierar signaturen
mot den på förhand betrodda signeringsnyckeln för förrådet innan du använder informationen för signering.

Exempel på begäran:

```http
GET https://f-droid.org/api/v1/packages/org.fdroid.fdroid HTTP/1.1
```

Exempel på svar:

```http
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
```

```json
{
  "packageName": "org.fdroid.fdroid",
  "suggestedVersionCode": 1009000,
  "packages": [
    {
      "versionName": "1.10-alpha0",
      "versionCode": 1010000
    },
    {
      "versionName": "1.9",
      "versionCode": 1009000
    }
  ]
}
```

API:et används redan av projektet <tt>shields.io</tt> för att visa F-Droid-märken, [som detta](https://img.shields.io/f-droid/v/org.fdroid.fdroid).


### Förrådsindexet

F-Droid är uppbyggt kring ett signerat index över alla tillgängliga appar
och paket. Det är en JSON-fil, men fungerar mer som ett index än ett API
eftersom all information distribueras via en enda fil.

* <https://f-droid.org/repo/index-v2.json>
* <https://f-droid.org/repo/index-v1.json>
* <https://f-droid.org/archive/index-v2.json>
* <https://f-droid.org/archive/index-v1.json>

Från och med index-v2 finns stöd för filer som bara innehåller ändringarna,
så kallade diff-filer. Det finns också en separat ingångspunkt som är
signerad med en JAR-signatur och en GPG-signatur och listar tillgängliga
index- och diff-filer.

* <https://f-droid.org/repo/entry.jar>
* <https://f-droid.org/repo/entry.json>
* <https://f-droid.org/repo/entry.json.asc>

Indexformatet för v1-förråd tillhandahålls som en signerad JAR-fil som
innehåller _index-v1.json_. Bäst är att först verifiera JAR-signaturen och
sedan extrahera _index-v1.json_ om verifieringen lyckas. Python-biblioteket
*fdroidserver* tillhandahåller `fdroidserver.download_repo_index()` för att
förenkla detta.

* <https://f-droid.org/repo/index-v1.jar>
* <https://f-droid.org/archive/index-v1.jar>

Det finns också GPG-signaturer för att verifiera JSON-filerna:

* <https://f-droid.org/repo/index-v2.json.asc>
* <https://f-droid.org/repo/index-v1.json.asc>
* <https://f-droid.org/archive/index-v2.json.asc>
* <https://f-droid.org/archive/index-v1.json.asc>

### Signerindex

Det finns en enkel indexfil som listar SHA-256-fingeravtrycket för varje [signerare](https://source.android.com/docs/security/features/apksigning/v2#apk-signature-scheme-v2-block) som <tt>f-droid.org</tt> använder för att signera varje paket. Den är den auktoritativa källan för att avgöra vem som är den officiella <tt>f-droid.org</tt>-signeraren för en viss APK. Kontrollera signerindexet för att avgöra om en viss APK är signerad av <tt>f-droid.org</tt>:

<https://f-droid.org/repo/signer-index.json>

Det signeras också genom signaturerna på _entry.json_ eller direkt med
[JAR](https://f-droid.org/repo/signer-index.jar)- och
[GPG](https://f-droid.org/repo/signer-index.json.asc)-signaturer.


### API för appsökning

Vi har ett grundläggande webb-API för fulltextsökning i
_f-droid.org_-förrådet.

* <https://search.f-droid.org/api/search_apps?q=f-droid>


### Apparnas byggmetadata

Varje app på _f-droid.org_ har en motsvarande
[fil med byggmetadata]({{ site.baseurl }}/docs/Build_Metadata_Reference) i
[_fdroiddata_](https://gitlab.com/fdroid/fdroiddata). 
För att uppmuntra
kreativ återanvändning lagrar vi våra data i standardformat på platser som är lätta att hitta. 
Hela appsamlingen finns i [YAML-format]({%
post_url 2019-09-11-yaml-metadata %}). Filen kan nås direkt
via appens ID med GitLabs rådataadress
`https://gitlab.com/fdroid/fdroiddata/-/raw/master/metadata/<ApplicationID>.yml`
(t.ex. <https://gitlab.com/fdroid/fdroiddata/-/raw/master/metadata/org.fdroid.fdroid.yml>).
Förrådsindexet och [GitLabs API för förrådsfiler](https://docs.gitlab.com/ee/api/repository_files.html) kan användas för att fråga
vilka app-ID:n som finns. Filerna är också tillgängliga via
spegeln på GitHub,
t.ex. <https://raw.githubusercontent.com/f-droid/fdroiddata/master/metadata/org.fdroid.fdroid.yml>


### Byggserverns status för f-droid.org

Byggcykelns fyra huvudsteg är följande: _checkupdates_, _build_, _update_
och _deploy_. Det finns en JSON-fil med statusinformation för vart och
ett. Den publiceras när steget är klart. Det steg som körs för tillfället
anges i _running_.

* <https://f-droid.org/repo/status/running.json>
* <https://f-droid.org/repo/status/build.json>
* <https://f-droid.org/repo/status/update.json>
* <https://f-droid.org/repo/status/deploy.json>

Två exempel på hur dessa JSON-API:er kan användas är webbplatsen [F-Droid
Monitor](https://monitor.f-droid.org/) och appen [F-Droid Build Status]({{
site.baseurl }}/packages/de.storchp.fdroidbuildstatus/).


### Övervakning av speglar och förråd

[_mirror-monitor_](https://gitlab.com/fdroid/mirror-monitor) och
[_repo-monitor_](https://gitlab.com/fdroid/repo-monitor) är automatiserade
jobb som kontrollerar olika mätvärden för _f-droid.org_:s speglar respektive
tredjepartsförråd. Båda tillhandahåller en enda stor JSON-logg över alla
tillfällen då kontrollerna kördes:

* Status för _f-droid.org_:s speglar:
  <https://fdroid.gitlab.io/mirror-monitor/report.json>
* Status för tredjepartsförråd:
  <https://fdroid.gitlab.io/repo-monitor/report.json>

Listan över officiella speglar finns i varje indexfil. Den är också direkt
tillgänglig via en rådataadress på GitLab:
<https://gitlab.com/fdroid/fdroiddata/-/raw/master/config/mirrors.yml>


### Reproducerbara byggen

_verification.f-droid.org_ bygger om de officiella utgåvorna från
_f-droid.org_ och kontrollerar sedan om de [byggdes
reproducerbart](https://reproducible-builds.org/). Det finns en ingångspunkt
för varje paket utifrån paketnamnet:
<https://verification.f-droid.org/org.fdroid.fdroid.json>

Sedan finns en JSON-fil per kontrollerad APK, där filnamnet
följer mönstret `<ApplicationId>_<VersionCode>.apk.json`, till exempel:
<https://verification.f-droid.org/org.fdroid.fdroid_1010050.apk.json>

Det finns också en lista över alla APK-filer som har verifierats:
<https://verification.f-droid.org/verified.json>


### Loggar för binär transparens

[Binär transparens](https://wiki.mozilla.org/Security/Binary_Transparency)
innebär att alla utgivna paket bör loggas när de publiceras. Det ger ett
sätt att kontrollera om en viss binärfil framställdes av utgivaren eller kom
från någon annanstans, exempelvis från ett angrepp. _fdroidserver_ har
inbyggda verktyg för att hantera en logg för binär transparens för
indexfilerna som en del av utgivningsprocessen. Detta har aktiverats på
_f-droid.org_: <https://gitlab.com/fdroid/f-droid.org-transparency-log>

Eftersom Gradle och Googles Android Tools-team inte publicerar en sådan har
F-Droid gjort det. Det grundläggande API:et är en JSON-fil med en lista över
alla adresser som man vet har publicerats. Varje adress innehåller sedan en
lista över SHA-256-kontrollsummor som loggprocessen har sett. Även andra
filer spåras, beroende på vad utgivaren tillhandahåller.

* <https://gitlab.com/fdroid/gradle-transparency-log/-/raw/master/checksums.json>
* <https://gitlab.com/fdroid/android-sdk-transparency-log/-/raw/master/checksums.json>


### <tt>issuebot</tt>

[_issuebot_](https://gitlab.com/fdroid/issuebot#json-rest-api) körs för
sammanslagningsbegäranden för appar och begäranden om paketering (RFP) för
att ge granskarna information om appen. Mycket av informationen publiceras
också i JSON-format. Varje rapport består av data från moduler som körs för
en viss app. Det finns två ingångspunkter:

* <https://fdroid.gitlab.io/rfp/issuebot/applicationIds.json>
* <https://fdroid.gitlab.io/rfp/issuebot/sourceUrls.json>


### Mätvärden

[Användningsdata]({% post_url 2019-04-15-privacy-preserving-analytics %})
samlas in från [olika
F-Droid-webbplatser](https://fdroid.gitlab.io/metrics/) och publiceras utan
personidentifierande information (PII). De publiceras i en JSON-fil per
vecka, med en JSON-indexfil per webbplats. Här är till exempel en veckas
mätvärden för sökning:
<https://fdroid.gitlab.io/metrics/search.f-droid.org/2021-01-18.json>

Det rör sig egentligen inte om ett API, men vissa speglar tillhandahåller en
del mätvärden:

* <https://ftp.fau.de/cgi-bin/show-ftp-stats.cgi>
* <https://mirror.level66.services/>

Det är viktigt att förstå vad dessa data representerar innan man försöker ta
fram mätvärden ur dem. F-Droid spårar inte användare, så det går för
närvarande inte att ange exakt hur många som använder det. Det går att göra
uppskattningar och hitta vissa trender i data. Om du matar in dessa data i
vanliga system för webbanalys får du fina bilder, men resultaten kommer att
ligga långt från sanningen. Mycket av informationen saknas av
integritetsskäl, och resten är ganska ojämn.

### Git-statistik

Varje _git_-förråd har mycket intressanta metadata. Projektet _GitStats_
skapar diagram utifrån dessa data. Det är inte riktigt ett API, men hör ihop
med det eftersom det använder offentliga projektdata. Färdiggenererade sidor
för vart och ett av de centrala git-förråden finns här:
<https://fdroid.gitlab.io/>.
