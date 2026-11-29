# GIMP Help — `master/dialogs` — svensk granskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/>.
- POT hämtad 2026-11-29: `latest-2026-11-29.pot`, SHA-256 `b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f`.
- Upstream före granskningen: 271 översatta, 834 fuzzy, 2 302 oöversatta (totalt 3 407). Ingen uppladdning har gjorts; upstream-statusen är oförändrad.
- Slutlig lokal katalog: 3 407/3 407 aktiva poster översatta, 0 fuzzy, 0 oöversatta. Nycklarna överensstämmer med senaste POT.
- Granskningsändringar: 2 302 tidigare tomma poster översatta; 817 befintliga svenska texter rättade; 27 redan korrekta texter behållna medan fuzzy-markeringen togs bort. Totalt ändrades 3 146 poster inklusive flaggändringar.
- De 210 `@@image:`-posterna är interna bildmetadata och synkade exakt med senaste POT:s filnamn och MD5-kontrollsummor. CSS-kodexemplet är bevarat ordagrant.
- Terminologi: `Plug-in` översätts med **insticksmodul**; källans interna `plug-in-*` ankarmål är oförändrade.

## Validering

- `msgfmt --check --statistics`: godkänd, 3 407 översatta meddelanden.
- `l10n-lint`: 0 fel och 1 varning. Varningen `percent-spacing` gäller CSS-procenttal där ett blanksteg skulle ändra och förstöra koden. Med endast den regeln undantagen: 0 fel och 0 varningar.
- Platshållare och XML-markup: inga avvikelser.
- `hunspell-sv`: inga okända ord i utdata. Interna bildsökvägar, hashvärden, CSS-funktionsnamn, numeriska värden och RGB-/procentuttryck behandlas som tekniska undantag och har inte ändrats.

## Filer

- `gimp-help.master.dialogs.sv.original.po`: katalogen hämtad från GNOME före arbetet.
- `gimp-help.master.dialogs.sv.reviewed.po`: fullständigt granskad svensk katalog.
- `gimp-help.master.dialogs.sv.review.diff`: unified diff mellan filerna.
- `latest-2026-11-29.pot`: aktuell POT som användes för kontrollen.

Granskad lokalt 2026-11-29. Ingen GNOME-inskickning har gjorts.
