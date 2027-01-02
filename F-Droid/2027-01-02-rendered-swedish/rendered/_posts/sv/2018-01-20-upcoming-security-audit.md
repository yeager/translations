---
author: eighthave
authorWebsite: https://forum.f-droid.org/u/hans
layout: post
title: 'Kommande säkerhetsgranskning'
---

Vi har inlett arbetet med den andra säkerhetsgranskningen av F-Droids
system. Granskningen utförs av [Radically Open
Security](https://www.radicallyopensecurity.com), en naturlig
samarbetspartner för F-Droid eftersom de delar vårt fokus på fri programvara
och öppna processer. När vi har fått resultaten och åtgärdat eventuella
problem publicerar vi hela den oredigerade granskningsrapporten här. Tack
till [Open Tech Fund](https://opentech.fund) för att de täcker kostnaden för
att anlita granskaren.

Mer information om F-Droids säkerhetsarbete finns i dokumentationen om
[säkerhetsmodellen]({{ site.baseurl }}/docs/Security_Model/).

## Tillbakablick på den första säkerhetsgranskningen

Vi fick en [extern granskning](https://cure53.de/pentest-report_fdroid.pdf)
från Cure53 år 2015, bekostad av [Open Tech
Fund](https://opentech.fund). Det var den första fullständiga
säkerhetsgranskningen av F-Droids centrala säkerhetsrutiner. Utöver kärnan
låg fokus på de nya experimentella funktioner som gjorde F-Droid till ett
öppnare ekosystem och innebar ett steg bort från modellen med en central
server.

Granskningen bekräftade säkerheten i kärndelarna som anges överst på
sidan. Det kan vara svårt att se eftersom rapporten bara behandlade de
sårbarheter som upptäcktes. Granskningen fann kritiska problem på
webbplatsen, i betafunktioner som användaren själv måste aktivera och i
några mindre funktioner som `fdroid import`, som bara används av ett fåtal
personer och aldrig i den centrala infrastrukturen. Problemen på webbplatsen
påverkade aldrig möjligheten att hämta appar via Android-klienten. Viktigast
av allt är att alla säkerhetsproblem åtgärdades. Granskningen visade också
att det är svårt att helt säkra ett system med indata som användarna
skapar. Vi fokuserar på att ta bort allt som öppnar angreppsvägar till
externa datakällor som apparnas källkodsförråd.

Det vanliga sättet att använda F-Droid påverkades inte. När det gäller
_BZ-01-004 Command Injection Flaw_ var installationsmetoden som krävde
root-behörighet till exempel markerad som experimentell, användes inte i
stor utsträckning och togs bort kort efter att rapporten kom
ut. TOFU-problemen _BZ-01-002_ och _BZ-01-003_ gällde aldrig
standardförråden för appar eftersom förrådens nycklar är inbyggda i
klienten.

De allvarliga problemen som påverkade ekosystemet var följande:

* BZ-01-005 App med WES-behörighet kan ersätta APK-filer före installation
  (_åtgärdat_)
* BZ-01-008 Flera XSS-problem i WP-FDroid-insticksmodulen (_vi tog bort
  WordPress helt och webbplatsen genereras nu statiskt med Jekyll_)
* BZ-01-011 Beständig XSS via SVG-uppladdning i MediaWiki (_felet åtgärdades
  i MediaWiki, SVG-uppladdning inaktiverades och öppna wikiregistreringar
  inaktiverades på f-droid.org_)
* BZ-01-014 Fjärrkörning av kod via kommandot fdroid checkupdates i ett
  Git-förråd (_åtgärdat_)

Dessa påverkade bara ett fåtal användare i mindre viktiga roller eller
ingick i betafunktioner som måste aktiveras frivilligt.

* BZ-01-002 TOFU-förfrågningar är för lätta att känna igen och avlyssna
  (_åtgärdat_)
* BZ-01-003 Förrådets fingeravtryck verifieras inte vid den första
  hämtningen (_åtgärdat_)
* BZ-01-004 Brist som tillåter kommandoinjektion vid installation med
  root-behörighet (_endast förrådets utgivare kunde göra detta,
  installationsmetoden som krävde root-behörighet togs bort_)
* BZ-01-012 Körning av godtyckliga kommandon via `fdroid import` och SVN

Följande problem förutsätter alla åtkomst på utvecklar- eller
utgivarnivå. Vi gör inte anspråk på att skydda mot angripare med sådan
åtkomst. Personer i dessa roller kan alltid publicera skadlig kod direkt
utan att behöva ta till komplicerade angrepp.

* BZ-01-007 En skadlig APK via en symbolisk länk kan leda till läsning av
  godtyckliga filer
* BZ-01-013 Möjligt katalogtraverseringsangrepp orsakat av `fdroid import`
* BZ-01-015 Åtkomst till SVN-förråd läcker inloggningsuppgifter till lokala
  processer
* BZ-01-017 Obehörig åtkomst till interna nätverksresurser

PDF-rapporten från Cure53 finns också lagrad på den här webbplatsen som
[pentest-report_fdroid.pdf]({% asset
posts/2018-01-20-upcoming-security-audit/pentest-report_fdroid.pdf %}).
