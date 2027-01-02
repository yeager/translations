---
layout: page
title: 'Skapa ett F-Droid-appförråd'
---

* Ta inte bort den här raden (den visas inte)
{:toc}

F-Droid.org är standardförrådet för paket i F-Droid-klienten, men det finns
andra möjligheter. Vem som helst kan skapa ett eget förråd och användarna
kan styra vilka förråd klienten använder, även stänga av standardförrådet på
f-droid.org. Modellen är delvis hämtad från distributionen [Debian
GNU/Linux](https://www.debian.org). Precis som med Debian och Ubuntu kan du
skapa egna förråd som alla kan använda. Anpassade förråd behöver inte ens
bygga APK-filerna, utan kan vara ”enkla binärförråd” med valfria APK-filer.


## Översikt

Om du vill underhålla ett enkelt binärförråd med APK-filer och paket som
hämtats från andra håll är processen enkel:

1. [Konfigurera serververktygen](../Installing_the_Server_and_Repo_Tools)
2. Skapa en katalog som heter _fdroid_ och kör sedan `fdroid init` i
   katalogen för att generera signeringsnyckeln som identifierar just ditt
   förråd.
3. Du kan vid behov redigera _config.yml_ som du vill. Det finns detaljerade
   exempel i
   [examples/config.yml](https://gitlab.com/fdroid/fdroidserver/-/blob/master/examples/config.yml)
4. Skapa en katalog som heter _repo_ inuti _fdroid_ och lägg APK-filerna
   där.
5. Kör `fdroid update`.
6. Om verktyget rapporterar att metadatafiler saknas kan du skapa dem i
   katalogen `metadata` och köra det igen.
7. För att förenkla arbetet med metadatafiler kan du köra `fdroid update`
   med alternativet `-c`. Det skapar enkla mallar för de metadatafiler som
   saknas. Sedan kan du redigera dem och fylla i uppgifterna.
8. Om du har ändrat något kör du sedan `fdroid update` igen.
9. När du kör `fdroid update` läggs katalogen _icons_ till i
   förrådskatalogen och förrådets indexfiler skapas, exempelvis _index.xml_
   och _index.jar_. __Obs! Läs [Konfiguration för verklig
   drift](#real-world-setup) nedan för att göra processen säker!__
10. Publicera innehållet i katalogen _repo_ på webbservern, eller ange
    `serverwebroot` i _config.yml_ och kör sedan `fdroid deploy`.

Processen ovan skapar en katalog som heter _repo_. För att göra den
tillgänglig behöver du bara överföra den till en HTTP-server, helst en
HTTPS-server.

En del information om apparna och deras versioner hämtas direkt från
APK-filerna, men det mesta kommer från motsvarande fil i katalogen
_metadata/_. [Metadatafilen](../Build_Metadata_Reference) som omfattar ALLA
versioner av en viss app heter _package.id.yml_, där package.id är paketets
unika identifierare. Alla byggmetadatafält är relevanta för binära APK-filer
utom posterna `Builds:`, som bör utelämnas.


## Så skapar du ett lokalt demonstrationsförråd

Det här är en fullständig guide för att skapa ett eget förråd där du vill
vara värd för det. Du behöver använda terminalen men behöver inga
expertkunskaper. Först går vi igenom hur du skapar ett testförråd som inte
är särskilt säkert. Sedan skapar vi ett förråd för verklig drift med
signeringsnyckeln på en annan dator än den publika webbservern. Innan du
börjar behöver du [verktygen i
`fdroidserver`](../Installing_the_Server_and_Repo_Tools) och en
webbserver. Här använder vi _nginx_ eftersom det är resurssnålt, men du kan
använda en annan webbserver som du redan har igång.

```bash
sudo apt-get install nginx
```

I den här guiden skapar vi ett ”enkelt binärförråd” för en samling
APK-filer. Förrådet läggs i den rekommenderade underkatalogen _fdroid/_. Då
får `fdroid`-verktyget en egen arbetskatalog och förrådets URL visar tydligt
att det är ett F-Droid-förråd. F-Droid-klienten söker också automatiskt
efter ett förråd på sökvägen _/fdroid/repo_ om användaren bara anger
servern, exempelvis ”https://f-droid.org”. Ge din vanliga användare kontroll
över underkatalogen i webbrotkatalogen så att F-Droid-verktygen inte behöver
köras som root. För _nginx_ är webbrotkatalogen _/usr/share/nginx/www_, men
den skiljer sig för andra webbservrar:

```bash
sudo mkdir /usr/share/nginx/www/fdroid
sudo chown -R $USER /usr/share/nginx/www/fdroid
cd /usr/share/nginx/www/fdroid
fdroid init
```

Lägg nu APK-filerna i _/usr/share/nginx/www/fdroid/repo_ så kan du köra
kommandona för att bygga förrådet. Om `fdroid init` inte hittar Android SDK
i _/opt/android-sdk_ eller `$ANDROID_HOME` frågar det efter sökvägen:

```bash
cd /usr/share/nginx/www/fdroid
cp /path/to/\*.apk /usr/share/nginx/www/fdroid/repo/
fdroid update --create-metadata
```

Nu har du ett fungerande F-Droid-förråd! Kom ihåg att det här __bara är en
testkonfiguration__. Fortsätt med [konfigurationen för verklig
drift](#real-world-setup)! Testa ditt nya förråd genom att lägga till det i
F-Droid-klienten på Android-enheten. Det gör du på skärmen __Hantera
förråd__ som finns i menyn. Förrådets URL är datorns värdnamn eller
IP-adress följt av `/fdroid/repo/`, exempelvis
`https://example.com/fdroid/repo/` eller
`http://192.168.2.53/fdroid/repo/`. Du kan tillfälligt avmarkera de
officiella förråden för att lättare se vad F-Droid hittade i det nya
förrådet.

Du kan tillhandahålla förrådet på en valfri URL, men det är vanligt att
använda en URL som slutar med `/fdroid/repo/`. Ett bra skäl är att
F-Droid-klienten registrerar ett intent-filter för sådana URL:er. Om en
användare med F-Droid installerat öppnar en sådan korrekt utformad URL
öppnar enheten därför F-Droid och leder användaren direkt till att lägga
till förrådet.

### Anpassning

Du kan också anpassa förrådet genom att redigera konfigurationsfilen. Använd
en textredigerare för kod, exempelvis `editor
/usr/share/nginx/www/fdroid/config.yml`. I filen kan du ange förrådets namn,
beskrivning, ikon, sökvägar till specifika versioner av byggverktygen,
länkar till en relaterad wiki och om statistik ska sparas. Här är
grundblocket för förrådsbeskrivningen:

```yaml
repo_url = "http://guardianproject.info/fdroid/repo"
repo_name = "Mitt lokala förråd"
repo_icon = "GP_Logo_hires.png"
repo_description = """
Ett lokalt testförråd av Hans-Christoph Steiner <hans@guardianproject.info>.
Det är ett förråd för Guardian Projects appar. """
```

För att lägga in en ikon i förrådet väljer du en PNG-bild. PNG-filen ska
ligga i `/usr/share/nginx/www/fdroid/` och kan heta vad du vill. Som
standard heter den `fdroid-icon.png`. Om du ändrar namnet behöver du
uppdatera `repo_icon` och `archive_icon` i
`/usr/share/nginx/www/fdroid/config.yml`.

En sista säkerhetsanmärkning – den här konfigurationen passar för snabba och
enkla F-Droid-test. För ett verkligt offentligt förråd behövs en säkrare
lösning. Se åtminstone till att _config.yml_ inte är åtkomlig via webben när
du skapar förrådet på plats, eftersom filen innehåller lösenord. Med rätt
filbehörigheter, exempelvis `chmod 0600 config.yml`, kan webbservern inte
läsa _config.yml_.


### Appmetadata

Du kan styra många aspekter av hur en app visas i förrådet genom att
redigera dess metadata. När du kör `fdroid update --create-metadata` skapas
de grundfiler som behövs för ett fungerande förråd. Sedan kan du redigera
dem och lägga till en beskrivning, donationslänkar, ärendehanterare, licens,
startsida med mera. Se [referensen för
byggmetadata](../Build_Metadata_Reference) för mer information om
alternativen.

_CurrentVersionCode_ är ett smidigt sätt att distribuera betaversioner i
samma ström som de fullständiga utgåvorna. Ange den aktuella stabila utgåvan
i _CurrentVersionCode_ och lägg sedan till APK-filer i förrådet. Användarna
uppdateras automatiskt bara till den versionskod du anger. APK-filer med en
nyare versionskod för en viss app installeras inte automatiskt. Användaren
kan i stället se dem i klientens appdetaljvy och installera dem manuellt.


## Konfiguration för verklig drift

Nu när du har ett fungerande förråd är det enkelt att skapa en konfiguration
för verklig drift. Att skapa förrådet på plats som ovan är mycket enkelt och
därför började guiden där. Om förrådet ska vara din huvudsakliga
distributionsplats behöver det dock vara säkrare. Förrådets
signeringsnycklar ska till exempel aldrig finnas på en publik server.

Skapa i stället förrådet på en icke-publik dator, exempelvis din bärbara
dator, och förvara _config.yml_ och nyckellagret bara där. Kom ihåg att
säkerhetskopiera! Använd sedan `fdroid deploy` för att publicera ändringarna
i förrådet på en separat server via SSH. Börja med att skapa ett nytt förråd
från grunden på den icke-publika datorn:

```bash
mkdir ~/fdroid
cd ~/fdroid
fdroid init
cp /path/to/\*.apk ~/fdroid/repo/
fdroid update --create-metadata
emacs config.yml # add the serverwebroot, etc.
fdroid deploy -v
```

Redigera nu _config.yml_ och ange `serverwebroot` i form av en vanlig
SCP-destination. Därefter publicerar `fdroid deploy` via rsync över
SSH. Båda datorerna behöver alltså ha SSH och rsync installerade och
konfigurerade. Du kan också använda en befintlig egen signeringsnyckel i
stället för den som `fdroid init` skapar. Redigera då `repo_keyalias`,
`keystore`, `keystorepass`, `keypass` och `keydname` i
`~/fdroid/config.yml`.

Om förrådet har ett arkiv kan du också konfigurera en omskrivningsregel från
`repo/` till `archive/` i webbservern. Då fortsätter gamla länkar att
fungera när en APK-fil flyttas från förrådet till arkivet. Se [det här
exemplet](https://gitlab.com/fdroid/fdroid-website/-/commit/900ee2a8179f1f3fd33bb37cce21f58ce9dcfb38)
för Apache.

