---
author: grote
layout: post
title: 'Alfaversionen av F-Droid Basic 2.0 har släppts'
---

Under det senaste året har vi arbetat intensivt med att modernisera vår
app. Arbetet som stöds av [NGI
Mobifree](https://f-droid.org/2025/04/29/mobifree-client-funding.html) har
gått bra och nu släpper vi den första alfaversionen och ber gemenskapen om
återkoppling och hjälp med tester. Observera att den här utgåvan än så länge
bara gäller F-Droid Basic, eftersom fullversionen ännu inte är klar.

När vi stegvis skrev om appen och hela tiden tog till oss återkoppling från
utvecklargemenskapen blev den nya appen något annorlunda än den gamla. Stora
ändringar kräver ett stort versionsbyte och därför blir detta **F-Droid
2.0**. Några av nyheterna är:

* ett gränssnitt som skrivits om från grunden med Kotlin och Jetpack Compose
* förbättrad sökning som även söker i beskrivningar och översättningar
* enklare upptäckt av nya appar, med särskild visning av de mest nedladdade
* godkännande av installation *före* nedladdning
* flera samtidiga uppdateringar och nedladdningar
* aviseringar om problem med appar, till exempel ändrad signeringsnyckel
* valfritt färgtema med Material You
* förbättrad filtrering av listor

<img src="{% asset posts/2026-01-24-fdroid-basic-2.0-alpha/screenshot.png %}" />

Innan du uppgraderar bör du känna till att vissa funktioner fortfarande
saknas. Om du använder någon av följande funktioner och skulle sakna den
mycket kanske du vill vänta med uppdateringen. Berätta gärna också för oss
om det.

* IPFS-gateways
* Förhindra skärmbilder
* Föredra utländska speglar
* DNS-cache
* Installationshistorik

Det finns också några kända problem som vi vill uppmärksamma dig på, ifall
de gör att du vill avstå

* installationen av vissa appar måste bekräftas *både före och efter*
  nedladdningen
* om man trycker på en uppdateringsavisering visas ibland inte vyn ”Mina
  appar”
* på ett fåtal telefoner försvinner inte aviseringen ”Installerar appar”

Vi har testat appen internt ett tag och bortsett från problemen ovan är den
ganska stabil. Vi anser att den är redo för daglig användning av äventyrligt
lagda användare.

[Berätta gärna](https://f-droid.org/about/#contact) vad du tycker om den nya
appen och om du har stött på några problem. Om appen kraschar för dig får du
gärna skicka oss kraschrapporten.

Observera att du inte får uppdateringen automatiskt om du redan använder
F-Droid Basic. Du behöver öppna sidan för F-Droid Basic i F-Droid och välja
”Tillåt betauppdateringar” i trepunktsmenyn längst upp till höger.
