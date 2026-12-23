# Transifex App — svensk komplettering och kontroll (2026-12-23)

## Resultat

Den aktuella Transifex App-resursen är redan helt översatt: **8 390/8 390 strängar** och **69 902/69 902 ord**. Den färska API-läsningen hittade **0 oöversatta strängar**. I den här körningen lades **0 nya översättningar** till och **1 befintlig sträng rättades**. En felaktig öppnande `<a>`-tagg rättades till `</a>` i en svensk målsträng och verifierades genom exakt API-läsning. Inget annat skickades upp.

## Statistik före och efter

| Mått | Före | Efter |
| --- | ---: | ---: |
| Översatta strängar | 8 390 | 8 390 |
| Oöversatta strängar | 0 | 0 |
| Översatta ord | 69 902 | 69 902 |
| Granskade strängar | 280 | 280 |
| Korrekturlästa strängar | 0 | 0 |
| Nya strängar | 0 | 0 |
| Rättade strängar i denna körning | – | 1 |

Efterstatistiken är hämtad från Transifex API efter uppladdningen. 8 110 strängar är fortfarande markerade som ogranskade. Detta jobb kompletterade och kontrollerade den aktuella resursen samt rättade en tydlig markupbrist; det är inte en fullständig manuell radgranskning av alla 8 390 befintliga översättningar.

## Projektaktivitet och release

Transifex App är en SaaS-tjänst och har ingen separat versionsrelease för den här lokaliseringsresursen. Projektet är aktivt: resursen ändrades senast 2026-12-22 17:32 UTC och svensk översättningsaktivitet registrerades 2026-12-23 05:10 UTC.

## Validering

- `msgfmt --check --check-format`: källfil, full svensk katalog och ensträngsdeltan passerar.
- `l10n-lint --language sv --terminology` utan `--gtk`: full fil 0 tomma mål, 66 varningar och 2 HTML-fel. Båda felen orsakas av felaktiga öppnande `<a>`-taggar i engelska källsträngar; svenska målsträngar har korrekta avslutande `</a>`-taggar. Ensträngsdeltan visar samma källformatsfel.
- Egna jämförelser av 8 501 pluralformer, ICU-variabler, printf-platshållare, markup, radbrytningar och URL:er hittade inga oförklarade skillnader. Två markupflaggor är dokumenterade fel i engelska källor.
- `svlang skrivregler`: inga skrivregelfel i den ändrade strängen. `svlang svengelska`: inga anglicismer i den ändrade strängen.
- `hunspell-sv`: den ändrade strängen flaggar endast kodvariabeln `styles` i HTML-attributet. Fullfilens kandidater innehåller också produktnamn, kod, variabler och UI-etiketter; de har inte manuellt bedömts en och en i detta kompletteringsjobb.
- Transifex ordlista: 540 engelska termer finns via API, men API-resursen innehåller inga svenska termmotsvarigheter. Ingen osäker TM-träff användes. Fullständiga QA-undantag finns i [qa-exceptions.md](qa-exceptions.md).

## API-arkiv

`resource-strings.json` och `resource-translations.json` är aktuella API-snapshots. `source.po` och `target.po` är rekonstruerade kontrollfiler från snapshotsen. `target-original-before-markup-fix.po`, `delta-markup-correction.po`, `target-markup-correction.diff` och `markup-correction-readback*.json` dokumenterar ändringen. `statistics-sv.json` och `statistics-sv-after.json` innehåller statistik före/efter. Projekt-, språk-, resurs-, ordliste-, validerings- och releaseuppgifter finns också sparade här. API-token finns inte i arkivet.
