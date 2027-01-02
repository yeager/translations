---
author: eighthave
layout: post
title: 'F-Droid underhåller paket för Debian'
---

Fri programvara gör det möjligt att driva programvara i stor skala
effektivare. Tack vare denna superkraft kan F-Droid betjäna så många
människor med begränsade resurser. I stället för att varje projekt sköter
utveckling och underhåll av hela systemet gör fri programvara det möjligt
att dela på arbetet. Därför bygger F-Droid på
[Debian](https://www.debian.org). Det fungerar bara om projekt som använder
fri programvara också bidrar till projekten i sin tur. F-Droid arbetar för
att så mycket som möjligt av vårt arbete ska återföras till de ursprungliga
projekten. För produktionskod använder vi Debian-paketen. När vi behöver ett
nytt bibliotek ser vi till att det läggs till och underhålls i Debian. Vi
använder [Debian Backports](https://backports.debian.org/) när vi behöver
nya beroenden i den stabila utgåvan.

För att illustrera detta kan vi titta på några nyliga säkerhetsproblem i ett
av våra beroenden,
GitPython.
[CVE-2022-24439](https://security-tracker.debian.org/tracker/CVE-2022-24439),
[CVE-2023-40267](https://security-tracker.debian.org/tracker/CVE-2023-40267)
och
[CVE-2023-41040](https://security-tracker.debian.org/tracker/CVE-2023-41040)
är tre sårbarheter som främst berör projekt som matar in otillförlitliga
data och bearbetar dem med GitPython. Användning av GitPython med kända
indata påverkas knappast. Eftersom vår byggprocess tar emot Git-förråd från
tusentals utvecklare behandlar vår kod indata från tusentals personer. Flera
lager av validering ger skydd, men ingen validering är perfekt. Därför måste
vi se till att varje steg är säkert. Vi rättade därför Debian-paketen som vi
använder i produktion. Vi byggde vidare på Ubuntu LTS:s rättade
[paket](https://packages.ubuntu.com/source/lunar/python-git), som i sin tur
byggde på det rättade
[paketet](https://packages.debian.org/source/buster/python-git) för [Debian
LTS](https://www.debian.org/lts/), finansierat av Freexian. Det är ett
klassiskt exempel på hur fri programvara gör säkerhetsproblem mycket lättare
att rätta.

Vi är förstås inte ensamma om detta. Många andra projekt bygger också på
Debian. Nyligen beskrev [Tor
Project](https://blog.torproject.org/built-with-purpose-puppet-debian/)
flera viktiga fördelar med att bygga på Debian. Det står klart att arbetet
vi lägger ned på Debian-underhåll mer än betalar sig genom att minska
arbetsbördan och stressen för våra centrala bidragsgivare, särskilt dem som
driver servrar. [Angrepp mot programvarans
leveranskedja](https://en.wikipedia.org/wiki/Supply_chain_attack) har blivit
vanliga i en rad paketsystem. En välkonfigurerad Debian-server har det
starkaste skydd som finns för något distributionssystem för
serverprogramvara.

En liknande trend finns i programvara som levereras med alla sina egna
beroenden, som Android-appar. Det finns många olika bottar som kontrollerar
att projekten tar med de senaste versionerna av biblioteken. Det är vanligt
i Android-appar eftersom de måste inkludera alla sina egna
beroenden. Android tillhandahåller bara kärnbiblioteken. När vi bygger våra
system på Debian behöver vi bara uppdatera beroendena i Debian, så får alla
projekten automatiskt dessa uppdateringar. I kombination med Debians
[`unattended-upgrades`](https://wiki.debian.org/UnattendedUpgrades) ger
detta ett sätt att hålla programvaran uppdaterad med mycket liten
arbetsinsats. Normalt är automatiska uppdateringar utan mänsklig granskning
riskabla. Tyst installation av ny programvara skapar en kanal som
illasinnade aktörer kan utnyttja. Debians krav på fri programvara, stabila
utgåvor, reproducerbara byggen och säkra distributionskanaler för paket gör
det möjligt att aktivera automatiska uppdateringar på ett tillförlitligt
sätt.

