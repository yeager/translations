# Bazzite Portal — svenska på Hosted Weblate

Granskad 2026-12-23. [App-komponenten på Hosted Weblate](https://hosted.weblate.org/projects/bazzite-portal/app/sv/).

## Förkontroll

- Senaste release `v0.9.6` publicerades 2026-12-15. Senaste upstream-commit `07415dad1f7877a409a695b820e70d3e35fcc2b4` är från 2026-12-17; projektet är aktivt och releasen är yngre än 24 månader.
- Projektet innehåller `app` (gettext PO) och `glossary` (TBX). App-komponenten var olåst och projektets granskning är avstängd.
- Svenska före: 600/600 översatta (100 %), 0 fuzzy, 0 flaggor. Fullständig engelsk käll-PO och svensk PO hämtades en gång var.

## Ändring och resultat

- 0 nya översättningar, 1 befintlig rättad: `Refresh` → `Uppdatera` i knappen som läser in aktuell systemstatus. Källkoden visar att knappen anropar `_refresh_system`; samma källsträng används också som ett opåverkat D-Bus-anropsnamn via `N_`, som är en no-op.
- Efter: 600/600 översatta (100 %), 0 fuzzy, 2 Weblate-flaggor. API-läsningen efter uppladdningen matchade exakt.
- De två flaggade enheterna är `Update` och `Refresh`, båda översatta med `Uppdatera`. TBX-ordlistan anger uttryckligen `Refresh` → `Uppdatera`; Weblate markerar återanvändningen men ordvalet är korrekt och konsekvent. Flaggan har lämnats synlig.
- `Bazzite Portal` har tom `msgstr` men Weblate state 100 (skrivskyddad). Programkoden räknar upp namnet i `_FIXED_NAMES`, så originalnamnet visas och ska inte översättas. Detta är också den enda tomma posten i PO-exporten.

## Validering

- `msgfmt --check`: fullfil parsas, 599 översatta + 1 tom, skrivskyddad varumärkespost; deltafilen parsas med 1 översatt post och utan varningar.
- `l10n-lint` utan `--gtk`, hela filen med TBX-termer: 0 varningar och en rapporterad tom `Bazzite Portal`-post. API-state och programkod verifierar att posten är read-only och varumärket fast. Deltafilen med engelsk deltareferens och TBX: 0 fel, 0 varningar.
- Hunspell `sv_SE`: 262 förekomster/91 unika granskade kandidater i hela filen; se `hunspell-exceptions.md`. Ändrad delta har 0 träffar.
- `svlang svengelska`, `svlang skrivregler` och konsekvenskontroll: inga problem.
- Egen helfilskontroll: 0 platshållar-, plural-, markup-, URL-, radbrytnings- eller ampersandsavvikelser.
- TBX: 87 termposter, giltig XML. Den officiella termen `Refresh` → `Uppdatera` bekräftar valet. `l10n-lint` hittade inga andra TBX-avvikelser.

## Arkiv

Kompletta original, granskad PO, delta, diff, källkodskontext, API-förkontroller, före-/efterstatistik, TBX och valideringsresultat finns i katalogen.
