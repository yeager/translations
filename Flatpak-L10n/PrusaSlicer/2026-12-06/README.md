# PrusaSlicer — svensk appkatalog

En ny svensk huvudkatalog har skapats från den aktuella upstream-mallen `PrusaSlicer.pot`. Detta är appens egen l10n, skild från wxWidgets beroendets systemdialoger. Katalogen använder endast locale `sv`.

## Omfattning och kontroll

- 2 890 av 2 890 aktiva strängar översatta (100 %).
- 0 tomma strängar, 0 fuzzy strängar och inga pluralposter i källmallen.
- Källmallens POT-datum: 2026-11-03; PO-revisionsdatum: 2026-12-06.
- `msgfmt --check --statistics`: 2 890 översatta meddelanden; PO-filen kompilerar.
- Platshållarkontroll: inga avvikelser i printf-, klammer- eller G-kodvariabler.
- `svlang svengelska`: inga träffar; skrivregler: inga kvarvarande stavfel.
- `l10n-lint`: 0 fel. Varningar är främst meningsskiljetecken i verktygstips; procentkontrollen för `%1%`-formatplatshållare är avstängd i rapporten eftersom den ger falska positiva.
- Hunspell-rapporten innehåller produktnamn, maskinvariabler, tekniska ord och sammansättningar som behöver manuell bedömning; den är en granskningslista, inte en lista med 487 bekräftade stavfel.

## Terminologi

Den separata `prusaslicer-terminology.csv` dokumenterar termer och kontext. Exempel: `G-code` → `G-kod`, `nozzle` → `munstycke`, `extruder` → `extruder`, `bed` → `bädd`, `brim` → `vidhäftningskant`, `wipe tower` → `rensningstorn`, `ramming` → `filamentpressning`, `fuzzy skin` → `ruggig yta`, `infill` → `utfyllnad`, `perimeter` → `perimeter`. Generiska termbanksträffar avvisas när de inte passar PrusaSlicers funktion eller UI-kontext.

## Filer

- `PrusaSlicer_sv.po` — komplett svensk appkatalog.
- `PrusaSlicer.pot` — källmall från upstream.
- `sv-wx_locale.po` — den ursprungliga wxWidgets-referenskopian. Den granskade och kompletta katalogen finns i `wxWidgets/2026-12-08/`.
- `progress.json`, `placeholder-check.json`, `l10n-lint.json`, `svlang-*.json`, `hunspell-sv-raw.txt` — QA-resultat.

Upstream hade ingen svensk huvudkatalog när arbetet startade. Innan katalogen skickas till PrusaSlicer behöver underhållarnas process för att lägga till en ny locale följas, inklusive bygg- och runtime-registrering.

Källor: [PrusaSlicer localization](https://github.com/prusa3d/PrusaSlicer/tree/master/resources/localization), [localization guide](https://github.com/prusa3d/PrusaSlicer/wiki/Localization-guide), [releases](https://github.com/prusa3d/PrusaSlicer/releases).
