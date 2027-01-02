---
author: F-Droid
layout: post
title: 'Övergång till infrastruktur som kod'
---

Vi har just slutfört övergången till en helt automatiserad konfiguration för ytterligare en central del av vår infrastruktur: ”_originserver_”. Den är värd för alla offentliga filer till webbplatsen och förrådet på f-droid.org. Den ansvarar också för att skicka ut uppdateringar till alla primära speglar. Det är alltså ingen överdrift att säga att _originserver_ är central för vår verksamhet. Ciaran Gultnieks, som grundade F-Droid-projektet, har i det tysta och plikttroget underhållit _originserver_ sedan han först satte upp den för mer än ett decennium sedan. F-Droids användare och gemenskap står i stor tacksamhetsskuld till honom för alla år av troget arbete med att hålla verksamheten i gång i både medgång och motgång.

Det främsta skälet till övergången var att förbättra vår
”[bussfaktor](https://en.wikipedia.org/wiki/Bus_factor)”. F-Droid är
beroende av bidragsgivare för att fungera, men ingen enskild person bör
ensam ansvara för någon central del av infrastrukturen. Vi är fortfarande
ett litet team och fokuserade därför på att förvalta den centrala servern
som ”[infrastruktur som
kod](https://en.wikipedia.org/wiki/Infrastructure_as_code)”. Hela den
centrala webb- och spegelkonfigurationen underhålls nu i Ansible-projekt i
F-Droids GitLab-grupp. Att förvalta serverkonfigurationer som kod har flera
viktiga fördelar:

* Servrarna kan enkelt återskapas av alla som kan köra Ansible.
* Automatiserad serverkonfiguration gör det möjligt att skapa mycket
  detaljerade och anpassade isolerade testmiljöer.
* Tillfälliga instanser underlättar granskning. Alla med tillgång till koden
  kan göra tester.

Detta förbättrar vår ”bussfaktor” avsevärt. Nu kan alla med tillgång till
koden återskapa en kopia av infrastrukturen. F-Droids styrelse kontrollerar
domännamnen och kan därför vid en nödsituation låta domännamnen peka på ny
infrastruktur. Eftersom F-Droid bygger på fri programvara finns det mycket
lite som behöver hållas hemligt, i princip bara de kryptografiska nycklarna
för signering, kryptering och åtkomstkontroll. Dessa nycklar kan återskapas
och konfigureras där de behövs, till exempel på speglar. Data från
f-droid.org kopieras till många speglar runt om i världen. Webbplatsen och
förrådet på f-droid.org skapas dessutom med hjälp av många offentliga
källkodsförråd som apparna byggs från.


## Sista delen – signeringsservern

Det finns en sista produktionsserver som inte underhålls som Ansible-kod:
signeringsservern. Vi avser att så småningom hantera även den som
kod. Konfigurationen är ganska enkel, så en övergång till Ansible har för
närvarande låg prioritet. Den kräver en minimal Debian-installation med
_fdroidserver_ installerad från Git-förrådet. Vi har fått in resten av
verktygen som behövs, till exempel _apksigner_, i Debian, där de underhålls
och är tillgängliga för alla. Om du letar efter ett roligt projekt att bidra
till behöver vi fortfarande ett Ansible-projekt för att skapa en fristående
[signeringsserver]({{ site.baseurl }}/docs/Building_a_Signing_Server/). När
det finns kan vi härda konfigurationen steg för steg.


## Infrastruktur som kod

Här är de centrala servrar som nu hanteras som kod. Alla är ännu inte
offentliga. Vi vill se till att de granskas noggrant före publicering. Hör
av dig om du vill bidra med granskning eller penetrationstestning, så kan vi
ordna det.

* _buildserver_: <https://gitlab.com/fdroid/fdroid-bootstrap-buildserver/>
* _f-droid.org deployserver_:
  <https://gitlab.com/fdroid/fdroid-deployserver/>
* _f-droid.org_: <https://gitlab.com/fdroid/fdroid-http-fronters/>
* _fdroid.link_: <https://gitlab.com/fdroid/fdroid-http-fronters/>
* _fdroidstatus.org_:
  <https://gitlab.com/fdroid/fdroid-statuspage-deployment/>
* _forum.f-droid.org_: <https://f-droid.org/docs/Maintaining_the_Forum/>
* IPFS-server för pinning: <https://gitlab.com/fdroid/ipfs-pinning-server>
* _matrix.f-droid.org_:
  <https://gitlab.com/fdroid/wiki/-/wikis/Internal/Servers#matrixf-droidorg>
* _monitor.f-droid.org_:
  <https://gitlab.com/fdroid/fdroid-monitor-deployment/>
* _search.f-droid.org_:
  <https://gitlab.com/fdroid/fdroid-website-search-deployment/>


F-Droid-gemenskapen arbetar för att ge användarna stöd så öppet och
transparent som möjligt. Det här är ett stort steg mot att F-Droid ska kunna
ställas till svars inför er som litar på att vi tillhandahåller apparna ni
behöver.
