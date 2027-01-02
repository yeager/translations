---
author: eighthave
layout: post
title: 'Resultat från den tredje granskningen'
---

Vi har fått resultatet av en säkerhetsgranskning av det nya arbetet med
”index-v2” i den officiella Android-klienten och dess API (3 dagar) samt av
den nya webbserverkonfigurationen för gränssnittet (1 dag). Inga brister
hittades i webbserverkonfigurationen, så analysen i det här inlägget gäller
F-Droid-klienten. Granskningen utfördes av [Radically Open
Security](https://www.radicallyopensecurity.com), en naturlig partner för
F-Droid eftersom organisationen också fokuserar på fri programvara och öppna
processer. Tack till [NLnet](https://nlnet.nl) för att ha hittat granskaren
och bekostat uppdraget. Vi gör originalrapporten tillgänglig för
[nedladdning]({% asset
posts/2022-12-22-third-audit-results/report_nlnet-ngip-trackingthetrackers.pdf
%}).

Det här inlägget skrevs i en anda av öppenhet med tekniska detaljer om
riskerna med varje sårbarhet. Vi välkomnar ytterligare granskning. Mer
information om F-Droids säkerhetspraxis finns i dokumentationen om
[säkerhetsmodellen]({{ site.baseurl }}/docs/Security_Model/).



## CLN-002 – XML-tolkar kan vara sårbara för XXE-angrepp

* Sårbarhetstyp: indatavalidering
* Hotnivå: förhöjd

Appens implementation av XML-tolken kan vara sårbar för angrepp med externa
XML-entiteter (XXE).

#### Påverkan

Om XML-tolken saknar begränsningar för externa och interna entiteter kan
tolkning av XML-indata leda till att godtyckliga filer röjs eller till
sårbarheter för förfalskade serverbegäranden (SSRF).

### Vårt svar

Den ursprungliga indexfilen, i version 0-formatet, är en XML-fil som skapas
som en del av varje förråd. Den finns som _index.xml_ eller i den nyare
signerade versionen _index.jar_. Nyare klientversioner försöker alltid först
med _index-v1.jar_, som har ett signerat JSON-format. Om den saknas använder
klienten _index.jar_ i stället. _index.jar_ används också för funktionen att
utbyta appar i närheten. Alla dessa _index.jar_-filer måste klara
signaturkontrollen innan XML-filen tolkas.

För att lyckas med detta skulle angriparen antingen behöva få användaren att
lägga till ett skadligt förråd eller få tag på förrådets signeringsnycklar
och sedan ta sig in på en befintlig förrådsserver och ersätta
indexfilerna. En angripare skulle till exempel kunna försöka utnyttja någon
via apputbyte i närheten, så hämta bara appar från människor du litar
på. Klientens sätt att tolka XML var sårbart och skulle låta en framgångsrik
angripare läsa filer som F-Droid-appen har läsrättigheter till.

För f-droid.org och Guardian Projects förråd övervakas indexfilerna och
ändringar loggas. Vi kan därför med stor säkerhet säga att _index-v1.jar_
aldrig togs bort, vilket är en förutsättning för att utnyttja sårbarheten.

F-Droid-klientens version 1.15.4 stänger av allt stöd för externa
XML-entiteter. Version 1.16-alpha0 stöder inte längre XML-index över huvud
taget, och all kod för att tolka och skapa XML-index har tagits bort. Vi
kommer också att förbättra säkerheten när förråd läggs till som en del av
[FFDW-DVD-finansieringen]({% post_url 2022-02-05-decentralizing-distribution
%}).


## CLN-005 – Sårbara TLS-versioner accepteras

* Sårbarhetstyp: osäker konfiguration
* Hotnivå: förhöjd

De serverdomäner som appen använder accepterar de föråldrade protokollen TLS
1.0 och TLS 1.1.

#### Påverkan

Användning av TLS 1.0 och 1.1 gör kommunikationen känslig för
nedgraderingsangrepp eftersom protokollen använder SHA-1 för att kontrollera
integriteten hos utbytta meddelanden. Även autentiseringen vid
handskakningen använder SHA-1, vilket gör det lättare för en angripare att
utge sig för att vara servern vid en mellanpersonsattack. PCI DSS (Payment
Card Industry Data Security Standard) anger att TLS 1.0 inte längre får
användas efter den 30 juni 2018 och rekommenderar starkt att 1.1 stängs
av. Detta kan därför påverka efterlevnaden av regelverk.

### Vårt svar

F-Droid prioriterar att behålla kompatibiliteten så länge som
möjligt. Därför låter vi TLS 1.0 och TLS 1.1 vara aktiverade på våra
webbplatser. Vi anser att detta inte medför någon ytterligare risk för dem
som håller sin programvara uppdaterad. F-Droid-klienten tillåter inte
anslutningar med TLS 1.1 eller 1.0. TLS 1.3 ger ett bra skydd mot
nedgradering, medan TLS 1.2 ger ett svagare skydd. Alla tillförlitliga
TLS-implementationer från de senaste åren gör det ganska svårt att tvinga en
anslutning att använda TLS 1.0 eller 1.1. [Nyare
webbläsarversioner](https://knowledge.broadcom.com/external/article/195935/major-web-browsers-removing-support-for.html)
tar ändå bort stödet för TLS 1.0 och 1.1 helt. Det innebär att en webbläsar-
eller klientversion som ansluter med TLS 1.0 eller 1.1 faktiskt behöver det
för att fungera. En enhet med Android 1.6 bör kunna installera en äldre
version av F-Droid och ha en fungerande appbutik.

Om du har en enhet som fortfarande behöver TLS 1.0 eller 1.1 finns det redan
så många välkända säkerhetsbrister att just den här inte är särskilt
intressant. Om du vill testa om din webbläsare fortfarande stöder TLS 1.0
eller 1.1 kan du klicka på länkarna nedan och se om de ger ett
felmeddelande.

* <a href="https://tls-v1-0.badssl.com:1010/"
  target="_blank">https://tls-v1-0.badssl.com:1010/</a>
* <a href="https://tls-v1-1.badssl.com:1011/"
  target="_blank">https://tls-v1-1.badssl.com:1011/</a>



## CLN-001 – Krypteringsalgoritmer använder osäkert läge och utfyllnadsschema

* Sårbarhetstyp: svag kryptografi
* Hotnivå: låg

Appens krypteringsalgoritmer använder ett osäkert läge och utfyllnadsschema.

#### Påverkan

Om känsliga data krypteras med ett osäkert läge och utfyllnadsschema kan det
leda till att data stjäls eller återvinns ur de krypterade uppgifterna.

### Vårt svar

Detta användes enbart för att signera appindexfilen som används vid
apputbyte i närheten, vilket bara fungerar över det lokala
nätverket. Signaturen gäller en kortlivad fil som skapas vid behov och
nästan alltid används i en direkt interaktion mellan två parter. Många andra
förutsättningar skulle behöva vara uppfyllda för att detta skulle kunna
utnyttjas. Det skulle dessutom vara kostsamt att bryta kryptografin för
filen, som signerades sekunder eller minuter tidigare och troligen bara
används i omkring 10 minuter. Appuppdateringar som tas emot via utbyte i
närheten skyddas fortfarande fullt ut av APK-signaturen. Av dessa skäl är
det fortfarande säkert att använda SHA1-algoritmen, vilket behövs här för
kompatibiliteten. Användningsfallet hör till kategorin ”[andra
urbildsangrepp](https://crypto.stackexchange.com/questions/48289/how-secure-is-sha1-what-are-the-chances-of-a-real-exploit/48291#48291)”,
vilket innebär att angriparen inte kan påverka data innan de signeras. Av
samma skäl kan Git fortfarande förlita sig på SHA1.

F-Droid-klientens versioner 1.15.4 och 1.16-alpha1 bytte från
`RSA/ECB/PKCS1Padding` till standardalgoritmen `SHA1withRSA` för att signera
_index.jar_ vid utbyte i närheten. Det nya ”index-v2” för förråd, som lades
till i 1.16-alpha0, använder `SHA256withRSA` som signeringsalgoritm. Den
officiella klienten börjar alltid med att försöka använda den senaste
indexversionen i varje förråd. I 1.16 tillkom ett nedgraderingsskydd så att
ett förråd som redan erbjuder index-v2 inte kan nedgraderas till index-v1.

## CLN-003 – Okrypterad trafik är aktiverad i appen

* Sårbarhetstyp: osäker konfiguration
* Hotnivå: låg

Appens grundläggande nätverkskonfiguration tillåter okrypterad trafik.

#### Påverkan

Okrypterad trafik påverkar konfidentialitet, autenticitet och skydd mot
manipulation. En angripare som utför en mellanpersonsattack kan avlyssna
överförda data och ändra dem utan att det upptäcks.

### Vårt svar

Android-funktionen för att blockera okrypterade HTTP-anslutningar är bra och
bör användas av appar. Att ha den avstängd är förstås inte idealiskt, men vi
behövde göra det för att stödja lokalt apputbyte via HTTP och tidigare även
HTTP-adresser till .onion. Numera finns en annan lösning för det senare. Vi
har därför vidtagit extra åtgärder för att genomdriva HTTPS.

* [Alla inbyggda förrådsadresser är hårdkodade till
  HTTPS](https://gitlab.com/fdroid/fdroidclient/-/blob/audit-2022-09-05/app/src/main/res/values/default_repos.xml)

* [HTTPS används alltid för vanliga molntjänster som lagrar
  förråd](https://gitlab.com/fdroid/fdroidclient/-/blob/audit-2022-09-05/app/src/main/java/org/fdroid/fdroid/data/NewRepoConfig.java#L193)

* [Standardtexten när användaren lägger till förråd innehåller
  `https://`](https://gitlab.com/fdroid/fdroidclient/-/blob/audit-2022-09-05/app/src/main/java/org/fdroid/fdroid/views/ManageReposActivity.java#L101)

Den här sårbarheten gäller exakt samma sammanhang som CLN-001, nämligen
apputbyte i närheten. Det är alltså redan en ganska begränsad miljö för
illasinnade aktörer. Inbyggda förråd påverkas inte alls eftersom de är
hårdkodade till HTTPS. Dessutom tillåter välkonfigurerade webbservrar som
f-droid.org inte att data skickas över vanlig HTTP.



## CLN-004 – URL:er i HTTP-begäranden loggas

* Sårbarhetstyp: informationsläckage
* Hotnivå: låg

Android-appen (org.fdroid.fdroid.debug
ver. 1.14-alpha3-505-gc8514adb9-debug) loggar webbadresser.

#### Påverkan

Det är olämpligt att logga känslig information i Androids logg eftersom
andra appar på samma enhet i vissa situationer kan komma åt
informationen. Webbadresser kan innehålla tokenvärden eller andra känsliga
uppgifter som då kan hamna i loggen och röjas för andra appar.

### Vårt svar

Personlig integritet är viktig, och vi vill säkerställa att inga potentiellt
privata uppgifter läcker ut, även om det försvårar felsökning eller
tjänsteanalys. Vi uppskattar att granskaren uppmärksammade problemet. Vi har
därför tagit bort webbadresserna från loggningen i de versioner som släpps.

Den här sårbarheten påverkar inte säkerheten i driften. Många webbtjänster
lägger privata tokenvärden i webbadresser, och att logga dem vore som att
läcka lösenord i klartext. Alla välkända förråd, inklusive f-droid.org,
drivs som statiska webbplatser, så där finns [inga användarkonton]({%
post_url 2022-02-28-no-user-accounts-by-design %}). Problemet uppstår om
någon får tag på logcat-texten, som i allmänhet är skyddad i Android och som
appar inte längre bara kan läsa. Ett möjligt läckagescenario vore att någon
installerade och sedan avinstallerade en känslig app. Installationen och
avinstallationen skulle finnas i loggen och bli tillgängliga om användaren
tvingades lämna ut den eller om enheten utsattes för ett angrepp som gav
åtkomst till skyddade data.

Detta [kommer att
rättas](https://gitlab.com/fdroid/fdroidclient/-/issues/2500) i
slutversionen 1.16.


(_Det här arbetet finansierades av NLnet inom ett pågående projekt som
kallas [Tracking the Trackers](https://nlnet.nl/project/F-Droid-Trackers/)
och [The Search for Ethical Apps](https://nlnet.nl/project/EthicalApps/)
inom ramen för [Guardian
Project](https://guardianproject.info/2022/09/01/the-search-for-ethical-apps-lets-start-with-governments/)._)
