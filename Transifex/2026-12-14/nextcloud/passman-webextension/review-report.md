# Nextcloud Passman WebExtension – radgranskning

## Dubblettavstämning och release

- Releasevillkoret är uppfyllt: v3.2.0 publicerades 2026-08-07 enligt [projektets GitHub-releaser](https://github.com/nextcloud/passman-webextension/releases).
- Aktuell Transifex-resurs `o:nextcloud:p:nextcloud:r:passman-webextension` har 491 rader.
- De två raderna i den tidigare kvittensen från 2026-12-07 matchar exakt stabila ID:n, källor och mål i live-API:t; de har inte granskats igen. De saknades i kanonisk Nextcloud-TMX och har nu lagts in.

## Batch 1

- 40 nya rader radgranskade (appearance order 1–40); 3 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna ger menyposten ”Lösenordsgenerator”, gör avancerade alternativ mer idiomatiska och klargör kravet att använda alla teckentyper.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om att `Password (repeat)` omformulerats till ”Upprepa lösenordet” är avsiktlig. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 40 mål; TMX matchar batchens alla former. De två historiskt granskade posterna har också lagts i kanonisk TMX.
- Totalt: 42/491 rader/former täckta (2 historiska + 40 nya). 449 återstår.


## Batch 2

- Ytterligare 40/489 nya rader radgranskade (appearance order 41–80); 5 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna förbättrade ändrat lösenord-statusen, webbplatsmatchningens avsnittsrubrik, den viktiga HTTP-varningen, lösenordsväljarens överlägg och navigeringen efter träff.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om att Retur motsvarar källans ↵ är avsiktlig. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 80 nya granskade ID:n och mål; TMX matchar samtliga 80 former. De två historiska posterna finns också kvar i kanonisk TMX.
- Totalt: 82/491 rader/former täckta, varav 8 mål korrigerade och 2 tidigare granskade poster återanvända. 409 återstår.


## Batch 3

- Ytterligare 40/489 nya rader radgranskade (appearance order 81–120); 3 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna gav konsekvent serveradress, naturligare instruktion för valvsynkronisering och korrekt interpunktion i säkerhetsvarningen för huvudlösenordet.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar och 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 120 nya granskade ID:n och mål; TMX matchar samtliga 120 former. De två historiska posterna matchar också.
- Totalt: 122/491 rader/former täckta, varav 9 mål korrigerade och 2 tidigare granskade poster återanvända. 369 återstår.


## Batch 4

- Ytterligare 40/489 nya rader radgranskade (appearance order 121–160); 8 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna klargjorde sid-/webbplatsspecifik inaktivering, serveradress, OTP-tidsintervall, destinationsvyn för lösenordsväljaren, återställningsvarningen och avslutande interpunktion.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om att `OTP` expanderas till ”Engångslösenord” är avsiktlig. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 160 nya granskade ID:n och mål; TMX matchar samtliga 160 former.
- Totalt: 162/491 rader/former täckta, varav 19 mål korrigerade och 2 tidigare granskade poster återanvända. 329 återstår.


## Batch 5

- Ytterligare 40/489 nya rader radgranskade (appearance order 161–200); 6 måltexter korrigerade och samtliga 40 API-readback-verifierade. Några mål finjusterades efter QA och lästes tillbaka igen.
- Rättelserna klargjorde låst tillägg, URL-filter för flikar, Nextcloud-serverkonfiguration och framtida stöd för sökvägsregler. Aviseringen om hittade inloggningsuppgifter fick naturlig aktiv ordföljd.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar och 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 200 nya granskade ID:n och mål; TMX matchar samtliga 200 former.
- Totalt: 202/491 rader/former täckta, varav 25 mål korrigerade och 2 tidigare granskade poster återanvända. 289 återstår.


## Batch 6

- Ytterligare 40/489 nya rader radgranskade (appearance order 201–240); 6 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna använder den godkända svenska exempeladressen `exempel.se`, förbättrar val för sidregler, preciserar autofyllens reservmappning och gör SPA-beskrivningen fullständig.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; två informationsnotiser om naturligt omflyttade parenteser. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 240 nya granskade ID:n och mål; TMX matchar samtliga 240 former.
- Totalt: 242/491 rader/former täckta, varav 31 mål korrigerade och 2 tidigare granskade poster återanvända. 249 återstår.


## Batch 7

- Ytterligare 40/489 nya rader radgranskade (appearance order 241–280); 6 måltexter korrigerade och samtliga 40 API-readback-verifierade.
- Rättelserna förtydligar formuläridentifiering och sessionslagring samt gör serverbyte och utvecklingsvarningen idiomatiska. Alla platshållare bevarades.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotiser om naturlig gränsändring och valutasyntax dokumenterade. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 280 nya granskade ID:n och mål; TMX matchar samtliga former. De två historiskt granskade posterna matchar också.
- Totalt: 282/491 täckta, varav 37 mål korrigerade och 2 tidigare granskade poster återanvända. 209 återstår.


## Batch 8

- Ytterligare 40/489 nya rader radgranskade (appearance order 281–320); en måltext korrigerades och samtliga 40 API-readback-verifierades.
- Ändringen placerar mängdangivelsen naturligt i importmeddelandet och bevarar `$COUNT$`. Övriga översättningar i batchen behölls efter radgranskning.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 platshållaravvikelser; PO-katalogen skiljer identiska källtexter med stabila sträng-ID:n.
- Färsk API-avstämning verifierar samtliga 320 nya granskade ID:n och mål; TMX matchar alla former. De två historiskt granskade posterna matchar också.
- Totalt: 322/491 täckta, varav 38 mål korrigerade och 2 tidigare granskade poster återanvända. 169 återstår.


## Batch 9

- Ytterligare 40/489 nya rader radgranskade (appearance order 321–360); 3 måltexter korrigerades och samtliga 40 API-readback-verifierades.
- Felmeddelandet om uppdatering av inloggningsuppgifter gjordes begripligt utan intern funktionsidentifierare. OTP-etiketter skrevs ut som ”engångslösenord” enligt projektets svenska terminologi.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 360 nya granskade ID:n och mål; TMX matchar alla former. De två historiska posterna matchar också.
- Totalt: 362/491 täckta, varav 41 mål korrigerade och 2 tidigare granskade poster återanvända. 129 återstår.


## Batch 10

- Ytterligare 40/489 nya rader radgranskade (appearance order 361–400); 5 måltexter korrigerades och samtliga 40 API-readback-verifierades.
- ”Doorhanger” översattes konsekvent som ”frågeruta”. Förklaringen av valvnyckelreparationen och loggnivån Fel gjordes tydligare.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 400 nya granskade ID:n och mål; TMX matchar alla former. De två historiskt granskade posterna matchar också.
- Totalt: 402/491 täckta, varav 46 mål korrigerade och 2 tidigare granskade poster återanvända. 89 återstår.


## Batch 11

- Ytterligare 40/489 nya rader radgranskade (appearance order 401–440); 5 måltexter korrigerades och samtliga 40 API-readback-verifierades.
- Statusöversikten fick idiomatisk svenska, ”Delad med dig” översatte den sista engelska måltexten i batchen, och ej utvärderade uppgifter märks nu ”Ej kontrollerad”.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 platshållaravvikelser.
- Färsk API-avstämning verifierar samtliga 440 nya granskade ID:n och mål; TMX matchar alla former. De två historiskt granskade posterna matchar också.
- Totalt: 442/491 täckta, varav 51 mål korrigerade och 2 tidigare granskade poster återanvända. 49 återstår.


## Slutavstämning

Alla 491 strängar i den aktuella resursen är täckta: 489 nygranskade och 2 tidigare granskade återanvända via stabila ID:n. Totalt 58 ändringar verifierades i Transifex API. Färsk avstämning: 0 tomma mål, 0 API-avvikelser och 0 TMX-saknade eller avvikande former. `passman-webextension-final-reconciliation.json` innehåller full kontrollsummering. Reviewerflaggor ändrades inte.
