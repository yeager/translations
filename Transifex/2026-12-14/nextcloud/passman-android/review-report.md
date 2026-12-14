# Nextcloud Passman Android – radgranskning

## Dubblettavstämning

- Aktuell resurs: `o:nextcloud:p:nextcloud:r:passman-android`, 118 strängar.
- Äldre fil `translations-ha164/Nextcloud/nextcloud-passman-android-sv-20261030.json` innehåller 9 rader. Samtliga 9 stabila ID:n matchar den aktuella resursen och deras källor/mål är oförändrade i API:t; de har inte granskats igen.
- De 9 tidigare granskade översättningarna har lagts till i kanonisk Nextcloud-TMX, som saknade deras resurs-ID:n.

## Batch 1

- 30 nya rader radgranskade (appearance order 0–29); 3 måltexter korrigerade och samtliga 30 API-readback-verifierade.
- Rättelser: förtydligad Nextcloud-serveradress i anslutningsfel, idiomatisk urklippsstatus och `Senast använd` för senaste åtkomst.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållar-/escape-kontroll körda. 0 linterfel/varningar och 0 platshållaravvikelser.
- 30 nya former och de 9 tidigare granskade formerna har synkats till Nextcloud-TMX; de 30 nya formerna matchar readback.
- Totalt för resursen: 39/118 redan granskade rader (9 historiska + 30 nya). 79 återstår; fortsätt med nästa 30 icke-historiska rader.


## Batch 2

- Ytterligare 30/109 nya rader radgranskade (appearance order 30–61, historiska ID:n undantagna); 1 måltext korrigerad och samtliga 30 API-readback-verifierade.
- Korrigerade bekräftelserutan för att ta bort en enskild inloggningsuppgift från felaktig plural till singular.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar och 0 platshållaravvikelser.
- Färsk API-avstämning verifierar 60/60 nya granskade rader; alla 60 mål lästes tillbaka. Samtliga 69 nya/historiska granskade former finns i TMX.
- Totalt för resursen: 69/118 rader täckta (9 tidigare granskade + 60 nygranskade). 49 återstår.


## Batch 3

- Ytterligare 30/109 nya rader radgranskade (appearance order 62–97, historiska ID:n undantagna); 9 måltexter korrigerade och samtliga 30 API-readback-verifierade. Raden med singular/plural har 2 översättningsformer; totalt 31 former i batchen.
- Korrigeringarna återställde singularformen för en credential-ikon, täckte alla skyddssituationer i skärminnehållsinställningen, lade tillbaka inaktivitetsorsaken i valvnotisen, skilde Android-appgenväg från tangentbordskommando och gjorde valvets säkerhetskanal tydlig. Tidsenheter och formatplatshållare förblev intakta.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar och 0 platshållaravvikelser.
- Färsk API-avstämning verifierar 90/90 nygranskade rad-ID:n och målformer; TMX matchar samtliga 91 batchformer. Med 9 tidigare granskade poster har 100 granskade former nu lagrats i TMX.
- Totalt för resursen: 99/118 rader täckta (9 tidigare + 90 nya). 19 återstår.


## Batch 4 och slutavstämning

- De sista 19 nya raderna har radgranskats; 8 måltexter korrigerades och samtliga 19 API-readback-verifierades. Batchen innehåller inga pluralformer.
- Rättelserna ger konsekvent termen inloggningsuppgifter, förtydligar autofyllens reservläge och installation, rättar sorteringsbeskrivningar och gör fel vid QR-avläsning mer användarvänligt.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar; informationsnotisen om att FAQ expanderas till ”Vanliga frågor” är avsiktlig. 0 platshållaravvikelser.
- Slutavstämning: 118/118 API-rader täckta, inklusive de 9 historiskt granskade stabila ID:n som inte gjordes om. 109 nya rader granskade, 21 korrigeringar sparade och API-readback-verifierade; 0 tomma live-mål, tidigare historikavvikelser eller TMX-missar. TMX innehåller samtliga 119 former (109 nya former och 9 tidigare granskade poster, en ny rad är pluraliserad).
- Reviewerflaggor ändrades inte eftersom token saknar den behörigheten. Slutavstämning: `passman-android-final-reconciliation.json`.
