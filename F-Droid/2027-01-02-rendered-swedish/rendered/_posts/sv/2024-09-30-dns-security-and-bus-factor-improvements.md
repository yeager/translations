---
author: uniqx
authorWebsite: https://gitlab.com/uniqx
layout: post
title: 'DNS-säkerhet och förbättrad bussfaktor'
---

År [2010](https://f-droid.org/2010/09/29/f-droid-is-here.html) skapade
Ciaran Gultnieks F-Droid för att ge Android tillgång till fri
programvara. Sedan dess har projektet vuxit med många bidragsgivare världen
över, miljontals användare och en egen juridisk organisation med en högt
ansedd
[styrelse](https://f-droid.org/2023/03/20/f-droid-board.html). F-Droid har
blivit något eget som är större än någon enskild bidragsgivare. Vi har just
tagit ett av de sista viktiga stegen för att befästa detta. Domännamnen
f-droid.org och de tillhörande domänerna har övergått till processer som
gemenskapen kontrollerar under styrelsens tillsyn. Vi tackar CiaranG för
allt arbete med att underhålla domänerna genom åren.

Det undanröjer också en flaskhals för konfigurationsändringar. Vi har ett
[systemadministrationsteam](https://gitlab.com/fdroid/wiki/-/wikis/Systems-Adminstration-Team/)
för säkert och gemensamt underhåll av vår viktigaste infrastruktur. Tack
vare finansiering från [Open Tech Fund](https://www.opentech.fund/) (OTF)
började teamet arbeta för att göra F-Droids officiella domäner så säkra som
möjligt. Vi har flyttat DNS-servrarna för vår officiella domän
f-droid.org. Ändringen förbättrar vår
”[bussfaktor](https://en.wikipedia.org/wiki/Bus_factor)”, vilket betyder att
vi är mindre beroende av en enda person för att hålla projektet i gång.

Vi har passat på att införa ytterligare DNS-säkerhetsåtgärder. Sedan
[incidenten med jabber.ru](https://www.devever.net/~hl/xmpp-incident) anser
vi att det är viktigare än någonsin att både gå över till mer tillförlitliga
driftleverantörer och stärka DNS-säkerheten.

Vi började med att lägga till en DNS-post av typen [Certification Authority
Authorization](https://wikipedia.org/wiki/DNS_Certification_Authority_Authorization)
(CAA). En CAA-post låter webbplatsägare ange vilka företag som får utfärda
säkerhetscertifikat för webbplatsen. Det bör hjälpa oss att upptäcka
nätverksangrepp som det mot jabber.ru. Vi har också börjat övervaka
[certifikaten för våra
domännamn](https://monitor.f-droid.org/services/tls-certs) i [loggar för
certifikattransparens](https://wikipedia.org/wiki/Certificate_Transparency).
Det ska förhoppningsvis hjälpa oss att upptäcka om någon försöker utfärda
ett skadligt certifikat i vårt namn. Åtgärderna bör göra
mellanpersonsangrepp mot vår transportkryptering betydligt svårare.

Genom åren har vi fått många, fullt berättigade önskemål om att aktivera
[DNSSEC](https://wikipedia.org/wiki/Domain_Name_System_Security_Extensions)
för bättre säkerhet. Nu när vi har en ny DNS-leverantör har vi lyckats
införa det.

Vi har också nyligen slutfört flytten av vår e-postserver, en sedan länge
eftersatt uppgift. F-Droids nya e-postleverantör har nu infört de tekniska
funktionerna SPF, DKIM och DMARC, vilka blir allt viktigare sedan stora
e-postleverantörer börjat blockera meddelanden från servrar som saknar dessa
funktioner.
