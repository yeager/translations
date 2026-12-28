# Svensk Weblate-granskning, 28 december 2026

Gameplane hoppades över på användarens begäran. Övriga komponenter kontrollerades via Weblate API med begränsad anropstakt.

Weblate bekräftade 1,023 accepterade strängar. Svenska är aktiverat i 21 komponenter, varav 20 aktiverades under arbetet. 10 komponenter saknar fortfarande svenska. Ingen av de aktiva komponenterna är färdigöversatt.

## Resultat per komponent

| Komponent | Svenska | Översatta / totalt |
|---|---|---:|
| [omniget/frontend-json](https://hosted.weblate.org/projects/omniget/frontend-json/) | Aktiv | 680 / 12438 |
| [helixscreen/helixscreen](https://hosted.weblate.org/projects/helixscreen/helixscreen/) | Ej aktiv, aktivering nekad | — |
| [darktable/darktable-ui](https://hosted.weblate.org/projects/darktable/darktable-ui/) | Ej aktiv, aktivering nekad | — |
| [musacad/musacad](https://hosted.weblate.org/projects/musacad/musacad/) | Aktiv | 51 / 5867 |
| [abstract-play/frontend](https://hosted.weblate.org/projects/abstract-play/frontend/) | Aktiv | 89 / 2443 |
| [abstract-play/gameslib](https://hosted.weblate.org/projects/abstract-play/gameslib/) | Aktiv | 1 / 5695 |
| [abstract-play/gameslib-results](https://hosted.weblate.org/projects/abstract-play/gameslib-results/) | Ej aktiv, aktivering nekad | — |
| [abstract-play/backend](https://hosted.weblate.org/projects/abstract-play/backend/) | Aktiv | 0 / 82 |
| [libreget/frontend](https://hosted.weblate.org/projects/libreget/frontend/) | Ej aktiv, aktivering nekad | — |
| [scanopy/scanopy](https://hosted.weblate.org/projects/scanopy/scanopy/) | Ej aktiv, aktivering nekad | — |
| [nextcloud-budget/budget](https://hosted.weblate.org/projects/nextcloud-budget/budget/) | Aktiv | 50 / 4431 |
| [ferret/app](https://hosted.weblate.org/projects/ferret/app/) | Aktiv | 52 / 4162 |
| [yumaplayer/yumaplayer](https://hosted.weblate.org/projects/yumaplayer/yumaplayer/) | Ej aktiv, aktivering nekad | — |
| [openhangar/openhangar](https://hosted.weblate.org/projects/openhangar/openhangar/) | Ej aktiv, aktivering nekad | — |
| [openexpress/openexpress](https://hosted.weblate.org/projects/openexpress/openexpress/) | Aktiv | 23 / 2406 |
| [neodb/neodb](https://hosted.weblate.org/projects/neodb/neodb/) | Aktiv | 45 / 2247 |
| [meadowboard/server](https://hosted.weblate.org/projects/meadowboard/server/) | Aktiv | 0 / 278 |
| [meadowboard/web](https://hosted.weblate.org/projects/meadowboard/web/) | Ej aktiv, aktivering nekad | — |
| [meadowboard/app-github](https://hosted.weblate.org/projects/meadowboard/app-github/) | Aktiv | 0 / 19 |
| [meadowboard/app-forgejo](https://hosted.weblate.org/projects/meadowboard/app-forgejo/) | Aktiv | 0 / 19 |
| [meadowboard/app-triage](https://hosted.weblate.org/projects/meadowboard/app-triage/) | Aktiv | 0 / 44 |
| [curvemole/interface-qt](https://hosted.weblate.org/projects/curvemole/interface-qt/) | Aktiv | 29 / 2150 |
| [curvemole/messages-gettext](https://hosted.weblate.org/projects/curvemole/messages-gettext/) | Aktiv | 0 / 2153 |
| [curvemole/plugin-cosmic-ray-removal](https://hosted.weblate.org/projects/curvemole/plugin-cosmic-ray-removal/) | Aktiv | 1 / 80 |
| [curvemole/plugin-fityk-importer](https://hosted.weblate.org/projects/curvemole/plugin-fityk-importer/) | Aktiv | 0 / 42 |
| [curvemole/plugin-ruby-fluorescence-pressure-monitor](https://hosted.weblate.org/projects/curvemole/plugin-ruby-fluorescence-pressure-monitor/) | Aktiv | 0 / 181 |
| [curvemole/plugin-x-axis-calibration](https://hosted.weblate.org/projects/curvemole/plugin-x-axis-calibration/) | Aktiv | 0 / 64 |
| [curvemole/plugin-spe-manager](https://hosted.weblate.org/projects/curvemole/plugin-spe-manager/) | Aktiv | 0 / 106 |
| [curvemole/website](https://hosted.weblate.org/projects/curvemole/website/) | Aktiv | 2 / 532 |
| [rotorflight/rotorflight-configurator](https://hosted.weblate.org/projects/rotorflight/rotorflight-configurator/) | Ej aktiv, aktivering nekad | — |
| [pokemon-studio/pokemon-studio](https://hosted.weblate.org/projects/pokemon-studio/pokemon-studio/) | Ej aktiv, aktivering nekad | — |

## Granskning och begränsningar

De uppladdade filerna innehåller manuellt valda vanliga gränssnittsetiketter, granskade Qt-etiketter och ett mindre urval från samstämmiga översättningsminnen. Befintliga översättningar lämnades orörda med konfliktläget ignore. Resultaten kontrollerades genom att läsa tillbaka Weblates statistik.

Övriga utkast är maskinöversättningar och minnesmatchningar. De har inte fullständig semantisk granskning och ska inte betraktas som färdiga. De laddades inte upp. Utkasten innehåller även tomma översättningar där kontroller underkände resultatet.

Granskningen använde svlang (urval om högst 200 texter per komponent), hunspell med sv_SE, swedish-tm, swedish-foss-terminology och l10n-lint. Terminologiträffar är granskningsförslag. De maskinella utkasten har kvarstående fel och varningar enligt qa-reports.zip.

Darktable-filen är kopian från arkivet 2026-12-22. Weblate nekade skapande av svenska med HTTP 403, så filen kunde inte laddas upp. Även andra nekade komponenter behöver hanteras av respektive projektadministratör.

För tre komponenter kunde Weblate inte exportera källfilen i PO-format. Där användes upstream-filer lokalt. Två Qt-urval laddades upp, medan OpenHangar förblev blockerat för aktivering.

## Arkivets innehåll

- reviewed-imports, reviewed-qt och reviewed-tm innehåller de lokala urvalen, inklusive urval för blockerade komponenter.
- drafts-machine-review-required innehåller preliminära utkast.
- qa-reports.zip innehåller automatiska granskningsrapporter.
- JSON-filerna innehåller status, antal och verifierade uppladdningsresultat.
- Skripten visar den lokala granskningen och kräver lokala språkverktyg och minnesfiler. Inga autentiseringsuppgifter ingår.
