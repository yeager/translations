# gtkmm-documentation master/tutorial — batch 016

- Granskade 32 poster om vyer, `ListView`/`GridView`/`ColumnView`, sortering och filtrering.
- Källunderlag: sparad POT och lokal källkontext i `docs/tutorial/C/index-in.docbook`; inga GNOME-filer hämtades i denna batch.
- Klass- och metodnamn behölls. `ListView`, `GridView`, `ColumnView`, `SortListModel` och `FilterListModel` är avsiktligt oförändrade GTK-identifierare.
- TM granskades: *Sorting* → *Sortering* och *Reference* → *Referens* stämde med tidigare GNOME-användning.
- `l10n-lint --language sv`: 0 fel/0 varningar, 4 informationsnotiser om gränstecken och talet 2 återgivet som *två*, utan `--gtk`. Egen kontroll av DocBook-taggar, länkattribut, URL:er och skyddade API-element passerade. Hunspell-undantag dokumenteras i `../hunspell-sv-undantag.md`.
- Katalog efter batchen: 511/2 303 översatta, 0 fuzzy och 1792 oöversatta. PO-statistiken omfattar också bildreferenser och kodexempel som inte ska översättas som löptext. Modulen är fortsatt ofullständig och har inte skickats till GNOME.
