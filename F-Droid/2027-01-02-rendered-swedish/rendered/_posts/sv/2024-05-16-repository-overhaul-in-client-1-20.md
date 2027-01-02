---
author: grote
authorWebsite: https://blog.grobox.de
layout: post
title: 'Omfattande översyn av förråd i klientversion 1.20'
---

Sedan [början
2010](https://f-droid.org/2010/10/20/f-droid-repository-alpha.html) har
F-Droid varit ett *förråd* för appar, inte en appbutik. Klienten har [alltid
gjort det möjligt att lägga till
tredjepartsförråd](https://gitlab.com/fdroid/fdroidclient/-/blob/0b71cb7e7331fb73ee762225d0225fd92ce99010/src/org/fdroid/fdroid/ManageRepo.java).
I dag finns [hundratals
förråd](https://forum.f-droid.org/t/known-repositories/721) och vi
[förbättrar](https://gitlab.com/fdroid/wiki/-/wikis/Repository-Management-Overhaul)
hur klienten hanterar dem:

* det officiella förrådet prioriteras som standard
* det framgår tydligt vilket förråd en app kommer från
* om en app finns i flera förråd kan du välja varifrån du vill hämta den
* avancerade användare kan ändra den globala prioriteringen av förråd
* arkiv ingår i sina huvudförråd och visas inte separat
 
Tidigare fick ett nytt förråd högre prioritet än det förinstallerade
officiella F-Droid-förrådet när du lade till det. Det gjorde att det nya
förrådet kunde *åsidosätta* appar som F-Droid byggt. Det kunde ändra
appbeskrivningen och erbjuda egna versioner av appen för installation. I den
nya versionen 1.20 av den officiella F-Droid-klienten får nytillagda förråd
lägre prioritet, så att apparna från F-Droid-förrådet har företräde som
standard.

När användaren trycker på en app visas som vanligt vyn med appdetaljer. Nu
visar dock en ny ruta högst upp tydligt vilket förråd appen kommer från.

<img src="{% asset posts/2024-05-20-repository-overhaul-in-client-1-20/repo-box.png %}" />

All information på sidan, inklusive de appversioner som kan komma i fråga
för installation, kommer från förrådet som visas i rutan högst upp. Tidigare
framgick detta bara indirekt och var svårt att upptäcka.

Om appen finns i flera förråd blir rutan i vyn med appdetaljer en
rullgardinsmeny där användaren kan se alla förråd och välja vilket som ska
användas för installation, uppdateringar och appinformation.

<img src="{% asset posts/2024-05-20-repository-overhaul-in-client-1-20/repo-change.webp %}" />

Listan över förråd i inställningarna har nu en bestämd ordning. Tidigare
hade förråden längst ned i praktiken högre prioritet än de längst upp. Det
var ologiskt och har därför ändrats. Sedan version 1.20 har förrådet högst
upp högst prioritet och det längst ned lägst. Användare som uppgraderar från
äldre versioner kan märka att förråden visas i omvänd ordning. Ordningen
vänds för att behålla de tidigare prioriteringarna. Observera att ett
förråds placering eller prioritet bara spelar roll om en app finns i flera
förråd.

Det går nu också att ändra ordningen på förråden i listan. Om användaren
exempelvis har lagt till NewPipes förråd och alltid vill prioritera appar
därifrån kan förrådet flyttas längst upp.

<img src="{% asset posts/2024-05-20-repository-overhaul-in-client-1-20/repo-reorder.webp %}" />

Förråd kan ha ett *arkiv* dit gamla appar eller appversioner som inte längre
är aktuella flyttas. Tidigare visades arkiven som vanliga förråd för
användaren. Nu visas de i stället i detaljvyn för respektive förråd.

<img src="{% asset posts/2024-05-20-repository-overhaul-in-client-1-20/repo-archive.png %}" />

Om du av någon anledning vill granska arkivet kan du aktivera det här. För
förråd som saknar arkiv misslyckas aktiveringen helt enkelt.

Alla dessa ändringar är nya i version 1.20, som genomgår alfa- och betafaser
innan den görs tillgänglig för alla. Vi uppmuntrar användare att välja att
betatesta F-Droid genom att gå till detaljvyn för själva F-Droid-appen,
öppna menyn med tre punkter högst upp till höger och välja ”Tillåt
betauppdateringar”. Slutversionen 1.20 finns redan ute men kommer att testas
mer innan den anses vara _rekommenderad_.
