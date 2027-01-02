---
author: Bubu
authorWebsite: https://forum.f-droid.org/u/Bubu
layout: post
title: 'Liberapay, en helt fri donationsplattform'
---

<p align="center">
  <img width="150" src="{% asset posts/2018-03-02-liberapay-support/liberapay_icon-v2_yellow-r.svg %}" style="box-shadow: unset;" />
</p>

På sistone har F-Droid fått stöd för [Liberapay](https://liberapay.com/), en
helt fri donationsplattform för programvaruprojekt. Liberapay är självt helt
fri [programvara med öppen
källkod](https://github.com/liberapay/liberapay.com) med fokus på
återkommande donationer till programvaruprojekt. Dessa donationer är viktiga
för projektens långsiktiga hållbarhet. En annan intressant funktion för
programvaruprojekt är möjligheten att skapa
[team](https://liberapay.com/about/teams) som projektmedlemmarna kan gå med
i. Inom teamet kan de sedan fördela donationerna genom att var och en anger
hur stor andel de vill få.

F-Droids donationsfunktion har alltid varit beroende av slutna plattformar
som PayPal, men så är det inte längre!

#### Integration i F-Droid

F-Droid har nu fullt stöd för projekt som tar emot donationer via Liberapay:

* Liberapay-ID:t för en person eller ett team kan anges i ett särskilt
  [metadatafält]({{ site.baseurl
  }}/docs/Build_Metadata_Reference/#LiberapayID). Redan 10 appar i F-Droid
  erbjuder detta donationsalternativ. Förhoppningsvis tillkommer fler snart.
* Android-klienten visar nu Liberapay-rutan: 
  <p align="center">
   <img width="400" src="{% asset posts/2018-03-02-liberapay-support/liberapay-client-screenshot.png %}" />
  </p>
* Webbplatsen innehåller nu [alla donationsalternativ]({{ site.baseurl }}/2018/03/01/website-updates.html).
* F-Droid har självt ett [Liberapay-team](https://liberapay.com/F-Droid-Data). 
  Efter ungefär två månader får vi redan omkring 30 € i veckan, vilket gör oss till 
  det [team](https://en.liberapay.com/explore/teams) som får tredje mest i donationer på 
  Liberapay just nu.

#### Nästa steg

Liberapay är fortfarande en ung och mycket liten plattform (tänk på att vi
blev det tredje mest finansierade teamet på två månader ;-)), så det behövs
både fler projekt och fler givare. Berätta därför gärna om det och [fråga
ditt favoritprojekt](https://github.com/TeamNewPipe/NewPipe/issues/1153) med
öppen källkod om du kan ge dem pengar via Liberapay.

Känner du till någon app eller utvecklare med ett Liberapay-konto som ännu
inte visas i F-Droid? Hjälp oss genom att lägga till kontouppgifterna i
[apparnas metadata](https://gitlab.com/fdroid/fdroiddata).

Du kan också finansiera den fortsatta utvecklingen av Liberapay via Liberapay självt här:
<a href="https://liberapay.com/Liberapay/"><img src="{% asset liberapay_donate_button.svg %}" style="box-shadow: unset;" /></a>
