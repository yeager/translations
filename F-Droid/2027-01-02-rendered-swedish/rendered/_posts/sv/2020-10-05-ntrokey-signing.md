---
author: Bubu
authorWebsite: https://bubu1.eu
layout: post
title: 'Publicera ett F-Droid-förråd med en maskinvarusäkerhetsmodul'
---

Följande handledning handlar om att publicera appar via F-Droid med en
maskinvarusäkerhetsmodul (HSM). Den HSM som används i inlägget är [Nitrokey
HSM2](https://www.nitrokey.com/#comparison). Andra maskinvarutoken bör ha
liknande funktioner, men du måste använda andra kommandon för att
kommunicera med dem.

Att lagra signeringsnycklar i en HSM ger stora säkerhetsfördelar. När en
nyckel har skapats inuti en HSM kan den aldrig hämtas ut i klartext. I
stället skickas de data som ska signeras till modulen, som skapar signaturen
med nyckelmaterialet den har internt. Modulerna har också teknik som skyddar
mot manipulation och gör det mycket svårt att fysiskt extrahera nyckeln.

En signeringsnyckel för en Android-app är en del av appens identitet. Av
säkerhetsskäl kan en uppdatering bara installeras om den nya APK-filen har
signerats med samma privata nyckel som den gamla. Genom att lagra nycklarna
i en HSM säkerställer man att en angripare inte kan stjäla
signeringsnycklarna ens om infrastrukturen komprometteras. Det råder heller
aldrig någon tvekan om huruvida en angripare kan ha fått tillgång till
nycklarna. Den fysiska modulen skulle behöva stjälas, och det märks
åtminstone när det händer. En inkräktare skulle dock fortfarande kunna
använda modulen för att signera skadliga appar.

F-Droid har två signeringssteg. Alla APK-filer och förrådets index
signeras. Helst bör alla dessa nycklar lagras i en HSM.

**Förbehåll:** Jag frågade Nitrokey om de kunde sponsra några Nitrokey HSM så att F-Droids publiceringsflöde kunde fungera med dem. De gick med på att skicka tre och bad mig skriva ett blogginlägg om resultaten.

### Steg 0 – förbered Nitrokey HSM2

Det rekommenderas starkt att initiera Nitrokey med en Device Key Encryption
Key (DKEK) före användning. Det gör att nycklar kan säkerhetskopieras och
återställas på en annan Nitrokey som initierats med samma DKEK om ett
maskinvarufel uppstår. Det krävs också för att importera befintliga
signeringsnycklar till modulen (se nedan).

En stegvis guide till hur detta ställs in och vilka alternativ som finns för
att hantera DKEK-delar och lösenfraser finns
[här](https://github.com/OpenSC/OpenSC/wiki/SmartCardHSM#using-key-backup-and-restore)

Det säger sig självt att du bör förvara DKEK på en mycket säker plats.

### (Valfritt) Steg 1 – importera befintliga signeringsnycklar till HSM

Nitrokey HSM2 kan bara importera nycklar som är ”inkapslade” (krypterade)
med rätt DKEK. För att importera en klartextnyckel från ett Java-nyckellager
måste den därför först kapslas in manuellt med DKEK. Tillverkaren av
smartkortet inuti Nitrokey-modulerna
([CardContact](http://www.cardcontact.de/)) har ett verktyg som heter
smartcard-shell och kan göra detta. Verktyget är inte särskilt trevligt att
använda. Det är ett Java-gränssnittsverktyg som skriptas med JavaScript. Jag
porterade processen till ett litet Python-verktyg för kommandoraden som
finns [här](https://git.bubu1.eu/Bubu/nitrokeywrapper).

### Steg 2 – konfigurera F-Droid-förrådet

Du bör använda den senaste
[2.0a](https://gitlab.com/fdroid/fdroidserver/-/tags/2.0a0)-versionen av
F-Droid eller installera från Gits master-gren. Några problem med att
använda HSM har nyligen lösts.

Initiera ett nytt förråd enligt följande för att skapa de
konfigurationsfiler som behövs för att använda F-Droid med en HSM

```bash
$ fdroid init --keystore NONE  # NONE innebär att ett HSM-nyckellager används
```

Därefter måste du åtminstone ändra `keystorepass` i *config.py* till
PIN-koden för Nitrokeys smartkort. Om du har importerat en befintlig
signeringsnyckel för förrådet måste den anges som `repo_keyalias`. Annars
kan du skapa en ny nyckel direkt i HSM:en (ändra `keydname` så att
certifikatuppgifterna passar ditt förråd).

```bash
$ fdroid update --create-key  # Det här tar en stund...
```

### Steg 3 – signera en app och publicera ett index

Från och med nu bör allt fungera som vanligt så länge Nitrokey är ansluten
till datorn. F-Droid använder den automatiskt när appar signeras med `fdroid
publish` och när ett signerat förrådsindex skapas med `fdroid update`.

### Hur blir det med signering av många appar?

Nitrokey HSM2 har begränsat utrymme för signeringsnycklar och kan lagra upp
till 38 RSA-nycklar på 2 048 bitar. Det finns en [pågående
sammanslagningsförfrågan](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/783)
som använder funktionen för inkapslade nycklar för att bara läsa in apparnas
signeringsnycklar i HSM:en vid behov. Det gör det möjligt att använda ett
obegränsat antal olika nycklar med en enda Nitrokey. (Stort tack till [Jason
Donenfeld (zx2c4)](https://www.zx2c4.com/) för idén!)
