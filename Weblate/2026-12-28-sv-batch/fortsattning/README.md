# Fortsatt svensk granskning, 28 december 2026

Gameplane är undantaget. Den överordnade mappen innehåller ursprunglig inventering och begränsningar.

## Resultat

Abstract Play backend, Meadowboards fyra aktiverade komponenter, fem CurveMole-insticksmoduler och CurveMoles gettext-katalog är översatta enligt Weblate. CurveMoles Qt-katalog är delvis översatt. Övriga komponenter har varierande återstående arbete.

Gettext-katalogen har 2 153 av 2 153 översatta poster och noll lokala l10n-lint-fel. Samtliga 2 153 poster återlästes från Weblate utan skillnader mot den lokala katalogen. Weblate rapporterade 39 poster med kontroller, främst oförändrade facknamn och matematiska uttryck. Se core-weblate-checks.json. Qt-katalogen hade 242 av 2 150 översatta poster vid inventeringen. De 175 posterna i den manuella delkatalogen kompilerades med lrelease6. Nio pluralposter rättades efter återläsning och kontrollerades på Weblate.

## Weblate vid senaste inventering

| Komponent | Översatta | Totalt | Fuzzy | Fallerande kontroller |
|---|---:|---:|---:|---:|
| omniget/frontend-json | 714 | 12438 | 0 | 0 |
| helixscreen/helixscreen | ej åtkomlig | – | – | – |
| darktable/darktable-ui | ej åtkomlig | – | – | – |
| musacad/musacad | 51 | 5867 | 5816 | 41 |
| abstract-play/frontend | 97 | 2443 | 0 | 0 |
| abstract-play/gameslib | 1 | 5695 | 0 | 0 |
| abstract-play/gameslib-results | ej åtkomlig | – | – | – |
| abstract-play/backend | 82 | 82 | 0 | 0 |
| libreget/frontend | ej åtkomlig | – | – | – |
| scanopy/scanopy | ej åtkomlig | – | – | – |
| nextcloud-budget/budget | 66 | 4431 | 0 | 1 |
| ferret/app | 59 | 4162 | 0 | 0 |
| yumaplayer/yumaplayer | ej åtkomlig | – | – | – |
| openhangar/openhangar | ej åtkomlig | – | – | – |
| openexpress/openexpress | 27 | 2406 | 0 | 1 |
| neodb/neodb | 52 | 2247 | 0 | 0 |
| meadowboard/server | 278 | 278 | 0 | 1 |
| meadowboard/web | ej åtkomlig | – | – | – |
| meadowboard/app-github | 19 | 19 | 0 | 0 |
| meadowboard/app-forgejo | 19 | 19 | 0 | 0 |
| meadowboard/app-triage | 44 | 44 | 0 | 2 |
| curvemole/interface-qt | 242 | 2150 | 0 | 14 |
| curvemole/messages-gettext | 2153 | 2153 | 0 | 39 |
| curvemole/plugin-cosmic-ray-removal | 80 | 80 | 0 | 0 |
| curvemole/plugin-fityk-importer | 42 | 42 | 0 | 3 |
| curvemole/plugin-ruby-fluorescence-pressure-monitor | 181 | 181 | 0 | 4 |
| curvemole/plugin-x-axis-calibration | 64 | 64 | 0 | 1 |
| curvemole/plugin-spe-manager | 106 | 106 | 0 | 6 |
| curvemole/website | 3 | 532 | 0 | 0 |
| rotorflight/rotorflight-configurator | ej åtkomlig | – | – | – |
| pokemon-studio/pokemon-studio | ej åtkomlig | – | – | – |

Aktivering nekades med HTTP 403 för tio komponenter, inklusive darktable. Det krävs rättigheter att skapa översättningsfil eller aktivering av projektets ansvariga. Se även activation-results.json i överordnad mapp.

## Kontroller och begränsningar

Granskningen använder svlang, hunspell sv_SE, svenskt översättningsminne och svensk FOSS-terminologi samt l10n-lint och msgfmt. Kontrollerna ger stöd för granskning och visar inte att varje formulering är semantiskt riktig. De lokala lintresultaten innehåller varningar. Weblate kan ändras av andra bidragsgivare efter inventeringen.

Uppladdningsloggarna visar accepterade poster. Befintliga översättningar behölls vid vanlig import. Namngivna rättelser laddades upp separat. Skripten kräver lokal autentisering som inte ingår i arkivet. Maskinutkast i överordnad mapp är fortfarande utkast.
