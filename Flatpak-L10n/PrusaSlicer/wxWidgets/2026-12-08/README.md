# wxWidgets svensk kataloggranskning

Radgranskad katalog för wxWidgets 3.1, separat från PrusaSlicers egen appöversättning. Källkatalogen hade POT-datum 2017-05-21.

## Resultat

- 1891 aktiva poster; samtliga har nu svensk måltext.
- 96 fuzzy-poster rättades och fuzzy-markeringarna togs bort.
- 123 tomma poster kompletterades.
- 279 poster ändrades totalt, inklusive tydliga äldre stavfel och inkorrekta kodsidnummer.
- PO-revisionsdatum: 2026-12-08.
- 332 obsolete-poster lämnades orörda och verifierades mot källfilen.

## Kvalitetskontroll

- `msgfmt --check --check-format`: godkänd; 1 891 översatta meddelanden.
- `l10n-lint 1.23.35`: 0 fel och 2 varningar. Båda varningarna gäller tangentnamnet `Num .`; kontrollen tolkar decimalpunkten i tangentnamnet som avslutande interpunktion.
- `hunspell-sv`: 341 unika ordkandidater flaggades i hela katalogen. Listan omfattar även API-/produktnamn, kodsidornas namn, tangentbeteckningar och sammansättningar; de är inte alla stavfel. Riktiga träffar i den granskade texten rättades, bland annat stavfel i parentes, initiera, siffror och andra äldre UI-strängar.
- `svlang skrivregler`: en träff för `xxxx`, en oförändrad teknisk platshållare.
- `svlang svengelska`: inga träffar.
- TM och svensk FOSS-terminologi användes för termkontroll; se `terminology-review.md`.

Fullständiga maskinrapporter finns bredvid PO-filen. Inga obsolete-poster ändrades.
