---
layout: page
title: 'Driva en spegel'
---

F-Droids samling av appar och filer finns på servrar som drivs av projektets
centrala bidragsgivare. Ursprungligen fanns huvudförrådet bara på
[f-droid.org](https://f-droid.org/), men när F-Droid växte kunde
[f-droid.org](https://f-droid.org/) inte längre hantera hela
belastningen. F-Droid stöder nu ”speglar” som replikerar förråden i sin
helhet. För att driva en spegel behöver du en HTTPS-webbserver med en
fullständig kopia av förrådet som synkroniseras med `rsync`.

#### Primära och sekundära speglar

När F-Droid har byggt ett nytt index skickas det direkt till en utvald
uppsättning speglar som kallas ”primära speglar”. De uppdateras alltså
nästan omedelbart. De primära speglarna konfigureras här, se [den senaste
listan](https://gitlab.com/fdroid/web-services/-/blob/master/origin-04-mirror-push.yml):

* ftp.agdsn.de
* ftp.lysator.liu.se
* plug-mirror.rcac.purdue.edu

De övriga speglarna är ”sekundära speglar”. De bör synkroniseras
regelbundet, exempelvis var fjärde timme, från någon av de primära
speglarna. Sekundära speglar har därför vanligtvis en liten
spridningsfördröjning. I praktiken domineras dock tiden mellan två
indexuppdateringar av tiden det tar att uppdatera och bygga apparna, vilket
rör sig om dagar. Genom att begränsa antalet primära speglar hålls
belastningen på _ursprungsservern för f-droid.org_ låg. Det går också att ha
en ”tertiär spegel” som synkroniserar från en sekundär spegel, vilket kan
vara rimligt vid begränsad lokal bandbredd.

Många spegelservrar erbjuder en _rsync_-anslutning. Se till att välja den
spegel som ligger närmast din spegelserver:

{% include running-a-mirror-rsync.html %}

#### Krav

Det finns två officiella delar av F-Droids förråd, ”repo” och ”archive”. Det
är viktigast att spegla ”repo” eftersom det används mycket mer än ”archive”.

För att driva en spegel behövs framför allt mycket diskutrymme och
bandbredd. Bandbreddskraven minskar med varje ny spegel, men diskutrymmet
växer i [rimlig
takt](https://ftp.fau.de/cgi-bin/show-ftp-stats.cgi?statstype=2&what=mirrorsize&mirrorname=fdroid&timespan=-1&graphsize=large&submit=Go%21).

* I mars 2019 krävde huvudförrådet drygt 60 GB diskutrymme för 24 000 filer
  och arkivet 300 GB för 52 000 filer.
* I februari 2024 krävde huvudförrådet 450 GB för 180 000 filer och arkivet
  1,9 TB för 430 000 filer.
* I september 2025 krävde huvudförrådet 675 GB för 189 000 filer och arkivet
  3,78 TB för 538 000 filer.
* Behovet av diskutrymme växer med varje ny apputgåva.

Du kan hitta aktuell information om kraven på diskutrymme genom att köra
följande i terminalen:

```console
$ rsync --dry-run --recursive --stats --human-readable ftp.fau.de::fdroid .
```

När en spegel uppfyller F-Droids krav kan den bli en officiell spegel,
alltså en spegel som F-Droid-klienten använder som standard. För att bli
officiell måste spegeln bland annat ha visat att den är tillförlitlig,
respektera användarnas integritet och ha en bra TLS-konfiguration. Alla
kända speglar följs i
[mirror-monitor](https://fdroid.gitlab.io/mirror-monitor/). Loggarna på
f-droid.org sparas exempelvis i några veckor. De
[bearbetas](https://f-droid.org/2021/03/01/fdroid-metrics-and-clean-insights.html)
för att ta bort alla personidentifierande uppgifter (PII). Därefter sparas
de minimerade, säkra uppgifterna för all framtid. En vanligare
loggkonfiguration för officiella speglar är att spara loggarna i fyra veckor
och sedan radera dem.


#### Konfigurera

Den här guiden förutsätter Nginx med en Debian-baserad distribution och att
du speglar både huvudförrådet och arkivet. Anpassa anvisningarna om du
använder något annat eller inte tänker spegla arkivet. Ersätt också
exempelsökvägarna och domänerna med dina egna.

Om du behöver hjälp med detta kan du [kontakta oss]({{ site.baseurl
}}/about/).

##### 1. Skapa lämpliga kataloger

```console
$ sudo mkdir -p /var/www/fdroid/fdroid/repo
$ sudo mkdir -p /var/www/fdroid/fdroid/archive
$ sudo chown -R www-data.www-data /var/www/fdroid
```

##### 2. Synkronisera förråden

Kör helst dessa kommandon i en terminalmultiplexer, exempelvis `screen`
eller `tmux`, eftersom de tar en stund att slutföra. Med `--info=progress2`
kan du se hur arbetet fortskrider.

```console
$ sudo -u www-data -E /usr/bin/rsync -aHS  --delete --delete-delay --info=progress2 ftp.fau.de::fdroid/repo/ /var/www/fdroid/fdroid/repo/
$ sudo -u www-data -E /usr/bin/rsync -aHS  --delete --delete-delay --info=progress2 ftp.fau.de::fdroid/archive/ /var/www/fdroid/fdroid/archive/
```

##### 3. Skapa ett cron-jobb som håller förråden uppdaterade

Skapa en cron-jobbsfil i `/etc/cron.d`

```console
$ vi /etc/cron.d/fdroid
```

Fyll filen med poster som uppdaterar förråden. Kommandona körs var sjätte
timme, kl. 00.35, 06.35, 12.35 och 18.35. Ändra schemat efter behov.

```
35 */6 * * * www-data /usr/bin/rsync -aHS  --delete --delete-delay ftp.fau.de::fdroid/repo/ /var/www/fdroid/fdroid/repo/
35 */6 * * * www-data /usr/bin/rsync -aHS  --delete --delete-delay ftp.fau.de::fdroid/archive/ /var/www/fdroid/fdroid/archive/
```

##### 4. Konfigurera webbservern

Här är ett exempel på ett serverblock för nginx. Om du använder det ska det
kopieras till _/etc/nginx/sites-available/_ och länkas till
_/etc/nginx/sites-enabled_. Det är viktigt att din URI är `/fdroid/repo` så
att appen automatiskt kan lägga till din spegel.

```
server {
  listen [::]:80 ipv6only=off;

  server_name fdroidmirror.example.com;

  rewrite ^ https://$host$request_uri permanent;
}

server {
  listen [::]:443 ssl http2 ipv6only=off;

  server_name fdroidmirror.example.com;

  root /var/www/fdroid/;

  ssl_certificate /etc/letsencrypt/live/fdroidmirror.example.com/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/fdroidmirror.example.com/privkey.pem;

  # Insert here a TLS config from Mozilla SSL config generator https://mozilla.github.io/server-side-tls/ssl-config-generator/
}
```

##### 5. Testa att spegeln fungerar

Lägg manuellt till spegeln i
[F-Droid-klienten](https://f-droid.org/packages/org.fdroid.fdroid/) för att
testa att den fungerar.

Gå till Inställningar → Förråd, klicka på knappen ”+” och ange sedan förrådets URL manuellt. Använd inte QR-koden:
https://fdroidmirror.example.com/fdroid/repo?fingerprint=43238D512C1E5EB2D6569F4A3AFBF5523418B82E0A3ED1552770ABB9A9C9CCAB

Inaktivera sedan alla andra speglar, dra nedåt för att uppdatera indexet och
bläddra sedan bland apparna för att installera några av dem.

##### 6. Skapa en integritetspolicy

Ta med en integritetspolicy så att användarna förstår vad som händer med
deras metadata när de använder din spegel. Se exempelvis följande:

* FAU: https://ftp.fau.de/datenschutz
* Lysator: https://ftp.lysator.liu.se/datahanteringspolicy.txt
* Purdue PLUG: https://plug-mirror.rcac.purdue.edu/info.html

##### 7. Skicka in spegeln för inkludering

* Förgrena [förrådet för
  spegelövervakning](https://gitlab.com/fdroid/mirror-monitor), lägg till
  spegeln i listan i _README_ och öppna en sammanslagningsbegäran.
* Öppna ett ärende i
  [administrationsförrådet](https://gitlab.com/fdroid/admin) med relevanta
  uppgifter och be att din spegel inkluderas.
* När kärnteamet bedömer att spegeln är tillförlitlig tas den med i den
  officiella listan.

#### Övrigt att tänka på

* Vidarebefordra felmeddelanden från cron-jobb så att du får veta om
  synkroniseringen misslyckas.
* Övervaka diskanvändningen så att utrymmet inte tar slut.
* Övervaka spegeln så att du märker om den går ned, helst genom att
  kontrollera att ett visst nyckelord finns i
  _/srv/mymirror.org/htdocs/fdroid/repo/index-v1.jar_.
* Härda SSH-serverns konfiguration genom att inaktivera
  lösenordsautentisering och installera _fail2ban_.
* Aktivera automatiska säkerhetsuppgraderingar med `apt-get install
  unattended-upgrades` på Debian.

## Driva en primär spegel som tar emot synkronisering via push

Den föredragna konfigurationen är att F-Droid skickar uppdateringar till den
primära spegeln via _rsync_ över _ssh_ med autentisering med SSH-nyckel. Det
fungerar som hos
[Debian](https://www.debian.org/mirror/push_server#sshtrigger), med den
skillnaden att inget skript för närvarande används för `command=""`. I
stället är ett _rsync_-kommando hårdkodat. Det begränsar interaktionen till
det som behöver ske och ger minsta möjliga behörighet.

```
command="rsync --server -logDtpre.iLsfx --log-format=X --delete --delay-updates . /srv/fdroid-mirror.at.or.at/htdocs/fdroid/"
```

Den enda del av kommandot som kan anpassas är den sista sökvägen. Den kan
vara valfri men måste peka på katalogen `/fdroid/` och avslutas med
snedstreck. Om någon av `rsync`-flaggorna ändras slutar synkroniseringen att
fungera.

Som extra försiktighetsåtgärd bör ett separat användarkonto, exempelvis
`fdroid`, ta emot _rsync_/_ssh_-anslutningen. Det bör ha så få behörigheter
som möjligt. Det får absolut inte ha skrivrättigheter till filen
_authorized_keys_, eftersom den som får skrivrättigheter annars kan lägga
till en separat nyckelkonfigurationsrad som kringgår alla begränsningar
där. Det kan ordnas så här:

```console
$ sudo chown root.root /home/fdroid/.ssh /home/fdroid/.ssh/authorized_keys
$ sudo chmod 0755 /home/fdroid/.ssh
$ sudo chmod 0644 /home/fdroid/.ssh/authorized_keys
```
