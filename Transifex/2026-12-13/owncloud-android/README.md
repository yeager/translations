# ownCloud Android – svensk radgranskning

## Omfattning

En färsk Transifex API-snapshot innehåller 764 strängar i en resurs. Inga översättningar är tomma. Noll strängar har Transifex-granskningsflagga, och kontorollen är översättare.

Två luckor färdigställdes i arbetet 2026-12-12 och återanvändes här. En ytterligare sträng matchade exakt granskad TM. De 761 återstående strängarna ligger i `manual-review-queue.json`.

Batch 0001–0018 radgranskade position 1–720 i kön. 270 ändringar skickades via Transifex API och lästes tillbaka. En efterkontroll hittade 15 fel i position 260–280; dessa rättades före batch 7 och räknas inte dubbelt. Totalt är 720 rader manuellt granskade och dokumenterade. Granskningsflaggor lämnades oförändrade.

## Läget efter batch 0007

- 723 av 764 rader täckta: två tidigare färdigställda, en exakt granskad TM-träff och 720 manuellt radgranskade.
- 41 manuella rader återstår.
- 270 rättelser är sparade och API-verifierade.
- TMX innehåller 720 manuellt granskade beslut, TM-träffen och de två tidigare ändringarna.
- `msgfmt`, `l10n-lint`, `svlang` skrivregler, svengelska och konsekvenskontroll kördes. Batch 1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 och 18 passerar `msgfmt`, `l10n-lint` utan fel eller varningar, `svlang` skrivregler utan fel, svengelska utan fynd och konsekvenskontroll. Batch 3–4 passerar format- och skrivregelskontroller; linten varnar enbart för blanksteg runt källorna `prefs_pattern` och `upload_files_title`, som inte lades till i översättningarna. Hunspell för batch 9 flaggade bara certifikatfältens förkortningar `CN` och `OU`. I batch 14 filtrerades produktnamnet `ownCloud`, protokollet `OAuth2` och emoji-variationstecknet bort från stavningsindata. I batch 15 filtrerades produktnamnet `Infinite Scale` bort. I batch 17 filtrerades filändelsen `.url` och enheten `PB` bort.

## Releasekontroll

ownClouds officiella Marketplace anger version 4.8.4 med releasedatum 31 augusti 2026. Se `release-verification.json`.
