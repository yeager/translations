# PackageKit – svensk Transifex-granskning

Datum: 2026-12-18  
Resurs: `o:freedesktop:p:packagekit:r:master`  
Källrevision: `93aa60d7643873a4a0c37c706c40ee1074cc134f`

## Omfattning

Samtliga 331 strängar har granskats rad för rad mot aktuell källkod, utvecklarkommentarer och befintlig svensk översättning. Inga tomma mål fanns. Transifex hade markerat samtliga 331 som granskade av `transifex-bot`; detta räknades inte som mänsklig granskning. Tidigare arbete i `yeager/translations` kontrollerades. Äldre GNOME PackageKit-material hör till en annan resurs.

50 mål fick korrigeringsförslag för betydelse, grammatik, terminologi, stil eller skiljetecken. Alla övriga mål behölls efter kontextuell kontroll. Fullständig radlista finns i `line-review-331.json`; korrigeringar med motivering i `corrections.json`.

## Transifex-status

API-skrivningen av den första korrigeringen avvisades med HTTP 409: källsträngen är låst. Ett separat försök att sätta `reviewed=true` utan att ändra texten avvisades med samma svar. Ingen översättningsändring eller granskningsflagga kunde sparas. Förslagen och den granskade PO-filen ligger i backupen för inskick när resursen låses upp.

## Kvalitetskontroller

- `l10n-lint`: 331 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: inga fynd.
- `svlang svengelska`: inga fynd.
- `hunspell-sv`: alla flaggor kontrollerade; endast identifierare, kommandon, tekniska ord, platshållare och giltiga sammansättningar.
- `msgfmt --check`: 331 översatta meddelanden, inga syntaxfel.
- 224 exakta termbanksträffar jämfördes och bedömdes i kontext; se `terminology-review.csv`.

## Innehåll

- `reviewed.sv.po` – fullständig granskad PO-katalog.
- `reviewed-rows.json` – aktuell katalog med föreslagna ändringar.
- `line-review-331.json` – beslut och motiv för varje rad.
- `corrections.json` – de 50 ändringsförslagen.
- `live-rows.json` – fullständig API-snapshot av nuvarande Transifex-innehåll.
- `transifex-write-result.json` – låsningsfelet från API.
- `terminology-review.csv`, `terminology-hits.json` – termbankkontroll.
- `l10n-lint-reviewed.json`, `svlang-writing-reviewed.txt`, `svlang-anglicisms-reviewed.txt`, `hunspell-review.json`, `msgfmt-reviewed.txt` – kvalitetskontroller.
