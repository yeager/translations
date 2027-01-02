---
author: eighthave
layout: post
title: 'Sakta men säkert snabbare'
---

Vi har varit lite tysta på vissa fronter den senaste tiden, som här på
bloggen och i sammanslagningsförfrågningarna som väntar på granskning. Vi
strävar efter att hålla användarna informerade och uppskattar alltid bidrag,
även när vi inte kan granska dem direkt. F-Droid startade 2010, så vi har en
del teknisk skuld och kan inte alltid arbeta snabbt. Tack för ert tålamod
när ni bidrar. De goda nyheterna är att vi är upptagna med en hel rad stora
förbättringar som tycks ha sammanfallit. Här är en kort översikt:

* Du kanske har märkt att webbplatsen ibland var riktigt långsam. Vi har
  arbetat för att förbättra det. Sedan vi införde de nya publika
  webbservrarna har vi sett en stor förbättring. Nu får vi också bättre data
  om nätverksanvändning och serverstatus, vilket gör att vi kan felsöka och
  optimera effektivare framöver.

* Vi håller på att slutföra en [stor
  översyn](https://gitlab.com/fdroid/fdroidclient/-/milestones/49) av den
  officiella F-Droid-klienten (tack vare finansiering från [FFDW]({%
  post_url 2022-02-05-decentralizing-distribution %})), inklusive en
  säkerhetsgranskning (tack vare finansiering från
  [NLnet](https://nlnet.nl/project/F-Droid-Trackers/)). Arbetet minskar den
  tekniska skulden avsevärt, rättar många fel, lägger till en omfattande
  testsvit och bör göra det mycket lättare för bidragsgivare att följa
  koden.

* Det finns nya _buildserver_-instanser för bidragsgivare som testar
  appbyggen i produktionsmiljön. Det har påskyndat appgranskningen, särskilt
  för viktiga appar som är komplicerade att bygga, som [Element]({{
  site.baseurl }}/packages/im.vector.app/) och [Jitsi Meet]({{ site.baseurl
  }}/packages/org.jitsi.meet/). Instanserna gör det också möjligt att
  regelbundet skanna hela förrådet efter [ofria
  beroenden](https://gitlab.com/fdroid/fdroidserver/-/issues/1004) som kan
  ha slunkit in.

* Efter att ha använt Ansible-automatiseringen för bidragsgivarnas
  _buildserver_-instanser har vi nu bekräftat att konfigurationen fungerar,
  och vi går över till den även i produktion. Det innebär att vem som helst
  med relativt liten ansträngning kan granska och återskapa
  produktionskonfigurationen.

* Vi sätter upp ny maskinvara för produktionsmiljöns _buildserver_ för att
  möjliggöra [parallellisering]({% post_url
  2022-05-24-buildserver-overhaul-sponsored-by-calyx-institute %}) av
  byggprocesserna.

* Vi håller på att bilda vår nya juridiska person med en egen styrelse.

* Ordna så att fler av F-Droids centrala bidragsgivare får betalt för att
  arbeta med F-Droid.

Och det är bara ett urval av allt som pågår. F-Droid kan röra sig snabbare
med fler bidrag, och vi vill gärna ha era bidrag! Det kan vara allt från
[granska appar](https://gitlab.com/fdroid/rfp/-/issues) och
[sammanslagningsförfrågningar](https://gitlab.com/fdroid/fdroiddata/-/merge_requests)
till att ge sig i kast med att lösa
[problem](https://gitlab.com/groups/fdroid/-/issues/?sort=updated_desc&state=opened&label_name%5B%5D=help-wanted)
och att donera för att [ge fler människor möjlighet att lägga mer tid]({{
site.baseurl }}/donate/) på att förbättra F-Droid.
