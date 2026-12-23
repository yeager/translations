# Kodi game.libretro.px68k — svensk komplettering och radgranskning

Datum: 2026-12-23. Projektkomponent: `kodi-add-ons-game/game-libretro-px68k`, språk `sv_se`.

## Statistik och resultat

| Mått | Före arbetet | Efter uppladdning |
| --- | ---: | ---: |
| Aktiva strängar | 368 | 368 |
| Översatta | 44 | 368 |
| Oöversatta | 324 | 0 |
| Fuzzy | 0 | 0 |
| Underkända Weblate-kontroller | 2 | 23 |
| Godkända | 0 | 0 |

324 strängar översattes. 10 befintliga svenska strängar rättades i den första uppladdningen. Efter fortsatt radgranskning rättades dessutom två av de nyöversatta ljudbeskrivningarna: “Limiteraren komprimerar höga ljudpartier” blev “Begränsaren komprimerar starka ljudpartier.” Den korrigeringsdeltan innehåller endast dessa två strängar. Uppföljningsuppladdningen lästes tillbaka exakt via API. En full kontroll av Weblate-enhets-API:t visar att samtliga 368 servermål matchar den lokalt granskade filen.

Den aktuella komponentlistan innehåller 449 komponenter. Komponenten är olåst. Projektets `translation_review` är aktiverat, så uppladdade strängar väntar på granskargodkännande; inga strängar har markerats godkända av denna uppladdning.

## Projektaktivitet och källkontext

GitHub saknar separat releaseobjekt för tillägget. Kodi anger version 0.15.0.36, släppt 2026-06-02. Senaste källcommit är `8eed0969d68ce7d0be651658264d21a202b4d410`, daterad 2026-12-19; projektet är aktivt inom 24 månader. Käll-PO och Weblate-enheternas källnycklar jämfördes. Inställnings-XML och tilläggets metadata användes för sammanhang.

## Validering

- `msgfmt --check --check-format`: full PO, full delta och korrigeringsdelta passerar.
- `l10n-lint` utan `--gtk`: 0 fel i fullfilen och korrigeringsdeltan. Korrigeringsdeltan har 0 varningar; `svlang skrivregler` hittade inga fel, `svlang svengelska` inga anglicismer och Hunspell flaggade endast de tekniska sammansättningarna `ADPCM-kanalens` och `OPM-kanalens`. Fullfilens 41 varningar gäller programstyrda procentval (0–100 % och 105–200 %) som måste behålla exakta värden. Korrigeringsdeltan har 0 varningar.
- `svlang check`: kört på samtliga mål; ovanliga ord är huvudsakligen tekniska namn, kodvärden och etiketter. `svlang skrivregler` flaggar 41 procentval och två numeriska tangentbordsetiketter (komma och punkt); samtliga värden är avsiktliga. De sex sprite-/spritesflaggorna är dokumenterade eftersom “2D-bild” ändrar emulatorns tekniska betydelse.
- `hunspell-sv`: kandidaterna granskades och dokumenterades i `hunspell-exceptions.md`. Den nya formen “Begränsaren” är korrekt och stöds av den granskade termen `Limiter` → `Begränsare`.
- Kodi-TBX: 105 par och 23 relevanta källtermer kontrollerades. `swedish-tm`-sökningarna gav ingen exakt PX68k-träff; osäkra förslag användes inte.
- Egna jämförelser av printf-platshållare, ICU-pluralformer, markup, radbrytningar och tekniska värden: 0 avvikelser i den granskade filen efter korrigering.
- Weblate rapporterar 23 underkända kontroller. UI-kontrollen identifierade flaggor av typerna `same`, `reused` och `multiple_capital`; de gäller bland annat identiska tekniska värden, legitima återanvända översättningar och MIDI. De är dokumenterade som kvarstående Weblate-flaggor och har inte tystats eller godkänts.

## Blockerare

Strängarna är översatta och serverfilen matchar den granskade filen, men 23 Weblate-kontroller återstår och projektet kräver granskargodkännande. Därför är komponenten inte godkänd i Weblate ännu.
