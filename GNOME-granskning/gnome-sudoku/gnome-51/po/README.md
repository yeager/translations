# GNOME Sudoku — `gnome-51/po` — svensk radgranskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-sudoku/gnome-51/po/sv/>.
- Gren: `gnome-51` (tillåten); källkod kontrollerad från commit `023b079c09df05ff7ff1ab61d04527226ee4e72d`.
- Senaste POT hämtad 2026-11-30: `7f296a858dfdb4affaa5e84ae373c1581ab21f5efee2069d2329f11732e51a01`; innehållet är oförändrat från 2026-11-29.
- Upstream före och efter granskningen: 142 översatta, 0 fuzzy, 0 oöversatta. Aktivitetssidan visar inga pågående åtgärder eller reservationer.
- Alla 142 poster radgranskades. Katalogen är fortfarande 142/142 komplett; 31 befintliga översättningar rättades, 0 nya strängar tillkom, 0 fuzzy och 0 oöversatta återstår.
- Teknisk terminologi: *earmark* betyder kandidatanteckning i denna Sudoku-app. Översättningen är nu konsekvent **kandidatanteckning** / **kandidatanteckningar**; appens egna identifierare lämnas orörda. *Highlighter* avser rad-, block- och siffermarkeringar, inte en märkpenna, och översätts därför med **markeringar**. *X-Wing* behålls som namn på Sudoku-tekniken.
- Metadatafältet `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgfmt --check --check-format --statistics`: godkänd, 142 översatta meddelanden.
- `msgcmp` mot aktuell POT: godkänd; samtliga källnycklar stämmer.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Tio informationsnotiser gäller att acceleratorunderstrykningar flyttats till lämpliga svenska bokstäver; acceleratorantalet bevaras och ingen accelerator använder å, ä eller ö.
- Egen kontroll: 0 platshållaravvikelser, 0 markupavvikelser (kontaktadresser i `translator-credits` är avsiktliga), 0 acceleratoravvikelser.
- `hunspell-sv`: okända ord är personnamn i översättarlistan, produktnamnet `qqwing`, Sudoku-termen `X-Wing`, standardfilnamnet `Sudokupussel.skp` och ordfragment som uppstår när acceleratorunderstrykningar tas bort. De är dokumenterade undantag.
- `swedish-tm` användes som stöd. Den äldre TM-texten för *earmark* följde den felaktiga ordagranna översättningen och ersätts nu av den granskade Sudoku-termen.

## Filer

- `gnome-sudoku.gnome-51.sv.original.po`: PO-filen hämtad från Damned Lies före granskning.
- `gnome-sudoku.gnome-51.sv.reviewed.po`: komplett, granskad katalog.
- `gnome-sudoku.gnome-51.sv.review.diff`: unified diff mellan PO-filerna.
- `latest-2026-11-29.pot`: aktuell POT-fil.

## Inskickning

Den granskade PO-filen skickades till Damned Lies 2026-11-30 kl. 13:38 UTC med kommentaren **Granskad och klar**. Aktivitet [1582670](https://l10n.gnome.org/vertimus/action/1582670/qcheck/) bekräftar uppladdningen och sammanslagning till 142/0/0. Både den inskickade och den sammanslagna PO-filen jämfördes mot den granskade filen: 0 översättningsskillnader bland 142 aktiva nycklar. SHA-256 för den sammanslagna filen: `b7e54d38f6572846fa5215b90f76a1f3456aa5add64d84b187dfc3efb2210a69`.
