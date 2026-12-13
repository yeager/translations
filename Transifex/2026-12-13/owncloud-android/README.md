# ownCloud Android – svensk radgranskning

## Omfattning

En färsk Transifex API-snapshot innehåller 764 strängar i en resurs. Inga översättningar är tomma. Noll strängar har Transifex-granskningsflagga, och kontorollen är översättare.

Två luckor färdigställdes i arbetet 2026-12-12 och återanvändes här. En ytterligare sträng matchade exakt granskad TM. De 761 återstående strängarna ligger i `manual-review-queue.json`.

Batch 0001–0012 radgranskade position 1–480 i kön. 209 ändringar skickades via Transifex API och lästes tillbaka. En efterkontroll hittade 15 fel i position 260–280; dessa rättades före batch 7 och räknas inte dubbelt. Totalt är 480 rader manuellt granskade och dokumenterade. Granskningsflaggor lämnades oförändrade.

## Läget efter batch 0007

- 483 av 764 rader täckta: två tidigare färdigställda, en exakt granskad TM-träff och 480 manuellt radgranskade.
- 281 manuella rader återstår.
- 209 rättelser är sparade och API-verifierade.
- TMX innehåller 480 manuellt granskade beslut, TM-träffen och de två tidigare ändringarna.
- `msgfmt`, `l10n-lint`, `svlang` skrivregler, svengelska och konsekvenskontroll kördes. Batch 1, 2, 5, 6, 7, 8, 9, 10, 11 och 12 passerar `msgfmt`, `l10n-lint` utan fel eller varningar, `svlang` skrivregler utan fel, svengelska utan fynd och konsekvenskontroll. Batch 3–4 passerar format- och skrivregelskontroller; linten varnar enbart för blanksteg runt källorna `prefs_pattern` och `upload_files_title`, som inte lades till i översättningarna. Hunspell för batch 9 flaggade bara certifikatfältens förkortningar `CN` och `OU`.

## Releasekontroll

ownClouds officiella Marketplace anger version 4.8.4 med releasedatum 31 augusti 2026. Se `release-verification.json`.
