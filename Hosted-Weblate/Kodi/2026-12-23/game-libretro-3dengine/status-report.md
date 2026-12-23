# Kodi game.libretro.3dengine — svensk komplettering

Datum: 2026-12-23. Komponent `kodi-add-ons-game/game-libretro-3dengine`, språk `sv_se`.

## Resultat och statistik

| Mått | Före | Efter |
| --- | ---: | ---: |
| Aktiva strängar | 13 | 13 |
| Översatta | 12 | 13 |
| Oöversatta | 1 | 0 |
| Fuzzy | 0 | 0 |
| Fallerande kontroller | 0 | 0 |
| Godkända | 0 | 0 |

Översatte den sista strängen, `VR enable in modelviewer` → `Aktivera VR i modellvisaren`. API-uppladdningen lyckades. Hela serverfilen hämtades efteråt och strängen matchar lokalt granskad fil exakt. Projektet har `translation_review` aktivt; godkännande väntar enligt arbetsflödet.

## Källaktivitet och sammanhang

Källrepots senaste commit är `472a5264f1afbe09b198deafe74711d0e2c6702b`, daterad 2026-12-19. Repot saknar taggar och GitHub saknar publicerade releaseobjekt. Add-on-metadata anger version `1.0.0.33`; källan har alltså färsk commit inom 24 månader och projektet är aktivt. Inställningen `3dengine-modelviewer-vr-enable` i `settings.xml` bekräftar att strängen är en användarvänd inställningsetikett med alternativen enabled/disabled.

Weblates engelska PO-export svarade 403. Den kompletta källfilen hämtades i stället från Kodis Git-spegel och jämfördes kontext för kontext med samtliga 13 Weblate-enheter.

## Validering

- `msgfmt --check --check-format`: full PO och delta godkända.
- `l10n-lint` utan `--gtk`, både med och utan Kodis terminologilista: inga problem.
- `svlang check`: 10,0/10. `svlang svengelska` och `svlang skrivregler`: inga problem.
- Hunspell kördes. Kvarvarande okända ord är namn/tekniska termer (`libretro`, `GL`, `OSD`, `VR`) och tidigare sammansättningar.
- TBX/Kodi-terminologi kontrollerades genom den lokala Kodi-terminologilistan; inga relevanta poster motsade översättningen.
- Egna jämförelser av alla källor och kontexter, platshållare, markup, radbrytningar, pluraler och acceleratorer: inga avvikelser. Endast `#30011` ändrades.

## Kvarstående kvalitetsnotering

En äldre sträng, `Discard hack enable` → `Aktivera discard hack`, innehåller engelska. Libretro-dokumentationen listar inställningen men beskriver inte vad funktionen gör. Den lämnades därför utanför den här ensträngsdeltan i väntan på bättre tekniskt sammanhang. Den nya ändringen och serverfilen är fullständigt verifierade.
