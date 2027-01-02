---
author: eighthave
layout: post
title: 'Integritetsbevarande analys'
---

F-Droid undviker alltid att spåra användare så långt det går. Vi kommer
aldrig att kräva ett konto, och vi har lagt ned mycket [arbete]({{
site.baseurl }}/docs/Security_Model) på att göra det svårt även för servern
_f-droid.org_ att spåra användare. Vi inser också att användningsdata har
ett värde. De kan användas för att visa hur populär en app är och ge
apputvecklare viss återkoppling om vad användarna gillar.

Efter flera år då vi helt gått bort från data, bland annat genom att stänga
av nedladdningsräknare på _f-droid.org_, har vi inlett ett försök att mäta
__användning__ utan att spåra användare. Vi bygger vidare på arbetet från
[Tor
Project](https://gitweb.torproject.org/webstats.git/tree/src/sanitize.py)
och [Guardian
Project](https://guardianproject.info/2017/06/08/tracking-usage-without-tracking-people/).
För det första försöket har vi aktiverat åtkomstloggning på
<https://search.f-droid.org> och <https://mirror.f-droid.org/>. (_Obs!
Sökningen på f-droid.org [skulle kunna
ske](https://gitlab.com/fdroid/fdroid-website/issues/175) helt på
klientsidan med JavaScript. Då når sökningarna aldrig search.f-droid.org och
loggas därför inte._)

En begränsning är att Nginx inte tillåter anpassade tidsformat som Apache
gör. Webbloggarna kommer därför att innehålla exakt datum och klockslag för
varje anrop. Tidszonen nollställs. Råloggarna publiceras inte och kommer att
rensas innan de matas in i ett analyssystem som Matomo/Piwik. Nginx tillåter
inte heller anpassade format för felloggar, så posterna i felloggen
innehåller fullständig information. Felloggarna används därför inte för
analys utan fullständig rensning och sparas bara en kort tid.

## Vår konfiguration

Våra servrar kör Debian, så kommandona här gäller den miljön. Kontrollera
först att Nginx har tillägget ”geoip” installerat. Det gör att Nginx kan
omvandla IP-adresser till landskoder, så att landskoder loggas i stället för
IP-adresser.

```console
# apt-get install libnginx-mod-http-geoip geoip-database
```

Aktivera sedan den anpassade loggningen i _/etc/nginx/nginx.conf_

```conf
geoip_country /usr/share/GeoIP/GeoIP.dat;
log_format privacy '0.0.0.0 - $remote_user [$time_local] "$request" $status $body_bytes_sent "$http_referer" "-" $geoip_country_code';

access_log /var/log/nginx/access.log privacy;
```

Då ser uppgifterna i åtkomstloggen ut så här:

```console
# tail /var/log/nginx/access.log
0.0.0.0 - - [12/Apr/2019:07:01:37 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" PL
0.0.0.0 - - [12/Apr/2019:07:02:27 +0000] "GET /robots.txt HTTP/1.1" 200 24 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:02:27 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:04:08 +0000] "GET / HTTP/1.1" 200 278 "-" "-" BR
0.0.0.0 - - [12/Apr/2019:07:06:41 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:11:45 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" FR
0.0.0.0 - - [12/Apr/2019:07:16:32 +0000] "GET / HTTP/1.1" 200 278 "-" "-" CA
0.0.0.0 - - [12/Apr/2019:07:16:49 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" GB
0.0.0.0 - - [12/Apr/2019:07:19:42 +0000] "GET / HTTP/1.1" 200 278 "-" "-" VN
0.0.0.0 - - [12/Apr/2019:07:20:20 +0000] "GET /robots.txt HTTP/1.1" 200 24 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:21:51 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:26:57 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" DE
0.0.0.0 - - [12/Apr/2019:07:32:01 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" SE
0.0.0.0 - - [12/Apr/2019:07:32:23 +0000] "GET /android-free/repository/sys-img/android/sys-img-9.0.0_r33-sdk.xml HTTP/1.1" 200 904 "-" "-" US
0.0.0.0 - - [12/Apr/2019:07:37:04 +0000] "GET /android-free/repository/ HTTP/1.1" 200 949 "-" "-" DE
0.0.0.0 - - [12/Apr/2019:07:38:55 +0000] "\x03\x00\x00/*\xE0\x00\x00\x00\x00\x00Cookie: mstshash=Administr" 400 173 "-" "-" RU
0.0.0.0 - - [12/Apr/2019:07:39:12 +0000] "GET / HTTP/1.1" 200 278 "-" "-" EC
```
