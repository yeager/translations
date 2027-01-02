---
author: izzy
authorWebsite: https://android.izzysoft.de/
layout: post
title: 'Reproducerbara byggen, signeringsnycklar och binärförråd'
---

Tidigare i år berättade vi om våra framsteg med [reproducerbara byggen]({%
post_url 2023-01-15-towards-a-reproducible-fdroid %}). Sedan dess har allt
fler appar börjat använda dem. Här finns [viss
statistik](https://gitlab.com/obfusk/fdroid-misc-scripts/-/blob/master/reproducible/overview.md).
Jämfört med omkring 20 appar i november 2022 ökade antalet appar med
reproducerbara byggen nästan tiofalt till omkring 191 i september
2023. Ungefär två av tre appar som nyligen lagts till i F-Droid använder den
här metoden. Men vad betyder egentligen ”reproducerbart bygge”, enkelt
uttryckt och utan allt tekniskt fikonspråk?

Tidigare skapade F-Droid alltid en särskild nyckel för varje app för att
signera de publicerade APK-filerna. Med reproducerbara byggen distribuerar
F-Droid nu APK-filer som signerats av originalutvecklarna. Det visar att
utvecklaren har bekräftat: ”det här är vad jag avsåg att publicera, det
byggdes från min kod”. Att F-Droid distribuerar filen säger dig också att
”F-Droid bekräftar att detta är APK-filen som byggts från just den kod
utvecklaren tillhandahöll”. Ingen av parterna kan då ha ”smugit in” något
som inte finns i appens källkodsförråd.

Verifieringen hos F-Droid går, enkelt uttryckt, till så här: Appen byggs
från källkoden på F-Droids byggservrar. Sedan hämtas motsvarande APK-fil som
utvecklaren byggt och jämförs med den egna. De enda skillnaderna ska vara
signaturfilerna, eftersom utvecklarens APK-fil har signerats med den privata
nyckel som F-Droid inte har tillgång till. Om så är fallet, alltså om de två
APK-filerna stämmer överens, har man visat att det är exakt samma
”binärfil”, och F-Droid kan distribuera den som utvecklaren signerat.

Du hittar en översikt över processen [här]({{ site.baseurl
}}/en/docs/Inclusion_How-To/#reproducible-builds) och tekniska detaljer i
[den här dokumentationen]({{ site.baseurl }}/docs/Reproducible_Builds/).


### Fördelar och förbehåll
Några fördelar är ganska tydliga: det första man tänker på är ökat
förtroende, eftersom två parter nu kan bekräfta att den distribuerade
APK-filen är oförändrad. Men det finns mer. Om en utvecklare måste släppa en
”akutuppdatering” för att exempelvis rätta ett säkerhetsproblem eller ett
allvarligt fel behöver du inte längre vänta på en eller två hela byggcykler
för att få den. Eftersom APK-filen som du installerat från F-Droid
signerades med utvecklarens privata nyckel kan du direkt installera en
uppdatering som utvecklaren tillhandahåller på annat sätt, till exempel via
appens förråd på Codeberg, GitLab eller GitHub, förutsatt att du litar
tillräckligt på utvecklaren. Det måste du då göra, eftersom sådana byggen
ännu inte har verifierats av F-Droid.

Finns det då några ”nackdelar”? Varför nämner rubriken ”förbehåll”? Jo,
F-Droid tillhandahåller nu APK-filer som det inte själv har signerat. Vad
händer om en illasinnad part tar över en apps källkodsförråd, ändrar koden
och tillhandahåller en egen utgåva medan originalutvecklaren exempelvis är
på semester, på sjukhus eller annars förhindrad? Angriparen skulle förstås
signera APK-filen med sin egen privata nyckel. Förhoppningsvis har
originalutvecklaren förvarat sin nyckel säkert. Men det måste vi ta hänsyn
till och hantera. Därför finns följande:


### AllowedAPKSigningKeys
När ett reproducerbart bygge upprättas hos F-Droid lagras hashvärdet för
motsvarande utvecklares certifikat, som används för att signera APK-filerna,
tillsammans med övriga metadata hos F-Droid. Nyckelordet för detta i
[byggmetadata]({{ site.baseurl }}/docs/Build_Metadata_Reference) är
`AllowedAPKSigningKeys`. När utvecklarens APK-fil hämtas för jämförelse
kontrolleras därför signaturen mot detta värde.

```
apksigner verify --print-certs app-release.apk 2>/dev/null \
 | sed -n 's/^Signer #1 certificate SHA-256 digest: \(.*\)/\1/p'
```

Då får vi SHA-256-hashvärdet för certifikatet som användes för att signera
APK-filen. Om det inte stämmer avvisas APK-filen och bygget betraktas som
”misslyckat”. Det säkerställer att F-Droid verkligen bara distribuerar
avsedda APK-filer signerade med rätt nyckel, och att den tidigare nämnda
”illasinnade parten” inte enkelt kan ”smyga in saker”. Det är en bra
säkerhetsfunktion i det här sammanhanget, även om den ursprungligen var
avsedd för något annat:


### Binärförråd
Vad är det, undrar du? F-Droid är inte bundet till det enda förråd som
F-Droid självt driver. Alla kan sätta upp ett eget förråd. Precis som
apparna F-Droid distribuerar är all dess kod fri och öppen. Ett av de mest
kända tredjepartsförråden är nog det som kallas [IzzyOnDroid
Repo](https://apt.izzysoft.de/fdroid) eller ”IzzySoft Repo”, som för
närvarande tillhandahåller fler än 1 111 appar. Där infördes
`AllowedAPKSigningKeys` för alla appar under den första veckan i augusti
2023. Eftersom förrådet hämtar APK-filer direkt från utvecklarnas förråd i
stället för att bygga dem från källkoden är den extra säkerhetsåtgärden
särskilt användbar. Som förklarats ovan säkerställer den att alla
uppdateringar är legitima och inte har lagts in av en illasinnad aktör.

När uppdateraren hämtar en ny APK-fil från appens förråd på Codeberg,
GitLab, GitHub eller liknande kontrollerar fdroidserver alltså att den
verkligen signerats med upphovspersonens nyckel. Om den inte har det kommer
den aldrig att tas med i förrådets index och därmed inte distribueras till
dig eller kunna utsätta dig för fara. I stället får förrådets underhållare
en varning och måste undersöka saken.

```
2023-09-01 20:56:25,845 WARNING: "com.example.app_123.apk" is signed by a key that is not allowed:
a0fe1234567890abcdefa0fe1234567890abcdefa0fe1234567890abcdef1234
```

Det betyder att det är dags att undersöka vad som hänt. Eftersom APK-filen
aldrig når indexet innan förrådets underhållare har godkänt den nya nyckeln
kan undersökningen göras grundligt och utan brådska.


### Är det verkligen ett vanligt problem?
Tyvärr ja. Under uppdateringen av metadata i IzzyOnDroid-förrådet drabbades
26 av de 1 105 kontrollerade apparna av problemet. Signeringsnycklarna hade
ändrats sedan den första tillgängliga versionen. Det motsvarar 2,35 procent
av de kontrollerade apparna. Som om det inte vore illa nog gick inte en enda
av de följande fyra veckorna utan att minst en annan app drabbades. En grov
beräkning ger 52 veckor per år och över 1 000 appar i förrådet. Med bara en
app i veckan drabbas ungefär en av 20 appar, alltså 5 procent, minst en
gång!

I varje fall kontaktades utvecklaren för att få reda på orsaken och
förhoppningsvis rätta problemet. Du kanske undrar vad som kan ha orsakat
det, så här är några av svaren. Alla gick på ett eller annat sätt ut på
följande:

> ”Usch, jag tappade bort signeringsnyckeln …”

* hårddiskar som kraschar (eller hela datorer som ger upp)
* av misstag raderades katalogen med de ”viktiga sakerna”
* signeringen sköttes av en gruppmedlem som slutade och tog nyckeln med sig
* utvecklingsmiljön installerades om eller flyttades till en ny dator och på
  något sätt följde inte nyckellagret med. När problemet upptäcktes gick den
  ursprungliga miljön inte längre att nå
* utvecklaren hade använt en ”felsökningsnyckel” när utvecklingen
  började. Det går bra när man utvecklar lokalt för eget bruk, men är
  olämpligt om appen ska distribueras, så utvecklaren behövde byta till en
  ”nyckel för utgivning”
* den ursprungliga nyckeln var ”för svag” och behövde ersättas med en
  starkare

I de två sista fallen var det enkelt att fastställa att bytet var legitimt
genom att tillhandahålla den senaste APK-filen i två varianter. Det var
exakt samma bygge, men den ena varianten signerades med originalnyckeln och
den andra med den nya. De två APK-filerna kunde då jämföras på liknande sätt
som vid reproducerbara byggen, förutsatt att originalnyckeln inte redan hade
raderats för att den ansågs ”föråldrad”.


### Lärdom nr 1: förrådets underhållare
Det är klokt att ange `AllowedAPKSigningKeys` i ditt binärförråd för
**alla** appar som ingår. Problemet inträffar alldeles för ofta för att
ignoreras. Appar som du distribuerar måste vara säkra. Du har ett ansvar
gentemot dem som använder ditt förråd. Sådana uppdateringar avvisas om appen
redan är installerad på enheten (”inkompatibel signatur”), men den som
installerar appen för första gången upptäcker inte problemet. Även de
användarna måste skyddas.

Det glädjande är att ingen av nyckeländringarna i dessa fall berodde på en
illasinnad handling. Det betyder inte att det aldrig kommer att hända, men
det är bra att veta att vi i stort sett kan lita på våra utvecklare av fri
och öppen källkod.

Nackdelen är att det inte verkar vara tillräckligt självklart att
nyckellagret måste förvaras säkert. Vi behöver öka medvetenheten om detta.


### Lärdom nr 2 – hur skyddar du din nyckel och vad gör du om den försvinner?
Det självklara är att göra säkerhetskopior! Inte bara på
utvecklingsdatorn. Ha ytterligare en säkerhetskopia på en annan enhet, till
exempel på ett krypterat USB-minne som förvaras säkert eller på en betrodd
server eller dator någon annanstans, hos en vän, en familjemedlem eller hos
en molntjänst. Även då ska säkerhetskopian vara **krypterad**. Se också till
att du vet hur du återställer den. Du kanske inte behöver en
säkerhetskopieringsceremoni som den [F-Droid-teamet genomförde]({% post_url
2023-07-15-community-controlled-backup-ceremony %}), men något bör
göras. Och nej, att ladda upp dem till appens offentliga Git-förråd är
**inte** en bra idé, inte ens som säkerhetskopia. Skratta inte, för det har
också hänt.

Det mindre självklara är att se till att någon eller något kan ”gå i god”
för dig. Återigen, utifrån fallen vi stötte på:

* Signera dina incheckningar (GPG/PGP), helst alla och från allra första
  början. Förvara förstås även din GPG/PGP-nyckel säkert. Då visar dina
  signerade incheckningar från **efter** händelsen att du fortfarande
  kontrollerar den nyckeln. Det är ganska osannolikt att någon har kommit åt
  ditt Git-förråd **och** din GPG/PGP-nyckel men inte ditt nyckellager för
  appsignering.
* Ge flera oberoende sätt att kontakta dig: Om någon kommit åt ditt
  Git-förråd **kan** det ha skett via ditt kapade e-postkonto, men sannolikt
  inte via ditt XMPP- eller Matrix-konto. Kontaktuppgifterna bör också ha
  varit tillgängliga från början. Uppgifter som lämnas först efteråt kan
  komma från den potentiella ”illgärningspersonen” och bevisar inte att du
  är den du utger dig för att vara.
* Presentera också tidigt en person som känner dig och kan gå i god för dig,
  exempelvis genom att kontrollera din berättelse via ett telefonsamtal
  eller ett personligt möte och sedan intyga den. Helst bidrar personen till
  ditt förråd. Viktigast är dock att gemenskapen vet att den kan lita på
  personen, antingen för att personen är välkänd eller åtminstone för att
  personen presenterades långt före händelsen.


### Lärdom nr 3 – vad gör du när det har hänt?
Viktigast av allt är att **inte** försöka ”dölja” eller ”tysta ned” det. Det
är en säkerhetsincident. Att sopa den under mattan gör bara att du förlorar
allt förtroende. Uppdateringar fungerar inte utan avinstallation och
ominstallation, så folk kommer ändå att märka det, utom i Google Play Butik
som signerar om APK-filerna. Var hellre öppen med det:

* Nämn det i versionsinformationen och i ändringsloggarna för varje utgåva
  om du använder [Fastlane](https://gitlab.com/-/snippets/1895688) eller
  [Triple-T](https://gitlab.com/snippets/1901490).
* Skriv kanske en kort artikel om det, till exempel ett offentligt ärende i
  appens förråd eller ett blogginlägg, där du förklarar vad som hände, vad
  du behövde göra och vad du lärde dig av det, så att andra också kan lära
  sig något.
* Om du har något sätt att styrka din identitet, exempelvis att du alltid
  signerat dina incheckningar eller att någon kan gå i god för dig, nämn det
  i versionsinformationen eller artikeln så att alla kan kontrollera det. Om
  du fortfarande har tillgång till ditt gamla nyckellager men av något skäl
  behövde byta det kan du tillhandahålla en extra APK-fil byggd från samma
  incheckning men signerad med den gamla nyckeln. Det vore ett avgörande
  bevis. Metoderna för att verifiera reproducerbara byggen kan då användas
  för att jämföra de två APK-filerna, som återigen bara ska skilja sig åt i
  signaturen.
* Ingen är ”född vis” – vi lär oss alla hela livet (”den som slutar vara
  student har aldrig varit student”). Så visst, det här är illa och du
  kanske skäms. Men det visar karaktär och skapar förtroende att stå för
  sina misstag och erkänna dem. Då vet människor att du inte försöker lura
  dem och att de kan tro på dig.
