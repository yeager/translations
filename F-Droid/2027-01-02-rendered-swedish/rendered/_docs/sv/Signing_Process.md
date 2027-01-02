---
layout: page
title: Signeringsprocessen
---


Kryptografiska signaturer med publika och privata nyckeldelar är centrala
för [hur F-Droid](../Security_Model) tillhandahåller säker
appdistribution. Du behöver signeringsnycklar för att skapa egna utgåvor med
F-Droids verktyg. Tänk noga på var nyckelfilerna finns, hur de skyddas och
om de är säkerhetskopierade. Nycklarna måste förbli säkra under hela
livslängden för ett F-Droid-förråd eller en Android-app. Signeringsnyckeln
är central för både Android-appens och F-Droid-förrådets identitet, så
förvara nycklarna säkert och säkerhetskopiera dem ordentligt! Observera
också att Googles anvisningar för att [skydda dessa privata
nycklar](https://developer.android.com/studio/publish/app-signing.html#secure-key)
bara omfattar de minsta nödvändiga åtgärderna.

Två slags signering ingår i driften av ett förråd:

-   signering av själva förrådsindexet
-   den vanliga processen för Androids APK-signering

### Signering av förrådsindexet

När du konfigurerar förrådet bör ett av de första stegen vara att skapa en
signeringsnyckel för förrådets index. Då skapas också ett nyckellager,
alltså filen som innehåller signeringsnycklarna.

`fdroid init` skapar automatiskt en ny signeringsnyckel för ett
F-Droid-förråd. Du kan också skapa nycklar manuellt på samma sätt som när du
skapar [Androids
signeringsnycklar](https://developer.android.com/studio/publish/app-signing.html#signing-manually),
med ett kommando som detta:

```bash
keytool -genkey -v -keystore my.keystore -alias repokey \
  -keyalg RSA -keysize 2048 -validity 10000
```

Ersätt `my.keystore` ovan med namnet på nyckellagerfilen som ska skapas och
”repokey” med ett namn som identifierar förrådsindexets nyckel. Du får ange
ett lösenord för nyckellagret och ett för nyckeln. De bör vara
olika. Däremellan får du ange identifierande uppgifter som läggs in i
certifikatet.

De två lösenorden du har angett sparas i _config.yml_ som `keystorepass`
respektive `keypass`. Sökvägen till nyckellagerfilen anges i `keystore` och
aliaset du valde för nyckeln anges i `repo_keyalias` i samma fil.


### APK-signering

F-Droids verktyg kan automatiskt skapa och hantera APK-signeringsnycklar för
varje app som de underhåller. När signeringen av förrådsindexet är
konfigurerad återstår bara att ange samma identifierande uppgifter som
tidigare i fältet _keydname_ i _config.yml_ för att paketsigneringen ska
fungera. En ny nyckel skapas med dessa uppgifter för varje app som byggs. Om
en viss app kräver en särskild nyckel kan du åsidosätta detta med
inställningarna _keyaliases_.

För att konfigurera `fdroid publish` gör du följande på den dator dit du
kopierar APK-filerna och där du kör `fdroid update`. Ange först _keydname_ i
_config.yml_, ungefär så här:

```python
keydname = "CN=example.com, O=Example Ltd, C=UK"
```

Skapa en katalog som heter _unsigned/_ bredvid katalogerna _metadata/_ och
_repo/_. Kör sedan dessa kommandon för att flytta APK-filen på plats med ett
nytt namn baserat på _Application ID_ och _Version Code_:

```console
$ cd /path/to/repobasedir
$ touch metadata/com.example.app.yml
$ mkdir unsigned
$ cp /path/to/app-release-unsigned.apk unsigned/com.example.app_1234.apk
$ fdroid publish --verbose
$ fdroid update --verbose
$ fdroid deploy --verbose
```


### Paketsignering

Alla paket som byggs eller distribueras med F-Droids verktyg kan också
PGP-signeras med [GnuPG](https://gnupg.org). Det gäller allt från APK-filer
till mediefiler. Processen körs med `fdroid gpgsign`. Lägg till `gpghome`
och `gpgkey` i _config.yml_ för att konfigurera den. Mer information finns i
_examples/config.yml_.


### Maskinvarusäkerhetsmoduler

Maskinvarusäkerhetsmoduler (HSM) är särskilt utformad maskinvara för säker
lagring och användning av kryptografiska nycklar. Privata nycklar kan bara
skrivas till lagringen. En privat nyckel kan skrivas till HSM:n men aldrig
läsas ut. _fdroidserver_ har stöd för att använda HSM:er för förrådets
signeringsnycklar.

För information om hur du konfigurerar ett F-Droid-förråd för en HSM, se
avsnitten om ”smartcard” i _examples/config.yml_, särskilt `keystore` och
`smartcardoptions`. Troligen behöver
[OpenSC](https://github.com/OpenSC/OpenSC) konfigureras som
PKCS11-leverantör för
Java. [_hsmwiz_](https://github.com/johndoe31415/hsmwiz) är ett enklare sätt
att arbeta med smartkortsbaserade HSM:er som Nitrokey HSM. Både OpenSC och
_hsmwiz_ finns i Debian.

Mer ingående information finns här:

* Exempel på konfigurationsfil för _fdroidserver_:
  [examples/config.yml](https://gitlab.com/fdroid/fdroidserver/-/blob/2.1a0/examples/config.yml#L125)
* [Publicera ett F-Droid-förråd med en maskinvarusäkerhetsmodul]({% post_url
  2020-10-05-ntrokey-signing %})
* [Säkerhet på ett USB-minne – löften och problem med
  maskinvarusäkerhetsmoduler, del
  ett!](https://guardianproject.info/2014/03/28/security-in-a-thumb-drive-the-promise-and-pain-of-hardware-security-modules-take-one/)
