---
author: pserwylo
layout: post
title: 'Googles policy för utvecklarverifiering och DMA'
---

Förordningen om digitala marknader (DMA) är [”EU:s lag för att göra
marknaderna i den digitala sektorn rättvisare och mer öppna för
konkurrens”](https://digital-markets-act.ec.europa.eu).

F-Droid delar i hög grad DMA:s ideal om att säkerställa användarnas
valfrihet och integritet. Till exempel:

* DMA innehåller bestämmelser för att säkerställa att appar och appbutiker
  från tredje part kan användas. **F-Droid har länge varit det främsta
  sättet för användare som värnar om integritet eller fri programvara att
  installera appar utanför Google Play**
* Förordningen begränsar hur grindvakter behandlar
  personuppgifter. **F-Droid har inte ens konton. Vi spårar inte användarna
  alls. Det finns inga personuppgifter för oss att behandla.**

Nyligen [införde Google en ny policy för
utvecklarverifiering](https://android-developers.googleblog.com/2025/08/elevating-android-security.html)
som strider mot DMA. Den kräver att appar bara får installeras på företagets
operativsystem om apputvecklarna har verifierat sig hos Google, **även om
appen inte installeras via Google Play.** Det kan låta som om det bara
påverkar apputvecklare, men det påverkar i hög grad slutanvändarnas
valfrihet och frihet på ett negativt sätt som strider mot DMA:s anda.

Google kan hävda att företagets policy är strikt nödvändig och
proportionerlig för att säkerställa att appar eller appbutiker från tredje
part inte äventyrar integriteten hos den maskinvara eller det operativsystem
som Google tillhandahåller ([artikel
6.4](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=uriserv%3AOJ.L_.2022.265.01.0001.01.ENG&toc=OJ%3AL%3A2022%3A265%3ATOC#art_6)).

**Detta är bevisligen fel.**

Förtroende vinns inte genom att verifiera en utvecklares juridiska
identitet. Det finns inget sätt att avgöra om en app som publicerats på
Google Play är skadlig eller inte även om utvecklarens identitet har
verifierats hos Google.

Förtroende skapas genom transparens. F-Droids användare kan med säkerhet
verifiera vilken källkod som användes för att bygga en app de tänker
installera.

F-Droids sätt att bygga fri programvara från källkod och distribuera den
till slutanvändarna utan att behöva involvera Google liknar det sätt som de
flesta Linux-distributioner har distribuerat programvara på i
årtionden. Dessa distributionsmekanismer har stått sig över tid, anses
mycket säkra och tillförlitliga och används av merparten av den moderna
datorinfrastrukturen världen över.

Ingen har föreslagit att Linux-distributioner behöver göras säkrare för
slutanvändarna genom att en central myndighet verifierar varje
apputvecklare. Det borde inte vara annorlunda för mobila operativsystem.
