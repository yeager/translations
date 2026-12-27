# Svensk Weblate-granskning 2026-12-27

Actual Budget är pausat på begäran. Ingen omröstning genomfördes.

| Projekt / komponent | Före (översatta / totalt, fuzzy, kontroller) | Efter | Ändrade | Status |
|---|---|---|---:|---|
| athena / app | 446/484, 0, 37 | 484/484, 0, 39 | 38 | Servervärden verifierade; nya och fuzzy behandlade |
| alya-music / alya-music | 254/255, 1, 3 | 255/255, 0, 3 | 1 | Servervärden verifierade; nya och fuzzy behandlade |
| alya-music / alya-music2 | 1554/1749, 0, 34 | 1749/1749, 0, 44 | 195 | Servervärden verifierade; nya och fuzzy behandlade |
| afinity-yet-another-jellyfin-client / afinity | 3867/4241, 3, 19 | 4241/4241, 0, 62 | 374 | Servervärden verifierade; nya och fuzzy behandlade |
| aurora-store / aurorastore-translations | 501/878, 50, 32 | 878/878, 0, 37 | 377 | Servervärden verifierade; nya och fuzzy behandlade |
| adventurelog / web-app | 1602/2364, 323, 12 | 1689/2364, 277, 14 | 87 | Servervärden verifierade; 704 återstår för språkgranskning |

## Återstående

- AnimatedArchitecture: core och spigot-core låsta i Weblate. Spigot: en lokalt rättad sträng, uppladdning nekad med 403. Core: 246/246 översatta; kvalitetskontroller återstår.
- Andor’s Trail: user-interface har sju lokala rättningar, ännu ej uppladdade. game-content har 24 092 maskinella utkast av 24 092 oöversatta. Endast ett litet urval är språkgranskat. Ingen uppladdning innan hela komponenten är färdig. Glossary behöver separat granskning.
- AdventureLog: 87 av 762 oöversatta/fuzzy behandlade. Övriga utkast kräver språkgranskning. 277 fuzzy återstår enligt serverstatistik.
- Fullständiga filkontroller har körts på syntetiskt PO-format och ändrade strängar. Weblates egna kontroller visar kvarstående varningar. I synnerhet kontroller som gäller identiska egennamn och format behöver klassificeras. TBX och separat hunspell-sv saknas som kommandon. Hunspell med sv_SE användes. Ingen fullständig TBX-verifiering har gjorts.
- Övriga komponenter (ordlistor, metadata och fastlane) har hämtats där tillgängligt men har inte genomgått full radgranskning.

## Senaste identifierade releaser

- Athena 1.8: 2026-01-18.
- Alya Music v9.12.3: 2026-12-25.
- AFinity v0.12.16-beta: 2026-12-26.
- AnimatedArchitecture 0.7.2: 2025-03-15.
- AdventureLog v0.14.0: 2026-11-24.
- Andor’s Trail v0.8.19: 2026-11-11.
- Aurora Store: senaste release inte verifierad.

Original, ändringslistor, diffar, valideringsloggar och serverfiler finns under .weblate-seven/. Enskilda verifierade komponenter arkiverade på github.com/yeager/translations under Weblate/2026-12-27.
