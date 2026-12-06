# Warehouse: svensk l10n-granskning

Datum: 2026-12-06  
Projekt: [flattool/Warehouse på Weblate](https://weblate.fyralabs.com/projects/flattool/warehouse/sv/)  
Fil: `po/sv.po`

## Resultat

Hela svenska PO-filen hämtades från Weblate före redigering. Den innehåller 417 aktiva strängar och 89 obsolete-poster. Vid start var 187 aktiva strängar översatta, 161 markerade fuzzy och 69 tomma. Alla 417 aktiva strängar är nu översatta; 329 poster ändrades. Samtliga 89 obsolete-poster lämnades orörda.

Granskningen omfattade alla aktiva strängar, inklusive redan godkänd text. Felaktiga fuzzy-förslag ersattes utifrån källtext och produktkontext. Terminologin har samordnats: `fjärrkälla`, `körtidsmiljö`, `ögonblicksbild`, `paket` och `program`. Den personliga termbanken `yeager/swedish-tm` gav 11 exakta matchningar; de granskades i sammanhang. Flatpak-domänens val kontrollerades mot `swedish-foss-terminology`.

## Kontroller

- `l10n-lint` på 417 aktiva poster: 0 fel och 0 varningar.
- Platshållare: kontrollerade med linter; inga avvikelser.
- `svlang skrivregler`: 0 fynd.
- Hunspell-SV 2026.12.5: kvarvarande kandidater är namn, filändelser, produkttermer och avsiktliga sammansättningar; inga stavfel identifierades.
- `msgfmt --check`: klar utan fel.
- Obsolete-strängar: bevarade oförändrade.

## Inskickningsstatus

Inskickningen är inte gjord. Fyralabs Weblate kräver inloggning; den tillgängliga webbläsarsessionen är utloggad och ingen Weblate-token hittades i Secret Service. Den granskade filen är redo att importeras via Weblate när autentisering finns. Ingen lokal tidigare inskickning för Warehouse hittades i arbetsplanen.

## Arkivfiler

- `sv-original.po` – fullständig hämtad originalfil.
- `sv-reviewed.po` – fullständig granskad fil.
- `po-diff.json` – alla ändringar mot original.
- `l10n-lint-reviewed.json`, `svlang-skrivregler.json`, `hunspell-sv-raw.txt` – kvalitetskontroller.
- `swedish-tm-exact-matches.json`, `terminology-check.tsv` – TM- och terminologigranskning.
- `weblate-status.json` – täckning och status för inskickning.
