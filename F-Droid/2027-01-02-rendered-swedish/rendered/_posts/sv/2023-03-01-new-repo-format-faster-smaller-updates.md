---
author: grote
authorWebsite: https://blog.grobox.de
layout: post
title: 'Nytt förrådsformat för snabbare och mindre uppdateringar'
---

Vi har just släppt version `1.16` av den officiella F-Droid-klienten för
Android. Den innehåller många genomgripande ändringar i den underliggande
koden och åtgärdar dessutom många långvariga fel. Läs vidare för mer
information.

## Förrådet växer

När allt fler appar kommer till F-Droid växer också indexet för det
officiella förrådet, som innehåller alla appar och deras metadata. Det
komprimerade indexet är för närvarande `8 MB`, vilket motsvarar `33 MB` i
okomprimerad form. När förrådsindexet uppdateras måste varje F-Droid-klient
hämta och bearbeta dessa `8 MB` gång på gång. Den problematiska utvecklingen
blev uppenbar [för länge
sedan](https://gitlab.com/fdroid/fdroidclient/-/issues/649).

## Uppdatera bara det som har ändrats

Vårt förrådsindex är i JSON-format och vi bestämde oss för att använda [RFC
7396 JSON Merge Patch](https://datatracker.ietf.org/doc/html/rfc7396) för
att skapa mycket mindre JSON-filer som bara innehåller ändringarna sedan din
F-Droid-app senast uppdaterade indexet. Tekniskt fungerar det genom att en
ny [`entry.json`](https://f-droid.org/repo/entry.json)-fil hämtas i stället
för hela indexet. Ingångsfilen pekar på hela indexet om appen aldrig
tidigare har uppdaterat indexet och ändå behöver alla appmetadata. Men den
innehåller också hänvisningar till olika mindre *differensfiler*. Appen
väljer automatiskt rätt differensfil och hämtar bara den. Den är mycket
mindre än hela indexet. Det sparar bandbredd och gör dessutom
indexuppdateringen mycket snabbare eftersom bara minsta nödvändiga mängd
data behöver hämtas, bearbetas och lagras. I skrivande stund är den senaste
ändringsfilen `80 KB` komprimerad och `241 KB` okomprimerad, vilket bara är
`1%` av hela indexet. Version `1.16` av den officiella F-Droid-klienten för
Android stöder det nya förrådsformatet.

## Andra förbättringar

Den nya versionen innehåller många genomgripande ändringar i den
underliggande koden. Hela databasen behövde till exempel bytas ut för att
stödja det nya differensbaserade förrådsformatet. Vi passade också på att
förbättra flera andra detaljer:

  * förbättrat spegelstöd – alla filer (till exempel bilder) hämtas nu från
    speglar, vilket minskar belastningen på huvudservern
  * bättre stöd för enheter med lite arbetsminne eftersom indexet nu
    strömmas till databasen i stället för att läsas in helt i minnet
  * hashverifiering – SHA256-hashvärdet för *alla* filer ingår nu i
    förrådets metadata och verifieras under hämtningen
  * starkare hashfunktion för förrådssignering: vi använder nu SHA256 i
    stället för SHA1 för indexsignaturen
  * stöd för att hämta förrådsfiler via IPFS
  * många felrättningar som följde av moderniseringen av gammal kod

Den nya versionen genomgick [en serie alfaversioner]({% post_url
2022-11-30-upcoming-alpha-release-of-f-droid-client %}) med omfattande
tester för att säkerställa att inga allvarliga problem når den stabila
versionen. Den anses nu redo för allmän användning.

## Information till dem som underhåller förråd och klienter

Ägare av externa F-Droid-förråd kan aktivera det nya formatet genom att
uppgradera till den senaste versionen av
[fdroidserver](https://gitlab.com/fdroid/fdroidserver). Den publicerar
automatiskt det nya formatet utöver de äldre, som vi behåller för att stödja
äldre klientappar.

Utvecklare av F-Droid-klienter från tredje part uppmuntras att införa det
nya formatet, antingen med egna implementationer eller med hjälp av [de nya
biblioteken](https://gitlab.com/fdroid/fdroidclient/-/tree/master/libs#f-droid-libraries)
som vi publicerar för att göra tekniken så enkel som möjligt att använda och
för att dela så mycket kod som möjligt mellan olika
F-Droid-implementationer.

_Arbetet finansierades av [FFDW-DVD-anslaget]({% post_url
2022-02-05-decentralizing-distribution %})_
