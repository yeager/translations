---
layout: page
title: 'Installera server- och förrådsverktygen'
---

Verktygen i [fdroidserver](https://gitlab.com/fdroid/fdroidserver) ger dig
allt du behöver för att sätta upp och underhålla egna förråd, driva en
F-Droid-byggserver och till och med stå värd för en egen webbplats som
f-droid.org. F-Droids utvecklare arbetar främst med Debian, Arch och Ubuntu,
så dessa plattformar har för närvarande bäst stöd.

Om du vill skapa och underhålla en egen samling appar och medier från
kommandoraden sätter du upp ett F-Droid-förråd med verktygen i
_fdroidserver_. För en fullständig byggserver, se [Konfigurera
byggservern](../Build_Server_Setup).

* Ta inte bort den här raden (den visas inte)
{:toc}


## Debian/Ubuntu/Mint med flera

F-Droid-verktygen, även kallade _fdroidserver_, kan installeras från
operativsystemets vanliga paketförråd. På Debian-baserade system bör detta
räcka för att installera grunduppsättningen av F-Droid:

```bash
sudo apt-get install fdroidserver
```

Det är dock vanligt att versionen av _fdroidserver_ i det vanliga
paketförrådet är inaktuell.

### Hämta en nyare version

En nyare version av _fdroidserver_ kan finnas i F-Droids PPA eller i
operativsystemets _backports_-förråd.

* Ubuntu/Mint: använd [F-Droids
  PPA](https://launchpad.net/~fdroid/+archive/fdroidserver/+packages)
  (fingeravtryck: `9AAC 2531 93B6 5D4D F1D0 A13E EC46 32C7 9C5E 0151`):

  ```bash
  sudo add-apt-repository ppa:fdroid/fdroidserver
  sudo apt-get update
  sudo apt-get install fdroidserver
  ```

* Debian: [konfigurera först
  backports](http://backports.debian.org/Instructions/#index2h2) och ersätt
  sedan ”bookworm” med din Debian-utgåva:

  ```bash
  apt-get install -t bookworm-backports fdroidserver
  ```

## Fedora/Arch Linux

Eftersom paketen i dessa distributioner kan vara nyare än de officiella på
PyPI kan du kringgå problem med att lösa beroendena genom att installera
beroendena i en separat virtuell miljö:

```bash
python3 -m venv env
source env/bin/activate
pip install -e .
```

## Guix

Verktygen finns också i Guix huvudkanal. Installera med:

```
guix install fdroidserver
```

## Homebrew

Se [Homebrews formel](https://formulae.brew.sh/formula/fdroidserver) för mer
information.

```bash
brew install fdroidserver
```

## Windows Subsystem for Linux

Från och med Windows 10 ”Anniversary Update” kan du [aktivera en
Ubuntu-miljö](https://msdn.microsoft.com/en-us/commandline/wsl/install_guide)
som körs i Windows och kallas ”Bash on Windows”, ”Ubuntu on Windows” eller
”Windows Subsystem for Linux”.

1. [Konfigurera Windows Subsystem for
   Linux](https://msdn.microsoft.com/en-us/commandline/wsl/install_guide)
2. Installera *fdroidserver* från [F-Droids
   PPA](https://launchpad.net/~fdroid/+archive/fdroidserver/+packages)
   (fingeravtryck: `9AAC 2531 93B6 5D4D F1D0 A13E EC46 32C7 9C5E 0151`)
   genom att köra följande i Bash-fönstret:

```bash
sudo add-apt-repository ppa:fdroid/fdroidserver
sudo apt-get update
sudo apt-get install fdroidserver
```


## Cygwin

1. Lägg till Java i PATH:
   <http://www.kingluddite.com/tools/how-do-i-add-java-to-my-windows-path>
2. Installera Cygwin <https://www.sourceware.org/cygwin/>
3. Installera följande paket i Cygwin: *gcc-core git openssh python3
   python3-imaging python3-paramiko python3-requests python3-setuptools
   rsync wget*
4. Öppna ett Bash-skal i Cygwin och kör `pip install fdroidserver`

Konfigurera sedan förrådet

```bash
export ANDROID_HOME=/cygdrive/c/path/to/android-sdk
fdroid init   # the keystore gen will fail
```

När du har kört `fdroid init` måste du ange Windows-sökvägen till din
nyckellagring i _config.yml_. Det går också att installera _fdroidserver_ i
en virtuell miljö med _virtualenv_ och _pip_.


## Körbar Docker-avbildning (alla plattformar)

Om du redan använder körbara Docker-avbildningar är det enklast att köra
_fdroidserver_ med vår [körbara
avbildning](https://gitlab.com/fdroid/docker-executable-fdroidserver)


## Installera den senaste koden (alla plattformar)

Det enklaste sättet att installera fdroidserver-verktygen från källkod är
att använda virtualenv och pip. Kontrollera först att Python 3-versionen av
_virtualenv_ eller _venv_ är installerad. Den bör ingå i operativsystemets
Python-distribution eller finnas via exempelvis dnf, yum, pacman, emerge,
Fink, MacPorts eller Brew. Så här installerar du _fdroidserver_ i en
virtuell Python-miljö:

```bash
python -m venv fdroidserver-env
. fdroidserver-env/bin/activate
pip install git+https://gitlab.com/fdroid/fdroidserver.git
```

Du hittar varianter av detta i CI-testerna
https://gitlab.com/fdroid/fdroidserver/blob/master/.gitlab-ci.yml


## Bygga appar

För att bygga appar med F-Droid måste Java och hela Android SDK vara
installerade. Processen utvecklas för närvarande bara på GNU/Linux, men vi
välkomnar kodändringar som får den att fungera på macOS och Windows. Om du
bara vill skapa F-Droid-förråd av apk-filer som du redan har, eller inte vet
vad detta innebär, kan du hoppa över avsnittet.

För att bygga Android-appar med verktygskedjan i _fdroidserver_ måste Java,
Android SDK och några andra nödvändiga verktyg vara installerade. Bara
[delar av Android
SDK](https://qa.debian.org/developer.php?email=android-tools-devel%40lists.alioth.debian.org)
finns i Debian, så du måste installera Android SDK och dess beroenden
manuellt. _Android SDK-verktygen innehåller vissa 32-bitars binärfiler, så
även 64-bitarssystem behöver dessa i386-bibliotekspaket._ F-Droids verktyg
använder Android SDK för att bygga och undersöka appar, så det måste vara
installerat och konfigurerat innan du använder _fdroidserver_.

[Installera Android
SDK](https://developer.android.com/sdk/index.html#downloads) och kontrollera
att miljövariabeln `ANDROID_HOME` är rätt inställd. Kontrollera den hämtade
filen. Du kan jämföra SHA-1-kontrollsumman med den på Googles
nedladdningssida.

```bash
$ sudo apt-get install fdroidserver
$ mkdir ~/android-sdk-linux
$ cd ~/android-sdk-linux
$ wget https://dl.google.com/android/repository/commandlinetools-linux-6858069_latest.zip
$ echo "87f6dcf41d4e642e37ba03cb2e387a542aa0bd73cb689a9e7152aad40a6e7a08  commandlinetools-linux-6858069_latest.zip" | sha256sum -c
commandlinetools-linux-6858069_latest.zip: OK
$ unzip commandlinetools-linux-6858069_latest.zip
$ export ANDROID_HOME="$HOME/android-sdk-linux"
$ ./cmdline-tools/bin/sdkmanager --sdk_root="$ANDROID_HOME" platform-tools "build-tools;30.0.3"
```

Obs! Om Android Studio är installerat har du redan Android SDK. Det bör
finnas i `~/Android/Sdk` i stället för `~/android-sdk-linux`. Du hittar
platsen genom att öppna Tools→SDK Manager i Android Studio.

Så här lägger du till inställningarna permanent i skalet:

```bash
$ echo export ANDROID_HOME=$ANDROID_HOME >> .bashrc
```

## Bygga alla appar från f-droid.org

För att bygga alla appar som ingår på f-droid.org behövs betydligt fler
programvarupaket:

* alla SDK-plattformar som apparna du vill bygga kräver
* alla Debian-paket som behövs för varje appbygge (Maven, Ant med flera)
* alla verktyg för versionshantering av källkod (Git, Subversion, Mercurial
  med flera)
* alla versioner av Android NDK som apparna använder

För att dessutom bygga appar på samma sätt som på f-droid.org krävs hela
[konfigurationen av byggservern](../Build_Server_Setup). Det är en säkrare,
produktionsklar konfiguration som kräver en hel del mer arbete och
resurser. [Skripten för att förbereda
byggservern](https://gitlab.com/fdroid/fdroidserver/tree/master/buildserver/)
ger en bra överblick över allt som behövs.

Om du vill skapa egna officiella utgåvor med F-Droid-verktygen behöver du
också konfigurera [signeringsprocessen](../Signing_Process).


## Proprietära och ofria bibliotek

Google tillhandahåller Android SDK under en proprietär licens. De nödvändiga
byggverktygen, SDK-plattformarna, stödbiblioteket och vissa andra
komponenter omfattas dock av Apache-licensen och har tillgänglig källkod.

Googles API:er, som används för att bygga appar med Google Maps, är
kostnadsfria i den mån biblioteket är förinstallerat på enheten. Google Play
Services, Google Admob, GCM och många andra tredjepartsbibliotek är
proprietära och kan inte ingå i F-Droids
huvudförråd. [MicroG-projektet](https://microg.org) utvecklar fria
ersättningar för några av Googles mest använda proprietära bibliotek.
