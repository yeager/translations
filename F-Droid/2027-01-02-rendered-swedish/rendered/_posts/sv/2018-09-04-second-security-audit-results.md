---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'Resultat från den andra säkerhetsgranskningen'
---

Den andra fullständiga säkerhetsgranskningen av F-Droid är klar. Vi är nöjda
med resultaten, som återigen bekräftade att den centrala säkerhetsmodellen
och standardrutinerna är stabila. Granskningen pekade på problem i den
centrala byggprocessen där vi för närvarande förlitar oss på manuell
granskning av betrodda bidragsgivare för vårt skydd. Granskningen visade
också att vi har mer arbete kvar för att nå målet att Android-klienten ska
vara säker även när den ansluter till en skadlig server, exempelvis om någon
manuellt lägger till ett obetrott förråd som operatören har skapat i
angreppssyfte. Hela granskningsrapporten finns här:
[report_otf_fdroid.pdf](https://www.radicallyopensecurity.com/report_otf_fdroid.pdf)
[_(sparad kopia)_]({% asset
posts/2018-09-04-second-security-audit-results/report_otf_fdroid.pdf %}).

Granskningen utfördes av [Radically Open
Security](https://www.radicallyopensecurity.com), en naturlig
samarbetspartner eftersom de delar F-Droids fokus på fri programvara och
öppna processer. Tack till [Open Tech Fund](https://opentech.fund) för att
de hittade granskaren och stod för kostnaden för granskningen.

Mer information om F-Droids säkerhetsarbete finns i dokumentationen om
[säkerhetsmodellen]({{ site.baseurl }}/docs/Security_Model/).


## Minskat behov av att lita på andra

En viktig del av granskningen var att driva på arbetet med att minska hur
mycket man behöver lita på de olika delarna och deltagarna i F-Droids
processer. Klient- och serversystem byggs ofta på antagandet att serverns
operatör är helt betrodd. Många betrodda bidragsgivare arbetar med F-Droid,
och de som arbetar med kärndelarna har en lång och god historik. Ändå är det
mycket värdefullt att ha ett system som inte kräver att man litar på
människor och deras datorer. Vi vill att alla delar av F-Droids ekosystem
ska följa [principen om minsta möjliga
behörighet](https://en.wikipedia.org/wiki/Principle_of_least_privilege).

Nya appar och uppdateringar lämnas till
[fdroiddata](https://gitlab.com/fdroid/fdroiddata) via
sammanslagningsbegäranden och _git_-incheckningar. Ändringarna lagras sedan
för alltid i _git_-historiken. Tidigare litade koden på allt i _fdroiddata_,
eftersom människor granskar incheckningarna efter eventuella skadliga
kodbitar. Modellen har fungerat mycket bra för F-Droid och många andra
projekt som utvecklas öppet av många personer. Debian är ett bra exempel,
eftersom nästan tusen Debian-utvecklare har incheckningsbehörighet som
skulle kunna ge dem rootåtkomst till varje dator som kör Debian.

Granskningen hjälpte oss att ställa frågan vilka slags behörigheter som kan
begränsas eller tas bort utan att ändra bidragsgivarnas arbetssätt. Den
fångade också flera problem där koden litade på indata från _fdroiddata_ som
hade checkats in och granskats av människor, men som sedan kunde peka på
annan kod som kunde utnyttja sårbarheter.

När tilliten till olika delar minskar blir det mindre press på
bidragsgivarna, och gemenskapen kan öppna fler delar för bidrag från olika
håll. Om en bidragsgivare känner att den egna granskningen är den sista
försvarslinjen mot angrepp på F-Droid skapar det stor press på granskaren.


## Privileged Extension

Inga problem hittades i koden för Privileged Extension eller i samspelet
mellan F-Droid-klienten och Privileged Extension.


## F-Droid-klienten

* [4.1.19 OTF-019 — Möjlig SQL-injektion]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f35-potential-sql-injection)
* [4.1.24 OTF-024 — (fdroidclient) Körning av råa SQL-frågor]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f47--fdroidclient-raw-sql-query-executions)

* Just nu är förråd betrodda indata som verifieras med signaturer. Den här
  typen av upptäckt hjälper oss att minska behovet av tillit när vi använder
  förråd från tredje part.


* [4.1.26 OTF-026 — (fdroid Client) Osäker SSL-implementering]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f52--fdroid-client-insecure-implementation-of-ssl)

Här betecknas en vanlig metod i Android som osäker. ”Det går att installera
ett SSL-certifikat på en enhet och köra appen för att fånga upp dess trafik
via proxyn.” Android gör det svårt att av misstag lägga till ett certifikat
på enheten och visar dessutom en ständig avisering när ett certifikat finns
på plats. Vi tror inte att rekommendationen skulle förbättra säkerheten
märkbart i praktiken. Den skulle utesluta legitima användningsfall för att
installera ett certifikat på enheten för att granska trafiken, till exempel
företagsbrandväggar som måste granska trafik för att följa regelverk eller
granskning av F-Droids faktiska trafik under normal drift.


* [4.1.20 OTF-020 — Overifierad URI-omdirigering]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f41-app-uses-data-from-clipboard)

Detta kunde bara utnyttjas för att ändra webbadressen som visas för
användaren i TOFU-dialogrutan. Användaren ansvarar för att bekräfta det som
anges där. Det bör rättas men verkar inte brådskande. Det tas med när vi gör
om hela processen för ”App Repo”.


* [4.1.23 OTF-023 — (fdroidclient) Appen är signerad med _SHA1withRSA_, som
  har kända kollisionsproblem]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f46--fdroidclient-app-is-signed-with-sha1withrsa-known-to-have-collision-issues)
* [4.1.27 OTF-027 — (Privilege Extension) Mobilappaketet är signerat med den
  svaga algoritmen _SHA1withRSA_]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f53--privilege-extension-app-is-signed-with-sha1withrsa-known-to-have-collision-issues)

Det här är ett problem i Android självt. Om en APK signeras med SHA256
fungerar den inte på Android < 4.3. En större RSA-nyckel för signering
vore också idealisk. Eftersom Android dock inte har stöd för att byta
signeringsnycklar skulle det vara ett mycket svårt projekt. F-Droid
har andra skyddslager för att verifiera APK-filer, däribland GPG-
signaturer på APK-filerna och hela F-Droids säkra
distributionsmekanism.


* [4.1.35 OTF-035 — Hårdkodade rot-CA-nycklar]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f36-no-mechanism-to-remove-root-ca-keys)

Mekanismen för HTTPS-pinning kan definitivt förbättras. Eftersom
HTTPS-pinning inte är avgörande för säker drift har den aldrig haft hög
prioritet. Filernas integritet på servern skyddas fortfarande av signaturen
på indexfilerna. För _f-droid.org_ och Guardian Projects förråd är nycklarna
för att kontrollera signaturerna inbyggda i klienten.


### Närhet/utbyte

* [4.1.9 OTF-009 — Appen använder TrustOnFirstUse (TOFU) med ett overifierat
  signeringscertifikat]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f39-trustonfirstuse-tofu-usage)
* [4.1.10 OTF-010 — (fdroid Client) Funktionen ”Nearby Swap” kan visa
  skadliga uppmaningar eller omdirigera till skadliga webbplatser]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f49--fdroid-client-exploiting-nearby-swap-feature-to-show-malicious-prompt-to-users-or-redirect-to-malicious-sites)
* [4.1.17 OTF-017 — Osäker kommunikationsmekanism används –
  BluetoothClient.java]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f31-bluetoothclient-java-insecure-rfcomm-socket-is-used-for-bluetooth-connection)
* [4.1.18 OTF-018 — Osäker kommunikationsmekanism används –
  BluetoothServer.java]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f32-bluetoothserver-java-insecure-rfcomm-socket-used-for-bluetooth-connection)
* [4.1.25 OTF-025 — (fdroid Client) Avlyssning mellan klienter i ”Nearby
  Swap”]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f48--fdroid-client-snooping-in-between-clients-in-nearby-swap-)

[4.1.10 OTF-010]({{ site.baseurl
}}/docs/Second_Audit_Report/#f49--fdroid-client-exploiting-nearby-swap-feature-to-show-malicious-prompt-to-users-or-redirect-to-malicious-sites)
var ett allvarligt problem som rättades så snart det upptäcktes, tack vare
Radically Open Securitys öppna granskningsprocess. Det gjorde det möjligt
att visa nätfiskeuppmaningar via utbytesfunktionen, men kunde bara utnyttjas
från samma nätverk som målenheten.

Säkerheten för närhetsutbytet bygger till stor del på att angreppens
räckvidd är begränsad. Funktionen fungerar bara via Bluetooth eller lokalt
wifi begränsat till det aktuella undernätet. Den är dessutom bara aktiv
under en mycket kort tid när användaren själv använder den. För filernas
integritet litar man på indexets signeringsnyckel vid första användningen
och verifierar sedan alla filer mot det verifierade indexet. Processens
säkerhet kan definitivt förbättras, men den utformades för att ersätta andra
mycket mindre säkra metoder som är utbredda.

Idealiskt skulle alla Bluetooth-anslutningar använda Bluetooths inbyggda
kryptering och alla IP-anslutningar använda HTTPS. De användbarhetsproblem
som stödet för dessa skulle medföra skulle troligen göra närhetsutbytet
nästan oanvändbart utan ett mycket omfattande arbete.


## _fdroidserver_

### Mot principen om minsta möjliga behörighet

* [4.1.4 OTF-004 — Informationsläcka i Fdroidserver Checkupdates.py]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f25-infoleak-in-fdroidserver-checkupdates-py)
* [4.1.5 OTF-005 — Kodinjektion i Fdroidserver Checkupdates via användardata
  som utvärderas med eval]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f26-code-injection-in-fdroidserver-checkupdates-py-through-eval--ed-user-supplied-data)
* [4.1.6 OTF-006 — Kodinjektion via skadligt app-ID i Fdroidserver
  Build.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f27-code-injection-via-malicious-appid-in-fdroidserver-build-py)
* [4.1.34 OTF-034 — Kodinjektion genom specialkonstruerat app-ID i
  Fdroidserver Build.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f24-maliciously-crafted-appid-code-injection-in-fdroidserver-build-py)

Metadatafilerna för byggen beskriver en app och dess byggprocess. De skapas
vanligen av betrodda parter, till exempel förrådets operatör, eller granskas
via sammanslagningsbegäranden. Dessa fynd skulle bara ha orsakat problem för
förråd som tog med metadatafiler från obetrodda källor utan att granska
dem. För _f-droid.org_ kan metadatafilerna bara hämtas till
produktionsservrarna genom git-incheckningar i
[fdroiddata](https://gitlab.com/fdroid/fdroiddata). Inga försök att utnyttja
detta har setts i git-historiken eller sammanslagningsbegärandena. De flesta
problemen påverkar bara apparnas byggprocess, exempelvis `fdroid
build`. Förråd som skapats från binära APK-filer och `fdroid update` skulle
bara påverkas av [4.1.3 OTF-003]({{ site.baseurl
}}/docs/Second_Audit_Report/#f23-code-injection-in-fdroidserver-metadata-yaml-parsing).


### Avlägsna svagheter som kan kombineras till angrepp

De dataformat som användes tillät att kod kördes från serialiserad
kod. Metadatafilerna för byggen läses nu in med kodserialisering avstängd,
filen _apkcache_ har bytt format från _pickle_ till JSON och vi kommer att
byta filen _config.py_ till YAML med säker inläsning.

* [4.1.3 OTF-003 — Kodinjektion vid tolkning av YAML-metadata i
  Fdroidserver]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f23-code-injection-in-fdroidserver-metadata-yaml-parsing)
* [4.1.31 OTF-031 — Farlig deserialisering med Python Pickle i
  Fdroidserver:update.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f16-dangerous-deserialization-using-python-pickle-in-fdroidserver-update-py)


### Överbelastningsangrepp

Några problem hittades som gör att bidragsgivare med betrodd åtkomst kan få
delar av systemet att sluta fungera.

* [4.1.12 OTF-012 — Kollisioner mellan nyckelalias kan stoppa publicering i
  Fdroidserver]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f13-key-alias-collisions-can-lead-to-dos-of-publishing-in-fdroidserver)
  ([ärende 553](https://gitlab.com/fdroid/fdroidserver/issues/553))
* [4.1.13 OTF-013 — En bildbomb kan orsaka överbelastning i
  Fdroidserver:update.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f15-image-bomb-can-lead-to-dos-in-fdroidserver-update-py)
* [4.1.15 OTF-015 — Tolkning av obetrodda XML-data i Fdroidserver]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f20-parsing-untrusted-xml-data-in-fdroidserver)


### Experimentell integration av drozer

Som en del av finansieringen för Bazaar 2 byggdes en experimentell funktion
för att integrera Drozer i fdroid release-projektet. Funktionen är
fortfarande i alfa och används inte i någon produktionsmiljö. Problemen är
verkliga, men vi har för närvarande inga planer på att rätta dem eftersom vi
inte planerar att gå vidare med Drozer-integrationen. Vi välkomnar bidrag
från dem som vill att det ska ske.

* [4.1.2 OTF-002 — Injektion av skalkod via skadliga app-ID:n i
  Fdroidserver]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f14-shell-code-injection-via-malicious-appids-into-fdroidserver)
* [4.1.14 OTF-014 — Osäker användning av tillfällig fil eller katalog i
  Fdroidserver Docker/drozer.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f17-insecure-usage-of-temporary-file-directory-in-fdroidserver-docker-drozer-py)
* [4.1.32 OTF-032 — Start av en process med en ofullständig sökväg till den
  körbara filen]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f19-starting-a-process-with-a-partial-executable-path)


## Webbplatsen _f-droid.org_

* [4.1.7 OTF-007 — JavaScript-injektion i HTML-formaterade beskrivningar i
  Fdroidserver-metadata]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f29-javascript-injection-into-htmlified-package-descriptions-in-fdroidserver-metadata-py)
* [4.1.11 OTF-011 — Svaga reguljära uttryck vid filtrering av XSS och
  oönskade HTML-taggar i Fdroidserver/lint.py]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f12-weak-regexps-filtering-xss-and-unwanted-html-tags-in-fdroidserver-lint-py)

Flytten av hela webbplatsen från WordPress till en statiskt genererad
webbplats gav stora säkerhetsvinster. Inga problem som krävde åtgärd
hittades på webbplatsen. Båda fynden stämmer i den meningen att skadlig
JavaScript kan läggas in i beskrivningar, men varken webbplatsen
_f-droid.org_ eller Android-klienten tillåter att JavaScript körs från
beskrivningarna. Webbplatsen skyddar mot skadlig JavaScript-injektion med en
[strikt HTTP Content Security
Policy](https://observatory.mozilla.org/analyze/f-droid.org).
F-Droid-klienten kör aldrig CSS, JavaScript eller farliga HTML-taggar
eftersom den visar HTML via
[`Html.fromHtml()`](https://gitlab.com/fdroid/fdroidclient/blob/1.3.1/app/src/main/java/org/fdroid/fdroid/views/AppDetailsRecyclerViewAdapter.java#L441)
med bildinläsning avstängd.

Idealiskt skulle indexgenereringen i `fdroid update` ha robusta CSS-, HTML-
och JavaScript-kontroller så att både indexleverantörer och konsumenter
förhindrar skadlig injektion. Det skulle öka det ”kollektiva skyddet” för
alla som arbetar med data från något av F-Droids verktyg.


* [4.1.37 OTF-037 — Obetrodda externa länkar]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f38-untrusted-external-links)

Länkarna visas bara i avsnittet ”Länkar”. Eftersom människor granskar
adresserna och de checkas in i git har vi tillåtit dem utan validering. Det
finns också andra adresser, som startsida och ärendehanterare. Jag antar att
vi borde visa hela adressen i gränssnittet om den inte följer ett välkänt
mönster. Google Play innehåller också en länk till en webbplats som appens
upphovsperson anger.

En idé för förbättring är att skanna adresserna med Google Safe Browsing
API.


## Repomaker

Repomaker är ett webbverktyg som gör det mycket enkelt att skapa egna
F-Droid-förråd. Det är ett nytt projekt som fortfarande bör betraktas som
beta. Ett allvarligt problem
([CVE-2018-7753](https://nvd.nist.gov/vuln/detail/CVE-2018-7753)) hittades i
ett underliggande bibliotek, Mozillas
[_bleach_](https://github.com/mozilla/bleach). Det rapporterades till
Mozilla och rättades snabbt. Tre andra fynd med liten påverkan har också
rättats.

* [4.1.1 OTF-001 — Kringgående av Bleachs rensningsfunktion i Repomaker]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f8-evasion-of-bleach-sanitizer-in-repomaker)
* [4.1.29 OTF-029 — Tabnabbing i Repomaker]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f1-tabnabbing-in-repomaker)
* [4.1.30 OTF-030 — Repomaker:apk:_def_get_type tillåter avvikelser i
  MIME-typ]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f9-repomaker-apk-_def_get_type-allows-for-mime-type-mismatches)
* [4.1.31 OTF-031 — Osäker HTML-rendering av godtycklig indata]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f10-unsafe-html-rendering-of-arbitrary-input)


## Irrelevanta eller alltför petiga fynd

De här problemen är tekniskt sett inga fel och saknar relevans för hur
F-Droid använder koden.

* [4.1.8 OTF-008 — Indata från användaren utan validering inkluderas i
  svaret]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f33-bluetoothserver-java-request-uri-included-in-response)

_BluetoothServer_ används enbart för att leverera filer till
F-Droid-klientens Bluetooth-hantering, som inte liknar en webbläsare och
definitivt inte kör HTML, CSS eller JavaScript eller visar
webbplatser. Informationen skulle aldrig kunna visas i en webbläsare utan
särskild kod som tar emot den.


* [4.1.16 OTF-016 — Validering av filtyp och storlek saknas]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f34-bluetootheserver-java-file-in-response-without-size-of-type-check)
* [4.1.34 OTF-034 — Validering av filtyp och storlek saknas]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f30-downloader-download-file-type-and-size-are-not-verified)

Hämtningsprocessen hämtar bara filer till en privat katalog. Filerna
valideras för samtliga filer under installationen. Efter hämtningen jämför
installationsprocessen SHA-256-värdet med det som finns i det signerade
filindexet.


* [4.1.21 OTF-021 — Fil raderas ovillkorligt]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f43-file-deleted-unconditionally)

Koden används bara för att skapa JAR-signaturer för _index.jar_ vid
närhetsutbyte. Android skyddar kritiska filer mot radering med
filbehörigheter. Endast filen _index.jar_ hanteras av zipsigner-koden.


* [4.1.22 OTF-022 — Säker användning av temporära filer rekommenderas]({{
  site.baseurl
  }}/docs/Second_Audit_Report/#f44-secure-temp-file-usage-recommended)

Den inbyggda webbservern i NanoHTTPD används bara för att tillhandahålla
offentlig information. De delar av NanoHTTPD-biblioteket som skapar
temporära filer används sannolikt aldrig i F-Droid.


* [4.1.36 OTF-036 — Svaga metoder för dataskydd används]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f37-use-of-rot13-and-base64-encoding)

Kodfördunkling används här som en enkel åtgärd mot piratkopiering, inte som
en säkerhetsmekanism. Informationen måste till slut vara tillgänglig för
appen så att den kan användas, och därför kommer det alltid att finnas ett
sätt att plocka ut den. Det har vi sett under årtionden av kapplöpning kring
kopieringsskydd för programvara.


* [4.1.38 OTF-038 — Svag mönstermatchning i filtret]({{ site.baseurl
  }}/docs/Second_Audit_Report/#f42-stronger-regular-expression-recommended)

Filnamn i Java körs inte av ett skal. Det är bara tecknet `/` som är
problematiskt för filsystem och kod som hanterar filer. Helst skulle alla
filer som skapas av F-Droids programvara vara säkra oavsett var och hur de
används, men det verkar som om det enda hanterbara sättet att sanera filer
är vid de slutpunkter som använder filerna, exempelvis _fdroidclient_ eller
_f-droid.org_.
