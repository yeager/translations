# Nextcloud Core: svensk granskning (2026-12-13)

Granskningen gjordes mot den aktuella Transifex-exporten och sparad svensk TM. Varje sträng i resursen har nu täckts av minst en av dessa kontroller: redan granskad i Transifex, exakt träff i granskad TM eller manuell radgranskning.

## Resultat

- Aktuell resurs: 624 strängar; 0 tomma.
- 65 strängar var redan markerade som granskade i Transifex.
- 62 ytterligare strängar matchade exakt granskad svensk TM.
- Samtliga 497 återstående strängar har radgranskats manuellt i 13 block.
- 78 översättningar korrigerades och verifierades med API-avläsning efter skrivning.
- De övriga manuellt granskade översättningarna behölls.

Transifex-exporten visar fortfarande 65 granskade strängar. Inga nya granskningsmarkeringar sattes; ändringarna skickades in som översättningar och verifierades via API.

## Kvalitetskontroller

Varje manuellt batchunderlag innehåller PO, granskningsbeslut och verktygsresultat. Batch 12 täckte 40 rader och korrigerade sex formuleringar; batch 13 täckte de sista 17 raderna och korrigerade fyra. `svlang` skrivregler, svengelska och konsekvenskontroll kördes för varje batch. `l10n-lint` och `msgfmt --check` kördes också; inga fel hittades. Hunspell-resultaten sparades separat för bedömning av tekniska namn, identifierare och produkttermer.

## Underlag

`nextcloud-core-live.json` och `nextcloud-core-after.json` innehåller aktuell API-data före respektive efter arbetet. `nextcloud-core-tm-match.json` dokumenterar TM-jämförelsen och `nextcloud-core-unmatched-for-review.json` listar de ursprungliga raderna som behövde manuell granskning. Batchfilerna innehåller varje granskad rad, ändringar och kvalitetskontroll.
