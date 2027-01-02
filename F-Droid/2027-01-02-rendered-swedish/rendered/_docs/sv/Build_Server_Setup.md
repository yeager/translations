---
layout: page
title: 'Konfigurera byggservern'
---

* Ta inte bort den här raden (den visas inte)
{:toc}

F-Droids byggserver isolerar byggena för varje paket i en ren, isolerad och
säker tillfällig virtuell maskin. Att bygga tusentals appar, särskilt med
automatiserade eller obevakade processer, kan betraktas som riskfyllt ur
säkerhetssynpunkt. Det gäller i ännu högre grad när byggresultaten också
distribueras brett och halvautomatiskt, till exempel med meddelandet att
uppdateringar finns tillgängliga.

Anta att ett källkodsförråd hos ursprungsprojektet har komprometterats. Här
är några saker som en angripare skulle kunna göra i ett sådant läge:

1. Använda anpassade byggsteg för att köra i stort sett vad som helst som
   den användare som utför bygget.
2. Komma åt nyckellagret.
3. Ändra byggda APK-filer eller källkodsarkiv för andra appar i förrådet.
4. Ändra metadata för andra appar i förrådet, inklusive byggskript som också
   kan köra godtycklig kod.

Genom fullständig isolering begränsas följderna åtminstone till den berörda
appen. Byggmiljön är både ny för varje bygge och kastas bort efteråt, och
den är dessutom helt isolerad från signeringsmiljön.

Utöver säkerhetsfrågorna finns appar som har ovanliga krav, till exempel
äldre NDK-versioner. Det vore opraktiskt, eller åtminstone mycket rörigt,
att ändra och återställa SDK på ett system för flera ändamål. I en virtuell
maskin som används en enda gång går det däremot att göra sådana ändringar.

Utöver den uppenbara fördelen med en standardiserad och helt reproducerbar
byggmiljö gör detta det möjligt att anpassa byggmiljöer för särskilda appar.


## Översikt över konfigurationen

Så här konfigurerar du en fungerande byggserver med utgångspunkt i en helt
ren minimal installation av Debian/stable. Den här guiden förutsätter att du
redan har [konfigurerat
_fdroidserver_](../Installing_the_Server_and_Repo_Tools). Det är förmodligen
enklast att tills vidare köra verktygen i _fdroidserver_ direkt från
[git](https://gitlab.com/fdroid/fdroidserver), till exempel
`~/fdroidserver/fdroid build org.adaway`, eftersom skripten för att
konfigurera byggservern ännu inte är redo att paketeras ordentligt. Det
fungerar sannolikt bara på Debian, Ubuntu och andra Debian-baserade
distributioner eftersom F-Droid bara använder Debian i sin
infrastruktur. (Bidrag för andra plattformar är välkomna!).

Grundservern behöver minst Debian/trixie, annars krävs omfattande
anpassningar. Om du kör Ubuntu eller en av dess avknoppningar kan du hämta
paket som saknas i din version, till exempel _vagrant-cachier_, från detta
PPA: <https://launchpad.net/~fdroid/+archive/ubuntu/buildserver/>

Installera först de nödvändiga paketen och skapa en ny användare som ska
köra hela processen, till exempel _fdroid_. Det här är bara paketen som
krävs för alla byggen. För att bygga vissa appar kan du behöva installera
ytterligare paket, till exempel _mercurial_ eller _subversion_. När paketen
är installerade och användaren _fdroid_ har skapats ska inget annat i
processen köras som root eller med _sudo_.

```bash
root:~# apt-get install vagrant git python3-certifi \
        python3-libvirt python3-requestbuilder python3-yaml \
        python3-progress python3-vagrant python3-paramiko python3-pyasn1 \
        python3-pyasn1-modules python3-requests python3-git
        vagrant-mutate vagrant-libvirt ebtables dnsmasq-base \
        libvirt-clients libvirt-daemon-system qemu-kvm qemu-utils
root:~# adduser --disabled-password fdroid
root:~# su fdroid
```

Klona källkoden som användaren _fdroid_:

```bash
fdroid:~$ cd ~
fdroid:~$ git clone https://gitlab.com/fdroid/fdroidserver.git
```

Du måste också se till att miljövariabeln `ANDROID_HOME` är [korrekt
konfigurerad](../Installing_the_Server_and_Repo_Tools#building-apps).

Om du vill kan du lägga till den körbara filen fdroid i din sökväg för att
göra det enklare:

```bash
fdroid:~$ echo "PATH=\$PATH:$HOME/fdroidserver" >> ~/.bashrc
```

Hämta alla apparnas byggmetadata från förrådet _fdroiddata_ …

```bash
fdroid:~/fdroidserver$ cd ~
fdroid:~$ git clone https://gitlab.com/fdroid/fdroiddata.git
fdroid:~$ cp fdroidserver/examples/config.yml fdroiddata/
fdroid:~$ sed -i "s@^[# ]*build_server_always.*@build_server_always: true@" fdroiddata/config.yml
```

## Konfigurera en byggserver

Utöver grundkonfigurationen som beskrivits tidigare tillhandahåller vi en
Debian/bullseye-basavbildning som är kompatibel med Vagrant och heter
”fdroid/bullseye64”.

Vi bygger upp Debian-avbildningarna för Vagrant till vår byggserver från
grunden. Hämtning och verifiering av våra förbyggda Vagrant-avbildningar
sker helt automatiskt. (Om du är intresserad av processen eller vill bygga
upp dem själv bör du läsa [F-Droid Base
Box](https://gitlab.com/fdroid/basebox#fdroid_basebox))


### Skapa F-Droids byggserveravbildning


Skapa en konfigurationsfil för Vagrant som
`~/fdroidserver/buildserver/Vagrantfile.yaml` med följande innehåll:

```
vm_provider: libvirt
```

Skapa sedan byggserverns grundavbildning … Det kan ta lång tid att hämta
basavbildningen och alla SDK-plattformar.

```bash
fdroid:~$ cd fdroidserver
fdroid:~/fdroidserver$ ./makebuildserver --verbose
```

Det tar lång tid och använder mycket bandbredd och diskutrymme. Det mesta
går åt till att installera de delar av Android SDK som behövs för alla
plattformar. Lyckligtvis behöver du bara göra det ibland. När du har en
fungerande byggserveravbildning kan du köra skriptet igen om
bygginstruktionerna ändras, till exempel när paket behöver läggas till. Då
uppdateras den befintliga avbildningen på plats.

När det är klart har du en ny basavbildning som heter ”buildserver” och
används när appar byggs. Nu kan du bygga paket som tidigare, men när du kör
`fdroid build --verbose --server ...` sker appbyggena isolerat i en virtuell
maskin.

Avbildningen har tilldelats ett begränsat antal CPU-kärnor och en begränsad
mängd minne. Du kan ändra detta dynamiskt vid körning genom att redigera
`~/fdroiddata/builder/Vagrantfile`, till exempel med `libvirt.cpus = 6` och
`libvirt.memory = 12288`. Se till att inte överskrida värddatorns gränser,
eftersom den virtuella maskinen då kan tvångsavslutas.

Första gången ett bygge körs skapas en ny virtuell maskin med avbildningen
”buildserver” som bas. En ögonblicksbild av den rena maskinen sparas för
framtida byggen så att de går snabbare. Du kan tvinga fram att
ögonblicksbilden kastas och att allt byggs om från grunden med alternativet:
`fdroid build --resetserver ...`.

### Justera cachningen i makebuildserver (valfritt)

De huvudsakliga SDK- och NDK-hämtningarna cachas automatiskt för att gå
snabbare nästa gång. Det finns däremot inget enkelt sätt att göra detta för
de längre avsnitt som använder SDK:ns `android`-verktyg för att installera
plattformar, tillägg och verktyg. I stället för automatisk cachning kan du
tillhandahålla en förifylld cachekatalog som innehåller både dessa
hämtningar och .tar.gz-filer för alla relevanta tillägg. Om
installationsskripten hittar dem används de i stället för att köra
Android-verktygen. Om du till exempel har
`buildserver/addons/cache/platforms/android-19.tar.gz` används den vid
installation av plattformen android-19 i stället för att hämta den på nytt
med `android update sdk --no-ui -t android-19`. Du kan skapa cachefilerna
för dessa tillägg från en lokal SDK-installation, bland annat dessa:

```bash
cd /path/to/android-sdk/platforms
tar czf android-19.tar.gz android-19
mv android-19.tar.gz /path/to/buildserver/addons/cache/platforms/
```

Om du redan har byggt en byggserver kan du också hämta filerna direkt från
den:

```bash
vagrant ssh -- -C 'tar -C ~/android-sdk/platforms czf android-19.tar.gz android-19'
vagrant ssh -- -C 'cat ~/android-sdk/platforms/android-19.tar.gz' > /path/to/fdroidserver/buildserver/cache/platforms/android19.tar.gz
```

## Köra byggen

När du använder byggservern är det enklast att köra `fdroid` direkt från en
Git-utcheckning av _fdroidserver_. Om du inte redan har installerat och
konfigurerat verktygen i _fdroidserver_ behöver du göra det nu. Följ
anvisningarna här: [Installera server- och
förrådsverktygen](../Installing_the_Server_and_Repo_Tools). Det ger alla
beroenden som krävs för att köra _fdroidserver_ från git.

Nu är du redo att köra byggen. Testa genom att bygga den senaste
F-Droid-versionen:

```bash
fdroid:~/fdroidserver$ cd ~/fdroiddata
fdroid:~/fdroiddata$ ~/fdroidserver/fdroid build org.fdroid.fdroid -l --server
```

## Konfigurera QEMU/KVM/libvirt

Tidigare användes VirtualBox, men virtuella gästmaskiner med QEMU/KVM via
libvirt är fortfarande den rekommenderade konfigurationen eftersom den
används av f-droid.org. För att `vagrant package` ska kunna läsa
libvirt-avbildningarna direkt behöver QEMU i _libvirt_ konfigureras så att
ägare och grupp alltid anges som `libvirt.libvirt`.

```console
root:~# cat << EOF >> /etc/libvirt/qemu.conf
user = "libvirt"
group = "libvirt"
dynamic_ownership = 1
EOF
root:~# service libvirtd restart
```

##### Debian/bullseye och Ubuntu/xenial

```console
root:~# adduser fdroid libvirt
root:~# adduser fdroid libvirt-qemu
```

##### Äldre Debian och Ubuntu

```console
root:~# adduser fdroid libvirtd
root:~# adduser fdroid kvm
```

### Avancerad konfiguration av nästlad KVM:

Det här avsnittet är inte relevant för en normal F-Droid-installation. Om du
vill använda alternativet `fdroid build --server` inuti en KVM-maskin
hjälper det här kapitlet dig att komma igång.

Utgå från följande grundläggande nästling:

```
bare metal host (l0)
\- F-Droid VM (l1)
   \- F-Droid builder VM (l2)
```

Stegen ovan beskriver hur du konfigurerar (l1). _makebuildserver_
konfigurerar (l2).

Kontrollera först om din CPU stöder instruktionsuppsättningen _vmx_ (eller
_svm_ på AMD). Med följande kommando kan du lista uppgifter om processorn:

```bash
root:~# cat /proc/cpuinfo
```

På (l0) måste du kontrollera att nästlad virtualisering är aktiverad:

```bash
root:~# cat /sys/module/kvm_intel/parameters/nested
```

Om nästlad virtualisering inte är aktiverad kan du aktivera den genom att
köra:

```bash
echo "options kvm-intel nested=Y" > /etc/modprobe.d/kvm-intel.conf
```

Du måste starta om för att detta ska få effekt.

Därefter måste du se till att konfigurationen för din virtuella maskin (l1)
vidarebefordrar de CPU-funktioner som krävs för nästling. Öppna
konfigurationen för den virtuella maskinen, _/etc/libvirt/qemu/my-vm.xml_,
och infoga ett cpu-block i domain-taggen. (_virt-manager_ har också ett
gränssnitt för detta.)

```xml
<cpu mode='custom' match='exact'>
    <model fallback='allow'>SandyBridge</model>
    <vendor>Intel</vendor>
    <feature policy='require' name='vmx'/>
</cpu>
```

Den exakta konfiguration som krävs beror på processorn. Du hittar detaljer i
[libvirts handbok](https://libvirt.org/formatdomain.html#elementsCPU). Det
viktiga är att vidarebefordra _vmx_ (eller _svm_ på AMD) till gästsystemet.
