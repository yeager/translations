# ownCloud Android – svensk radgranskning

## Omfattning

En färsk Transifex API-snapshot innehåller 764 strängar i en resurs. Inga översättningar är tomma. Noll strängar har Transifex-granskningsflagga, och kontorollen är översättare.

Två luckor färdigställdes i arbetet 2026-12-12 och återanvändes här. En ytterligare sträng matchade exakt granskad TM. De 761 återstående strängarna ligger i `manual-review-queue.json`.

Batch 0001–0003 radgranskade position 1–120 i kön. Fyrtioåtta ändrade översättningar skickades via Transifex API och lästes tillbaka. Alla 120 översättningar finns i batchernas beslutsposter och QA-underlag. Granskningsflaggor lämnades oförändrade.

## Läget efter batch 0001

- 123 av 764 rader täckta: två tidigare färdigställda, en exakt granskad TM-träff och 120 manuellt radgranskade.
- 641 manuella rader återstår.
- 48 rättelser är sparade och API-verifierade.
- TMX innehåller de 120 manuella besluten, TM-träffen och de två tidigare ändringarna.
- `msgfmt`, `l10n-lint`, `svlang` skrivregler, svengelska och konsekvenskontroll kördes. Batch 1–2 passerar `msgfmt`, `l10n-lint` utan fel eller varningar, `svlang` skrivregler utan fel, svengelska utan fynd och konsekvenskontroll. Batch 3 passerar format- och skrivregelskontroller; linten varnar enbart för inledande och avslutande blanksteg i källan till `prefs_pattern`, som inte lades till i översättningen.

## Releasekontroll

ownClouds officiella Marketplace anger version 4.8.4 med releasedatum 31 augusti 2026. Se `release-verification.json`.
