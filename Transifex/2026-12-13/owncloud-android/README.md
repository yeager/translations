# ownCloud Android – svensk radgranskning

## Omfattning

En färsk Transifex API-snapshot innehåller 764 strängar i en resurs. Inga översättningar är tomma. Noll strängar har Transifex-granskningsflagga, och kontorollen är översättare.

Två luckor färdigställdes i arbetet 2026-12-12 och återanvändes här. En ytterligare sträng matchade exakt granskad TM. De 761 återstående strängarna ligger i `manual-review-queue.json`.

Batch 0001 radgranskade position 1–40 i kön. Femton ändrade översättningar skickades via Transifex API och lästes tillbaka. Alla 40 översättningar finns i batchens beslutspost och QA-underlag. Granskningsflaggor lämnades oförändrade.

## Läget efter batch 0001

- 43 av 764 rader täckta: två tidigare färdigställda, en exakt granskad TM-träff och 40 manuellt radgranskade.
- 721 manuella rader återstår.
- 15 rättelser är sparade och API-verifierade.
- TMX innehåller de 40 manuella besluten, TM-träffen och de två tidigare ändringarna.
- `msgfmt`, `l10n-lint`, `svlang` skrivregler, svengelska och konsekvenskontroll kördes. Inga lintfel eller varningar, inga skrivregelsfel eller anglicismer, och översättningarna är konsekventa.

## Releasekontroll

ownClouds officiella Marketplace anger version 4.8.4 med releasedatum 31 augusti 2026. Se `release-verification.json`.
