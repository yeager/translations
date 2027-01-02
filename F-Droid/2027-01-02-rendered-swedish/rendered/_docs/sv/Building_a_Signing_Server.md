---
layout: page
title: 'Bygga en signeringsserver'
---

Androids modell för APK-signering förutsätter att signeringsnyckeln är
densamma under appens hela livstid. Det framgår av den rekommenderade
livslängden för en Android-signeringsnyckel, [över 20
år](https://developer.android.com/studio/publish/app-signing.html#considerations).
Dessutom är det svårt att [flytta en app till en ny
nyckel](https://guardianproject.info/2015/12/29/how-to-migrate-your-android-apps-signing-key/).
Eftersom signeringsnyckeln är avgörande för att hindra APK-filer från att
utge sig för att vara andra måste Androids signeringsnycklar förvaras säkert
under hela appens livstid.

Signeringsnycklar för F-Droid-förråd följer en liknande modell:
Signeringsnyckeln är avgörande för att säkert identifiera ett
F-Droid-förråd. Därför gäller samma överväganden för dessa nycklar som för
APK-signering. Det ger också praktiska fördelar. Eftersom förrådets signatur
garanterar integriteten hos indexfilen och APK-filerna kan filerna levereras
på det sätt som är lämpligast. F-Droid-klienten, publiceringsprocessen för
_f-droid.org_ och Repomaker verifierar automatiskt deras integritet.

Det innebär att säkerhetsansvaret flyttas från den publika webbservern på
nätet till en privat signeringsdator. Bara att hålla datorn utom offentlig
insyn förbättrar säkerheten avsevärt. Det finns flera ytterligare åtgärder
som kan förbättra signeringsprocessens säkerhet. Här följer några metoder,
från den enklaste med lägst säkerhet till säkrare lösningar som kräver mer
arbete att sätta upp och driva. Signering kräver inte mycket resurser, så
vilken dator som helst fungerar, även en enkel tio år gammal bärbar
dator. Vi rekommenderar en minimal installation av
[Debian](https://www.debian.org) och att datorn byggs upp på nytt från
grunden.


### Automatiserad signeringsserver med HSM

För helt automatiserad signering måste datorn som sköter signeringen vara
ansluten till nätet och igång. Helst skulle datorn sakna
fjärråtkomst. Åtminstone bör fjärråtkomsten kontrolleras och övervakas
mycket noga. En bärbar dator är lätt att arbeta med även när fjärråtkomst är
avstängd, eftersom den har inbyggt tangentbord och bildskärm. Om
fjärråtkomst behövs fungerar en enkel dator bra. En hårdvarusäkerhetsmodul
(HSM) för lagring av nycklarna hindrar att de stjäls om servern utsätts för
intrång. En angripare skulle bara kunna köra signeringsprocessen på den
servern.

Helst skulle datorn bara vara tillgänglig via Tor. Det döljer serverns
fysiska plats och trafiken för nätverket. Det gör det mycket svårare för
angripare att hitta själva datorn att angripa.

För HSM rekommenderar vi maskinvara från
[Nitrokey](https://www.nitrokey.com/), eftersom deras programvara och
maskinvara är fria och de erbjuder många alternativ. Använd en separat dator
för att lägga signeringsnycklarna på en HSM. En bra HSM för en
granskningslogg över antalet utförda signeringar. Uppgifterna kan användas
för automatisk granskning som slår larm om för många signeringar har gjorts.

Ett annat alternativ är Sigul, en lösning från
[Fedora](https://pagure.io/sigul) som [omfattar tre
datorer](http://www.devops-blog.net/koji/gpg-signing-rpms-with-sigul-signing-server-koji-integration).


### En enkel bärbar dator enbart för signering

Börja med en bärbar dator som kan rensas och byggas upp på nytt från
grunden. Det viktigaste är att bara nödvändig programvara är
installerad. Installera till exempel ingen webbläsare alls, eftersom den är
den vanligaste angreppsvägen. Programvara för fjärråtkomst, till exempel SSH
eller VNC, ska varken installeras eller konfigureras. För att signera appar
och förråd tar någon fram datorn, ansluter den till nätverket och kör
signeringen. Resultaten kan sedan publiceras via nätverksanslutningen. När
signeringen är klar kan datorn stängas av, kopplas från och förvaras på en
säker plats.

Detta kan automatiseras ganska långt med egna skript. Den som kör processen
behöver bara ta fram datorn, ansluta och starta den, vänta tills processen
är klar och sedan ställa undan allt igen.


### Helt frånkopplad signeringsdator med USB-minnen

Processen bygger på samma enkla, avskalade bärbara dator som i föregående
exempel. Den här gången bör dock all nätverksåtkomst vara helt avstängd före
installationen. På många bärbara datorer är det till exempel enkelt att
fysiskt ta bort Wi-Fi-kortet. Därför är det lämpligt att använda en dator
utan Ethernet-uttag, eftersom dessa vanligen inte kan tas bort. Annars kan
det räcka att spärra alla kärnmoduler som rör nätverk. Eftersom datorn är
helt frånkopplad är det extra arbetet med en HSM inte lika viktigt, men det
kan heller inte skada att använda en.

Hämta hela ”CD”- eller ”DVD”-avbildningen av Debian för installationen. Se
till att [verifiera](https://www.debian.org/CD/verify) GPG-signaturerna och
SHA-256-kontrollsummorna. För att uppdatera den frånkopplade datorn behövs
en lösning med ”[apt
offline](https://www.debian.org/doc/manuals/apt-offline)”.

För extra försiktighet bör all programvara som används
verifieras. Chromebooks är trevliga, billiga bärbara datorer som kör Linux
direkt. De använder också Coreboot för BIOS.

* Köp en dator direkt i butik med kontanter och undvik att få den levererad,
  särskilt över landsgränser
* Köp en Debian-kompatibel
  [Chromebook](https://www.chromium.org/chromium-os/developer-information-for-chrome-os-devices/acer-c720-chromebook)
  med löstagbar Wi-Fi-maskinvara som inte behöver binära blobbar
* Installera en reproducerbart byggd Coreboot-binärfil
* Installera från en reproducerbart byggd Debian-avbildning och radera
  Chrome OS helt
  

## Den fysiska miljön

Det sista att överväga är den fysiska plats där signeringen sker och där
viktig utrustning förvaras. Signeringsmiljön måste vara fysiskt
säker. Annars går det inte att hindra att bärbara datorer eller HSM:er
försvinner eller används för att signera olämpligt innehåll. För
frånkopplade datorer är ett låst rum en bra början. För en nätansluten dator
kan den fysiska platsen döljas för nätverksobservatörer genom att låta all
nätverkstrafik och fjärråtkomst gå via Tor.

För signeringsnycklar med hög risk är det viktigt med flera försvarslager:

* Begränsad fysisk åtkomst till HSM:er eller smartkort
* Övervakningskameror
* Säkerhetsvakter på plats
* Loggning av besökare
* Ett säkerhetsskåp som står emot verktyg för nätanslutna
  kodsigneringsservrar

Signeringsservern bör vara fysiskt skild från resten av
infrastrukturen. Loggarna, datorn och nätverket bör också granskas
regelbundet.


## Svåra beslut

Helst skulle man införa alla dessa åtgärder, men var och en av
säkerhetsåtgärderna medför svårigheter, kostnader och ökad komplexitet. De
kan också försena arbetet med att få ut regelbundna uppdateringar. Det finns
alltså risker med alltför strikta säkerhetsregler, precis som det finns
risker med otillräckliga regler.
