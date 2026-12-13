# ownCloud Android – svensk radgranskning

## Omfattning

En färsk Transifex API-snapshot innehåller 764 strängar i en resurs. Inga översättningar är tomma. Noll strängar har Transifex-granskningsflagga, och kontorollen är översättare.

Två luckor färdigställdes i arbetet 2026-12-12 och återanvändes här. En ytterligare sträng matchade exakt granskad TM. De 761 återstående strängarna ligger i `manual-review-queue.json`.

Batch 0001–0002 radgranskade position 1–80 i kön. Trettiotre ändrade översättningar skickades via Transifex API och lästes tillbaka. Alla 80 översättningar finns i batchernas beslutsposter och QA-underlag. Granskningsflaggor lämnades oförändrade.

## Läget efter batch 0001

- 83 av 764 rader täckta: två tidigare färdigställda, en exakt granskad TM-träff och 80 manuellt radgranskade.
- 681 manuella rader återstår.
- 33 rättelser är sparade och API-verifierade.
- TMX innehåller de 80 manuella besluten, TM-träffen och de två tidigare ändringarna.
- `msgfmt`, `l10n-lint`, `svlang` skrivregler, svengelska och konsekvenskontroll kördes. Båda batcherna passerar `msgfmt`, `l10n-lint` utan fel eller varningar, `svlang` skrivregler utan fel, svengelska utan fynd och konsekvenskontroll.

## Releasekontroll

ownClouds officiella Marketplace anger version 4.8.4 med releasedatum 31 augusti 2026. Se `release-verification.json`.
