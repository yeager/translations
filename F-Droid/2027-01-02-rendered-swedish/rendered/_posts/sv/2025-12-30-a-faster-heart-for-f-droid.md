---
author: F-Droid
layout: post
title: 'Ett snabbare hjärta för F-Droid. Vår nya server är här!'
---

Donationer är en viktig del av det som gör F-Droid oberoende och
tillförlitligt, och vår senaste hårdvaruuppgradering är ett direkt resultat
av ert stöd. Tack vare donationer från vår fantastiska gemenskap har F-Droid
bytt ut en av sina mest kritiska delar av infrastrukturen, hårdvaran i vår
centrala server. Det var dags för en uppgradering sedan länge, och nu
berättar vi gärna om den nya servern och hur den påverkar projektet.

Uppgraderingen berör en central del av infrastrukturen som bygger och
publicerar appar för F-Droids huvudsakliga arkiv. Om servern är långsam går
allt som följer också långsammare. När den fungerar bra gynnas hela
ekosystemet.

## Varför väntade vi?

Serverbytet tog lite längre tid än vi hade önskat. Den främsta orsaken är
att det just nu är svårt att få tag på tillförlitliga komponenter. De
pågående globala handelsspänningarna har gjort leveranskedjorna
oförutsägbara, vilket drabbade just de komponenter vi behövde. Vi fick vänta
på offerter, granska dem, planera om och vänta igen när offerterna angav
oväntat långa leveranstider, innan vi till slut kunde få hårdvara som
uppfyllde våra krav.

Trots förseningarna var prioriteringen densamma hela tiden. Vi sökte rätt
serverlösning för F-Droid, byggd för att hålla länge.

## Några ord om värden

En annan viktig del av detta är var servern finns och hur den sköts. F-Droid
finns inte i något godtyckligt datacenter där standardhårdvara sköts av
okänd personal. Vi ordnade ett särskilt avtal så att servern rent fysiskt
finns hos en mångårig bidragsgivare med dokumenterad erfarenhet av säker
drift av tjänster. Vi kan styra den på distans, vet exakt var den finns och
vilka som har tillgång till den. Denna grad av insyn och detta förtroende är
ovanliga inom infrastruktur, men centrala för hur vi ser på motståndskraft
och förvaltning.

Det här var inte den enklaste vägen och krävde noggrann samordning och
förhandling. Men vi är glada att vi gjorde så. Det passar våra värderingar
och vår hotmodell och förankrar projektet hos verkliga människor snarare än
anonyma system.

## Gammal hårdvara, ny fart

Den tidigare servern hade tolv år gammal hårdvara och hade varit i drift i
ungefär fem år. I infrastruktursammanhang är det en livstid. Den fungerade
väl för F-Droid, men den låga hastigheten och underhållsarbetet började bli
en daglig belastning.

Det nya systemet visar redan en enorm förbättring. Statistik från
körningarna under de senaste två månaderna tyder på att det kan slutföra
hela bygg- och publiceringsprocessen mycket snabbare än tidigare. I år
publicerade vi till exempel uppdateringar var tredje eller fjärde dag mellan
januari och september. I oktober gick vi ned till varannan dag, i november
till varje dag och i december närmar vi oss två gånger om dagen. _(Det syns
i hur ofta indexet publicerats efter den 18 oktober 2025 i vår
[öppenhetslogg för
f-droid.org](https://gitlab.com/fdroid/f-droid.org-transparency-log/-/commits/master))_.
Den extra kapaciteten ger oss mer arbetsutrymme och hjälper oss att förkorta
tiden mellan att appar uppdateras och att uppdateringarna når användarna. Nu
kan vi bygga alla [automatiskt uppdaterade
appar](https://gitlab.com/fdroid/wiki/-/wikis/FAQ#finding-updates) i en
körning på morgonen _(UTC)_ och alla nytillkomna, rättade och manuellt
uppdaterade appar under dagen i kvällskörningen.

Vi är försiktiga, eftersom verklig infrastruktur alltid bjuder på
överraskningar. Men prestandavinsterna är verkliga och lovande.

## Det donationerna gör möjligt

Uppgraderingen blev möjlig tack vare gemenskapens stöd. Genom att samla
donationerna över tid har vi kunnat omsätta dem i konkret infrastruktur till
nytta för alla som är beroende av F-Droid.

En snabbare server gör inte bara livet enklare för oss. Den hjälper
utvecklarna att få sina byggen i tid, minskar riskerna med underhållet och
stärker hela paketförrådets tillförlitlighet.

Så tack. Varje [donation](https://f-droid.org/donate/), stor som liten,
bidrar till att projektet förblir tillförlitligt, oberoende och troget den
fria programvarans värderingar.
