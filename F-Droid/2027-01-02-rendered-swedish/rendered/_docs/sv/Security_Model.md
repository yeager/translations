---
layout: page
title: Säkerhetsmodell
---

* Ta inte bort den här raden (den visas inte)
{:toc}

Säkerhetsarkitekturen bygger på att integrera beprövade modeller från [Debian](https://wiki.debian.org/SecureApt) och [The Update Framework](https://github.com/theupdateframework/specification/blob/master/tuf-spec.md) med det som Android redan tillhandahåller. F-Droids arbetssätt är
starkt inspirerat av den etablerade säkerhetsmodellen hos välrenommerade GNU/Linux-distributioner som Debian, Fedora och Ubuntu. Stor vikt läggs vid öppenhet
och att göra allt offentligt tillgängligt. När vi publicerar binärfiler inkluderar vi källkodsarkiv och byggloggar. De arkiveras så länge
som möjligt för granskning i efterhand. Allt detta speglas också på många platser på internet av många olika aktörer.

* Ett förråd definieras framför allt av sin unika signeringsnyckel
* [HTTPS-anslutningar som
  standard](https://gitlab.com/fdroid/fdroidclient/blob/v0.100.1/app/src/main/res/values/default_repo.xml#L11)
* Servern fungerar bara över HTTPS, [HTTP](http://f-droid.org) omdirigeras
* [Android
  kräver](https://developer.android.com/studio/publish/app-signing.html#considerations)
  att alla appar har en giltig signatur som täcker hela APK-filens innehåll
* [Android verifierar
  uppdateringar](https://developer.android.com/studio/publish/app-signing.html#considerations)
  utifrån den installerade appens signatur
* [filintegriteten](https://gitlab.com/fdroid/fdroidclient/blob/v0.101-alpha2/app/src/main/java/org/fdroid/fdroid/installer/ApkCache.java#L57)
  skyddas av [signerade
  metadata](https://gitlab.com/fdroid/fdroidclient/blob/v0.101-alpha2/app/src/main/java/org/fdroid/fdroid/RepoUpdater.java#L212)
* Från och med
  [_index-v2_](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1092)
  verifieras filer från förrådet med SHA-256, inklusive ikoner och
  skärmbilder.
* _index-v2_ använder alla algoritmer som stöds av
  [_apksigner_](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1134)
  och
  [_android-23_](https://developer.android.com/reference/java/security/Signature)
  och senare. Det förlitar sig på att OpenJDK och Google underhåller de för
  närvarande giltiga signeringsalgoritmerna. När _index-v2_ lanserades var
  signaturalgoritmen `SHA256withRSA` och kontrollsummealgoritmen
  `SHA-256`. _index-v1_ signeras med `SHA1withRSA`. När detta skrevs ansågs
  SHA1 fortfarande stå emot [andra
  preimage-attacker](https://crypto.stackexchange.com/a/48291), vilket är
  det relevanta för indexets JAR-filer.
* Signering i produktion hanteras av [reproducerbara
  byggen](https://tests.reproducible-builds.org/debian/rb-pkg/unstable/amd64/android-platform-tools-apksig.html)
  av _apksigner_ från Debian.
* Signerade metadata innehåller hashvärden för
  [appen](https://gitlab.com/fdroid/fdroidserver/blob/0.6.0/fdroidserver/update.py#L460)
  och dess
  [signeringsnyckel](https://gitlab.com/fdroid/fdroidserver/blob/0.6.0/fdroidserver/update.py#L558)
* [Signerade metadata genereras på en separat
  dator](https://gitlab.com/fdroid/fdroidserver/blob/0.6.0/fdroidserver/update.py#L989),
  som för f-droid.org och guardianproject.info är helt frånkopplad
* [Den publika nyckeln för att verifiera metadatasignaturer finns inbyggd i
  F-Droid-klienten](https://gitlab.com/fdroid/fdroidclient/blob/v0.100.1/app/src/main/res/values/default_repo.xml#L13)
* Signerade metadata innehåller
  [tidsstämpel](https://gitlab.com/fdroid/fdroidclient/commit/02b2090e530ab5d22b522d978728f34bb332b390)
  och
  [utgångstid](https://gitlab.com/fdroid/fdroidserver/blob/0.6.0/fdroidserver/update.py#L775)
* enkelt Tor-stöd via Inställningar
* [klientkontroll av HTTP
  ETag-cachen](https://gitlab.com/fdroid/fdroidclient/issues/562) så att
  ETag inte kan missbrukas för att spåra användare
* listan över officiella speglar ingår i signerade metadata, och klienten
  [väljer speglar](https://gitlab.com/fdroid/fdroidclient/issues/35) efter
  tillgänglighet och aktualitet utifrån lokala kriterier, exempelvis om Tor
  används
* Klienten
  [kräver](https://gitlab.com/fdroid/fdroidclient/-/merge_requests/1577) att
  [transparens för
  TLS-certifikat](https://developer.android.com/privacy-and-security/security-config#CertificateTransparencySummary)
  är aktiverad för f-droid.org och andra domäner som ofta används av förråd
  och speglar.

Det nuvarande systemet är redan en stabil grund, men flera förbättringar
vore rimliga att genomföra:

* bättre hantering av indexets utgångstid, även kallad ”max age”
* [fastnålat TLS-certifikat inbyggt i
  klientappen](https://gitlab.com/fdroid/fdroidclient/commit/0429b3f7dd4a6037fa11df64bfdd176ea378e6bf)

För att försvara sig mot en angripare som har appförrådets signeringsnycklar
behövs en tillförlitlig informationskälla att jämföra med. Reproducerbara
byggen innebär att alla med samma källkod kan skapa exakt samma
binärfil. Tillsammans med ett granskningssystem gör det lätt att upptäcka
skadlig kod som lagts in under byggprocessen i stället för i källkoden, som
i fallet XCodeGhost. Reproducerbara byggen gör det också möjligt för alla
byggen av en utgåvas binärfil att få exakt samma hashvärde. Då kan varje
appförråd bygga appar enbart från källkod och hämta verifieringsdata från
andra förråd som bygger samma app. Det har blivit så billigt att bygga
programvara från källkod att många företag, exempelvis gitlab.com och Travis
CI, erbjuder kostnadsfria automatiserade byggtjänster i molnet. Eftersom
hela F-Droids verktygsuppsättning är fri programvara och utformad för att
vara enkel att konfigurera är tröskeln för automatisk granskning
låg. Personer i olika delar av världen med olika riskprofiler kan driva
[verifieringsservrar](../Verification_Server) för att ge mer tillförlitlig
information.

Säkerhetsmodellen för [konfigurationen av
byggservern](../Build_Server_Setup) och
[signeringsprocessen](../Signing_Process) dokumenteras separat.


## Appsignering

* Appar kan distribueras med [utvecklarens egna](../Reproducible_Builds)
  signaturer när byggena är helt reproducerbara.
* Som standard skapar och hanterar ”publish”-servern en signeringsnyckel för
  varje enskild app. Nycklarna delas bara mellan appar om det uttryckligen
  konfigurerats med mekanismen
  [_keyaliases_](https://gitlab.com/fdroid/fdroidserver/-/blob/886394c9a4909/examples/config.yml#L156)
  i _config.yml_.
* Alla appar signeras med [nyckeln som avsatts för
  appen](https://gitlab.com/fdroid/fdroidserver/-/blob/2.1.2/fdroidserver/publish.py#L420),
  såvida inte originalutvecklaren
  [uttryckligen](https://gitlab.com/fdroid/fdroiddata/-/merge_requests/10240)
  begär att flera appar signeras med samma nyckel och underhållarna av
  _fdroiddata_ godkänner det.
* För _f-droid.org_ sker all signering av appar på en särskild dator som är
  helt nätverksisolerad och frånkopplad.
* När reproducerbara byggen har uppnåtts kan utvecklarens egna signaturer
  när som helst läggas till för apparna på _f-droid.org_. Utgåvor signerade
  med _f-droid.org_-nyckeln fortsätter också att distribueras.
* I den officiella F-Droid-klienten används utvecklarens egen signatur som
  standard vid nyinstallationer.
* Vi uppmuntrar apputvecklare och underhållare att överväga ett särskilt
  app-ID för publicering på _f-droid.org_ för att undvika konflikter med
  andra versioner. Ett vanligt sätt är att lägga till `.fdroid` i slutet av
  app-ID:t via en byggvariant i Gradle.


## Första installationen

De flesta F-Droid-användare hämtar APK-filen från _f-droid.org_ och
installerar den. Det är en möjlig angreppsväg som inbyggda appbutiker inte
har. Därför vidtar vi många extra säkerhetsåtgärder för att göra den så svår
att utnyttja som möjligt.

* Ingår i
  [HSTS-förladdningslistan](https://hstspreload.org/?domain=f-droid.org), så
  större webbläsare använder bara HTTPS för alla anslutningar till
  _f-droid.org_
* En
  [stark](https://observatory.mozilla.org/analyze/f-droid.org#third-party)
  TLS/HTTPS-konfiguration
* DNSSEC-signaturer på posterna för vårt
  [domännamn](https://dnssec-analyzer.verisignlabs.com/f-droid.org)
* [Policy](https://www.ssllabs.com/ssltest/analyze.html?d=f%2ddroid.org) för
  DNS Certification Authority Authorization (CAA)
* En [stark](https://observatory.mozilla.org/analyze/f-droid.org) HTTP
  Content Security Policy
* [PGP-signatur]({{ site.fdroid_apk_download_url }}.asc) för
  [nedladdningslänken]({{ site.fdroid_apk_download_url }}) vid första
  installationen
* Automatiserad
  [regelbunden](https://gitlab.com/fdroid/fdroid-website/-/jobs/47503948)
  och [slumpmässig](https://verification.f-droid.org/check-fdroid-apk)
  [granskning](https://gitlab.com/fdroid/fdroidserver/blob/dfbe114af3c4cef15ce3aa5e979d9f4684f2acbc/tests/check-fdroid-apk)
  av att [F-Droid.apk]({{ site.fdroid_apk_download_url }}) inte har
  manipulerats
* F-Droid Limited kontrollerar många domäner som skulle kunna användas för
  nätfiske, exempelvis
  [fdroid.org](https://whois.icann.org/lookup?name=fdroid.org),
  [f-droid.com](https://whois.icann.org/lookup?name=f-droid.com) och
  [f-dro1d.org](https://whois.icann.org/lookup?name=f-dro1d.org). Vi tar
  gärna emot fler donationer av sådana domäner!
* Webbplatsen [genereras statiskt](https://gitlab.com/fdroid/fdroid-website)
  för att kraftigt minska angreppsytan
* Webbplatsen fungerar fullt ut när JavaScript är avstängt i webbläsaren,
  vilket undanröjer möjligheten till XSS-angrepp


## F-Droid som inbyggd appbutik

När F-Droid är inbyggt i Android, antingen som del av ROM:en eller genom
installation av en [OTA-uppdatering]({{ site.baseurl
}}/packages/org.fdroid.fdroid.privileged.ota/), behöver ”Okända källor” inte
längre vara aktiverat för att det ska fungera. Det är vårt föredragna sätt
att använda F-Droid och vi strävar efter att göra det så enkelt som
möjligt. Att installera OTA-paketet för F-Droids [Privileged
Extension](https://gitlab.com/fdroid/privileged-extension/#how-do-i-install-it-on-my-device)
har samma eller lägre riskprofil som att installera det vanliga
”gapps”-paketet som många installerar på anpassade ROM:ar. Den här
distributionsmetoden ökar därför inte dessa användares riskprofil.

F-Droid gör det också så enkelt som möjligt att [bygga in
det](https://gitlab.com/fdroid/privileged-extension/#how-do-i-build-it-into-my-rom)
i ROM-projekt. Det ingår redan i [CalyxOS](https://calyxos.org/),
[Replicant](https://www.replicant.us/), [LineageOS for
microG](https://lineage.microg.org/) och [Fairphone
Open](https://code.fairphone.com/projects/fp-osos/).


## Skydd mot skadliga data från bidragsgivare

Appbeskrivningarna skickas in av alla slags personer och kan också hämtas
från appens källkodsförråd. Dessa uppgifter skickas i slutändan till
Android-klienten eller användarens webbläsare via _f-droid.org_.

* Android-klienten kör aldrig CSS, JavaScript eller farliga HTML-taggar
  eftersom den visar HTML med
  [`android.text.Html.fromHtml()`](https://gitlab.com/fdroid/fdroidclient/blob/1.3.1/app/src/main/java/org/fdroid/fdroid/views/AppDetailsRecyclerViewAdapter.java#L441)
  och bildinläsning avstängd
* Webbplatsen _f-droid.org_ skyddar mot skadlig kod och injicering av CSS,
  HTML eller JavaScript med en [strikt HTTP Content Security
  Policy](https://observatory.mozilla.org/analyze/f-droid.org).
* Repomaker filtrerar texterna genom Mozillas
  [_bleach_](https://github.com/mozilla/bleach) och har en bra [HTTP Content
  Security
  Policy](https://observatory.mozilla.org/analyze.html?host=repomaker.grobox.de).


## HTTPS/TLS-konfiguration

F-Droid har länge stött alla Android-enheter som fortfarande används, vilket innebär att vi behåller kompatibiliteten så länge som möjligt. Därför stöds äldre TLS-konfigurationer så länge det inte utsätter användare med aktuella Android-versioner för risker. Det är därför vi har TLSv1.0 och TLSv1.1 aktiverade på våra webbplatser. Vi anser att det inte medför någon extra risk för personer som håller programvaran uppdaterad. En enhet med Android 1.6 bör kunna installera en äldre F-Droid-version och få en fungerande appbutik.

Vissa säkerhetsskannrar markerar den här webbplatsen eftersom TLSv1.1 och
TLSv1.0 fortfarande stöds. Viktigare är att webbplatsen stöder TLSv1.3 och
TLSv1.2, som båda skyddar mot nedgradering. Dessutom
[stänger](https://blog.mozilla.org/security/2018/10/15/removing-old-versions-of-tls/)
de senaste webbläsarna och F-Droid-klienterna [helt
av](https://webkit.org/blog/8462/deprecation-of-legacy-tls-1-0-and-1-1-versions/)
[TLSv1.1](https://blogs.windows.com/msedgedev/2018/10/15/modernizing-tls-edge-ie11/)
och
[TLSv1.0](https://security.googleblog.com/2018/10/modernizing-transport-security.html),
så att enheterna inte kan tvingas använda dessa sårbara versioner. Därför är
det bara anslutningar som behöver de gamla TLS-versionerna som använder
dem. På en enhet som fortfarande behöver TLS 1.0 eller 1.1 finns redan så
många välkända säkerhetsbrister att just denna är av mindre intresse.

Om du vill testa om webbläsaren fortfarande stöder TLS 1.0 eller 1.1 kan du
klicka på länkarna nedan och se om de ger ett felmeddelande.

* <https://tls-v1-0.badssl.com:1010/>
* <https://tls-v1-1.badssl.com:1011/>


## Säkerhetsgranskningar

1. En snabb, informell
   [säkerhetsgranskning](https://dev.guardianproject.info/projects/bazaar/wiki/Initial_FDroid_Audit_by_pd0x)
   ([_arkiverad_](https://web.archive.org/web/20170317154208/https://dev.guardianproject.info/projects/bazaar/wiki/Initial_FDroid_Audit_by_pd0x))
   gjordes 2013 av den dåvarande doktoranden Daniel McCarney, även känd som
   _pd0x_.

2. Det första ”Bazaar”-projektet, som finansierades av [Open Tech
   Fund](https://opentech.fund), omfattade en [extern offentlig
   granskning]({{ site.baseurl }}/2018/01/20/upcoming-security-audit.html)
   från [Cure53](https://cure53.de)

3. Det andra projektet, ”Bazaar 2”, finansierades av Open Tech Fund och
   omfattade en [extern offentlig granskning]({{ site.baseurl
   }}/2018/09/04/second-security-audit-results.html) från [Radically Open
   Security](https://radicallyopensecurity.com/)

4. De NLnet-finansierade projekten ”Tracking the Trackers” och ”The Search
   for Ethical Apps” gav en [granskning]({% post_url
   2022-12-22-third-audit-results %}) som utfördes av [Radically Open
   Security](https://radicallyopensecurity.com/)
