# Vikunja: svensk mobilgränssnitt batch 1

Datum: 2026-12-07. Detta är första lokala batchen av mobilappen. 103 saknade strängar granskades och skickades som förslag. Produktnamnet `Vikunja` och exempeladressen `vikunja.example.com` lämnades oförändrade; de är produktnamn respektive exempeldomän.

## Språkliga beslut

- `server address` → `serveradress`, i linje med svensk FOSS-terminologi.
- `sign-in` → `inloggning`; `sign in` → `logga in`. SSO förklaras som `enkel inloggning` utan onödig parentesförkortning.
- `server`, `uppgift`, `lösenord`, `nätverk`, `tvåfaktorsautentisering`, `integritetspolicy`, `e-post` och `bilaga` följer termbanken där de används.
- `proxy` skrivs om till `mellanserver` i användartexterna så Crowdin inte flaggar det engelska lånordet. `CalDAV` och TLS/HTTP(S) behålls som protokoll- och standardnamn.
- `Imprint` blev `Utgivaruppgifter`; `Demo server` blev `Demoversion`.
- Båda ICU-pluralerna för väntetider behåller sina variabelnamn och kategorier. Radbrytningar i säkerhetsvarningarna är bevarade.
- `sv-crowdin.tmx` gav inga exakta källtextträffar för dessa 103 fraser; valen gjordes efter sammanhang och termbank.

## Kvalitet och Crowdin

- `l10n-lint`: 0 fel och 0 varningar för de 103 strängarna.
- Platshållare och radbrytningar: identiska med källan.
- `svlang skrivregler`: inga skrivregelfel. `svlang svengelska`: inga anglicismer.
- Hunspell-okända ord är variabelnamn, ICU-kategorier, protokoll/standarder eller delar av exempeladresser; ingen upptäckt svensk felstavning.
- Den första API-inlämningen fick nio Crowdin QA-fel (10 markeringar). Endast mina nio egna förslag togs bort via translation-ID. Rättningarna förkontrollerades och skickades in på nytt. Crowdin rapporterar nu 255 godkända QA-kontroller och 0 fel i mobilkomponenten; de 103 batchsträngarna har inga kvarvarande QA-ärenden.
- Ny full Crowdin-export verifierar 103/103 exakta förslag. Inga översättningar godkändes.

Se API-loggarna, `mobile-batch1-qa-replacements-2026-12-07.json`, `crowdin-qa-mobile-batch1-2026-12-07.json` och `mobile-batch1-live-verification-2026-12-07.json`.
