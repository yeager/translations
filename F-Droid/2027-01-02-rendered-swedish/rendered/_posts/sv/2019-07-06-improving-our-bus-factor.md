---
author: F-Droid
layout: post
title: 'Fler som kan ta över underhållet'
---

”Bussfaktor” (bus factor) är ett viktigt mått på hur motståndskraftigt ett
projekt för fri programvara är, även om tanken bakom är ganska
makaber. F-Droid har vuxit från en enmansinsats till ett gemensamt arbete
för en hel gemenskap. Det finns mycket mer arbete än en person kan
utföra. Viktig infrastruktur behöver underhållas av olika personer för att
hela projektet ska vara motståndskraftigt och ägas av gemenskapen.

Som ett led i detta har vi en ny värd för en viktig del av
infrastrukturen. Webbplatsens bygg- och driftsättningsprocess drivs nu av
[Nick Merrill](https://en.wikipedia.org/wiki/Nicholas_Merrill) på [Calyx
Institute](https://www.calyxinstitute.org/) på Island. Det är svårt att
hitta en bättre kombination för ett projekt som värnar om integritet. Nick
använder F-Droid och Calyx Institute bygger internettjänster med så starkt
integritetsskydd som möjligt, där F-Droid är en viktig del. Nick kämpade
också mot en hemlig order från USA:s regering och [vann i federal
domstol](https://en.wikipedia.org/wiki/Doe_v._Ashcroft) efter elva års
mödosamma rättsprocesser. Island är dessutom en av de bästa platserna för
att driva internettjänster som kräver starkt integritetsskydd.

## Tekniska detaljer

För ett par år sedan gjorde vi om webbplatsen så att F-Droid-bidragsgivare
kunde översätta den till valfritt språk. Nu finns 15 språk tillgängliga och
[många fler på gång](https://hosted.weblate.org/projects/f-droid/website/).

Utan att vi insåg det då verkar vi ha skapat den största webbplatsen som
genereras med en statisk webbplatsgenerator (SSG). Den har vid tiden för
artikeln omkring 30 000 sidor
([staging.f-droid.org](https://staging.f-droid.org) har 75 000 sidor!), och
vi har inte hittat någon större Jekyll-webbplats. Det gör att bygg- och
driftsättningsprocessen kräver mycket resurser och kan ta lång tid. Den har
också visat sig vara något instabil, främst eftersom den använder så mycket
RAM och processorkraft.

Konfigurationen av den nya driftsättningsservern är helt skriptad med
Ansible och körs på en vanlig Debian-server. Om den nuvarande servern av
någon anledning går sönder kan vi därför enkelt återskapa den. Det höjer
också projektets bussfaktor, eftersom vem som helst kan återskapa hela
driftsättningsmiljön om de nuvarande underhållarna försvinner.

## Bidrag välkomnas!

En sista sak. Om du någon gång har undrat varför någon del av F-Droid inte
fungerar så bra som den borde är svaret troligen att F-Droid behöver fler
bidragsgivare! Den nya driftsättningsservern är ett utmärkt exempel på något
som vem som helst hade kunnat utveckla oberoende av de nuvarande
bidragsgivarna. Hela webbplatsen är fri programvara och offentligt
tillgänglig, så vem som helst kan komma åt alla delar för att bygga en
komplett, fungerande kopia av den riktiga webbplatsen.
