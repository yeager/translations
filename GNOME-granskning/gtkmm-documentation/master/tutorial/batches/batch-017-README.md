# gtkmm-documentation master/tutorial — batch 017

- Granskade 32 poster om trädlistor, `TreeView`, modellkolumner och radhantering.
- Källunderlag: sparad POT och lokal källkontext i `docs/tutorial/C/index-in.docbook`; inga GNOME-filer hämtades i denna batch.
- Klass- och metodnamn bevarades. `ListStore`, `TreeStore`, `TreeListModel`, `TreeView`, `TreeModelColumnRecord` och andra GTK-identifierare lämnas oförändrade.
- TM granskades: *Source Code* → *Källkod* stämde med GNOME-användning; exakt träff användes.
- `l10n-lint --language sv`: 0 fel/0 varningar, 3 informationsnotiser om gränstecken, utan `--gtk`. Egen kontroll av DocBook-taggar, länkattribut, URL:er och skyddade API-element passerade. Hunspell-undantag dokumenteras i `../hunspell-sv-undantag.md`.
- Katalog efter batchen: 543/2 303 översatta, 0 fuzzy och 1760 oöversatta. PO-statistiken omfattar också bildreferenser och kodexempel som inte ska översättas som löptext. Modulen är fortsatt ofullständig och har inte skickats till GNOME.
