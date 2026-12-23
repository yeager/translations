# Kodi game.libretro.mame2003_plus — svensk komplettering och radgranskning

Datum: 2026-12-23. Projektkomponent: `kodi-add-ons-game/game-libretro-mame2003_plus`, språk `sv_se`.

## Statistik och resultat

| Mått | Före | Efter uppladdning |
| --- | ---: | ---: |
| Aktiva strängar | 151 | 151 |
| Översatta | 2 | 151 |
| Oöversatta | 149 | 0 |
| Fuzzy | 0 | 0 |
| Weblate-kontroller som fallerar | 0 | 17 |
| Godkända | 0 | 0 |

Översatte 149 nya strängar och rättade 1 befintlig svensk sträng. En tom `Addon Summary` är skrivskyddad i Weblate och lämnades orörd. API-uppladdningen accepterades för samtliga 150 ändringar. Efter uppladdningen hämtades hela svenska PO-filen och alla 151 källor och mål jämfördes; 0 avvikelser.

Komponenten är olåst. Projektets `translation_review` är aktivt, så uppladdade strängar väntar på granskning och inga strängar markerades godkända.

## Projektaktivitet och källkontext

Källrepot `kodi-game/game.libretro.mame2003_plus` var aktivt: senaste commit `6e6e6e60908a3729e740a60106a8da5af23a8f0b` från 2026-12-18; senaste tagg `0.0.1.113-Piers` från 2026-12-11. Något separat GitHub-releaseobjekt hittades inte. Källans settings XML och addon-metadata användes för att granska sammanhang och identifierera programstyrda värden.

Weblates kompletta export av engelska källfilen gav HTTP 403. Därför byggdes en full käll-PO från samtliga 151 färska API-enheter, med alla källor och kontexter; detta är dokumenterat i `en_gb-source-from-units.po`. Översättningsminnet gav 20 exakta kandidater; varje träff granskades mot sammanhanget. Inga osäkra träffar accepterades automatiskt. API-enheterna innehöll inga TBX-poster; Kodis befintliga terminologilista användes som stöd.

## Validering

- `msgfmt --check --check-format`: full PO och delta passerar.
- `l10n-lint` utan `--gtk`: full PO (med enbart den skrivskyddade tomma sammanfattningen undantagen från missing-translation) och delta passerar.
- Egna jämförelser av källor/kontexter, platshållare, markup, radbrytningar, pluraler, acceleratorer och tekniska/numeriska värden: inga avvikelser.
- `svlang check`: 10,0/10. `svlang svengelska` och `svlang skrivregler`: inga rapporterade problem.
- Hunspell-kandidater granskade och dokumenterade i `hunspell-exceptions.md`; inga vanliga stavfel kvar.
- TBX: inga termer levererades från Kodi Weblate-enheterna; relevanta Kodi-termer kontrollerades med den lokala Kodi-terminologilistan.

## Weblate QA-markeringar

Weblate visar 17 flaggor efter uppladdningen. De granskades i webbredigeraren. Nio `Oförändrad översättning` gäller BIOS-valens maskinläsbara värden (bl.a. `asia`, `unibios40`–`unibios10`, `asia-aes`) och `japana`; dessa måste bevaras exakt. Två `Flera versaler` gäller etablerade tekniska förkortningar `BIOS` och `DIP`. Sex `Återanvänd översättning` gäller korta etiketter som `Mus`, `Ljuspistol`, `Ljud`, `Samplingsfrekvens`, `Kantutjämning` och `Genomskinlighet`; de är avsiktliga och sammanhangsmässigt korrekta, men Weblate-flaggan lämnades kvar. Inga kontroller avfärdades eller tystades.

## Blockerare

Källfilens exportendpoint nekade åtkomst (403); den fullständiga källkatalogen rekonstruerades från API-enheterna i stället. Weblate rapporterar 17 QA-flaggor som dokumenterats ovan. Granskargodkännande inväntas enligt projektets arbetsflöde.
