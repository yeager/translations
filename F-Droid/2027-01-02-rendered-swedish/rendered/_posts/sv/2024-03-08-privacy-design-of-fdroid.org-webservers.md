---
author: uniqx
layout: post
title: 'Inbyggt integritetsskydd på f-droid.org:s webbservrar'
---

F-Droid har förbundit sig att följa principerna för inbyggt
integritetsskydd. Det får stora konsekvenser för arkitekturen i all vår
programvara och våra system. Så här påverkar det våra webbservrar.

Många webbplatser använder i dag kommersiella leverantörer av nätverk för
innehållsleverans (CDN). Det gör det enklare att skala upp webbplatserna för
webbplatsoperatörerna men centraliserar internet, vilket påverkar
användarnas personliga integritet. Framför allt kan CDN-leverantörerna se
alla användardata. Användarna måste därför lita på att inga av deras data
lagras eller läcker ut. Leverantörerna brukar ha strikta
integritetspolicyer. Varken användarna eller webbplatsoperatörerna kan dock
kontrollera hur dessa policyer efterlevs. Regelverk som GDPR har
rapporteringskrav som kan hjälpa, men i slutändan krävs förtroende.

För att skala upp f-droid.org på ett integritetsvänligt sätt använder vi
speglar och lägger till fler servrar som vi själva kontrollerar.

Spegling har varit en framgångsrik metod för många GNU/Linux-distributioner
att skala upp. Vem som helst kan vara värd för en spegel av vårt appförråd
genom att hålla en [aktuell kopia på sin
webbserver](https://f-droid.org/docs/Running_a_Mirror/). Traditionellt
tillhandahåller universitet och internetleverantörer speglar för att snabba
upp sin internetinfrastruktur. Vår app väljer automatiskt en spegel för
varje hämtning utifrån anslutningens prestanda. F-Droid gör ett noggrant
urval av officiella speglar. Appen ger användarna full kontroll över vilka
speglar de vill använda. Vi undersöker också hur vi kan ge mer information
om speglarna så att användarna kan göra välgrundade bedömningar av vilka de
litar på. Därför
[anges](https://gitlab.com/fdroid/fdroiddata/-/blob/040967b76bb064b9d6d2685a23baf79fca8167f9/config/mirrors.yml)
nu landet där varje officiell spegel finns, vilket klienten [snart kommer
att använda](https://gitlab.com/fdroid/fdroidclient/-/issues/2241) när den
väljer varifrån den ska hämta. Vi kräver också en bra integritetspolicy för
nya speglar och arbetar med ett sätt att göra den
[synlig](https://gitlab.com/fdroid/fdroidserver/-/merge_requests/1031) för
användarna.

Som en sidonotering sponsrar den populära proprietära CDN-leverantören
Cloudflare en spegel av vår [webbplats](https://cloudflare.f-droid.org) och
vårt [förråd](https://cloudflare.f-droid.org/fdroid/repo). Om du litar på
dem kan du lägga till förrådet som spegel i F-Droid genom att gå till
förrådsinställningarna och lägga till spegeln som om det vore ett nytt
förråd. Vi arbetar med dem för att aktivera TLS Encrypted Client Hello (ECH)
på den webbplatsen. Det är den kommande IETF-standarden för att skydda
metadata i TLS-anslutningar, inklusive domännamnet i SNI-fältet.

Vi har automatiserat [vår
webbserverdrift](https://gitlab.com/fdroid/web-services) med `ansible` på
Debian. Det ger oss stor flexibilitet, till exempel möjlighet att införa
nätverks- och loggningsinställningar som stärker integritetsskyddet och
frihet att enkelt byta serverleverantör.

Våra webbservrar skyddas av HTTPS-kryptering under överföringen. Även om vi
använder en modern implementation av protokollet skickas domännamnet som
användaren ansluter till vanligtvis i klartext när anslutningen
upprättas. Det beror på en vanlig teknik som kallas SNI. SNI är ett
grundkrav för CDN-tjänster med flera kunder, men vi har konfigurerat våra
servrar att acceptera anslutningar utan SNI. Det gör att klienter kan
ansluta till f-droid.org utan att skicka med SNI. Det ger samma slags skydd
som ECH men är tillgängligt redan nu för klienter som implementerar det.

Utifrån forskning från Guardian Projects Clean Insights har vi konfigurerat
våra webbservrar att logga landskoder i stället för IP-adresser. Det innebär
att vi inte lagrar några personidentifierande uppgifter. Servrarna raderar
också loggdata efter 14 dagar. Vi har använt konfigurationen i över ett år
nu och den verkar fungera rätt bra. Så här ser våra webbserverloggar ut:

```
0.0.0.0 - - [29/Feb/2024:00:00:00 +0000] "HEAD /repo/index-v1.jar HTTP/1.1" 200 0 "-" "-" DE
0.0.0.0 - - [29/Feb/2024:00:00:00 +0000] "GET /repo/entry.jar HTTP/2.0" 200 2574 "-" "-" US
0.0.0.0 - - [29/Feb/2024:00:00:00 +0000] "GET /repo/entry.jar HTTP/2.0" 200 2574 "-" "-" DE
0.0.0.0 - - [29/Feb/2024:00:00:00 +0000] "GET /repo/entry.jar HTTP/2.0" 200 2574 "-" "-" BE
0.0.0.0 - - [29/Feb/2024:00:00:00 +0000] "GET /F-Droid.apk HTTP/2.0" 206 1474560 "https://f-droid.org/" "-" NG
```

Med detaljerad kontroll över webbserverloggarna och en betydande mängd
trafik har F-Droid goda möjligheter att utveckla integritetsvänlig
mätning. Vi sammanställer våra loggar och publicerar de resulterande [råa
mätvärdena för f-droid.org](https://fdroid.gitlab.io/metrics/) varje
vecka. Siffrorna vi samlar in omfattar inte mätvärden från speglarna, men de
bör vara tillräckliga för statistisk analys. Ingen i teamet arbetar för
närvarande med den här analysen, så om det låter intressant kan det vara ett
utmärkt sätt att göra ett värdefullt bidrag till F-Droid.

Om du vill veta mer om integritetsskyddet i F-Droid finns här en artikel om
varför F-Droid inte har
[användarkonton](https://f-droid.org/2022/02/28/no-user-accounts-by-design.html).

