# Kodi game.libretro.bsnes-hd – svensk granskning

- Datum: 2026-12-23
- Källa: [game.libretro.bsnes-hd](https://github.com/kodi-game/game.libretro.bsnes-hd), commit `65a7988ccd4c2d0c44e9a32bb7951a9b1b6f8e0d` (2026-12-19). GitHub Releases saknar en release-post; senaste projektversionen kontrollerades som taggen `10.6.0.20-Piers` (2026-10-26), alltså aktiv inom 24 månader.
- Källfil, settings.xml och addon.xml granskades för sammanhang. Alla 257 aktiva källsträngar kontrollerades; 3 fuzzy-översättningar rättades.

## Resultat

| Mått | Före | Efter |
|---|---:|---:|
| Översatta strängar | 43/257 (16,7 %) | 257/257 (100 %) |
| Oöversatta strängar | 214 | 0 |
| Fuzzy | 3 | 0 |
| Fallerande QA | 0 | 9 (3,5 %, falsklarm dokumenterade i `weblate-qa.md`) |
| Godkända | 0 | 0 |

251 strängar ändrades: 211 nya svenska översättningar och 40 rättningar av befintlig/fuzzy svensk text. Sex tidigare strängar behövde ingen ändring. Ändringarna skickades löpande via API, därefter hämtades hela serverfilen igen. Samtliga 257 måltexter matchar den granskade filen exakt.

## Validering

- `msgfmt --check --check-format`: full fil och delta godkända.
- `l10n-lint --language sv --terminology`: full fil och delta utan anmärkningar (utan `--gtk`).
- Egna jämförelser av alla 257 käll-/målsträngar: platshållare, markup, radbrytningar, tekniska tal/värden, tomma och fuzzy mål: 0 fel.
- `svlang`: naturlighetspoäng 10/10; `svlang svengelska`: inga anglicismer. Stavningsavvikelser från `hunspell-sv` är dokumenterade i `spell-exceptions.md`.
- TBX: unit-endpointen gav tomma `tbx_terms`; Kodi-ordlistan/API saknar en separat TBX-export. Termerna kontrollerades mot settings.xml och källkoden; osäkra TM-träffar godkändes inte automatiskt.

## Blockerare

- Weblate raporterar 9 automatiska QA-flaggor trots fullständig radgranskning. UI-detaljerna visar att alla gäller korrekta återanvända värden/termer, tekniska produkt- eller filnamn och akronymen `SDTV`; se `weblate-qa.md`.
- Inga ändringar återstår i komponenten.
