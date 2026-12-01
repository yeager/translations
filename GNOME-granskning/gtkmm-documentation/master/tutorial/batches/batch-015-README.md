# gtkmm-documentation master/tutorial — batch 015

- Granskade 32 poster från avsnitten om `Gtk::Assistant`, andra behållare, listvyer, datamodeller, markeringsmodeller och `ListItemFactory`.
- Källunderlag: sparad POT och lokal källkontext i `docs/tutorial/C/index-in.docbook`; inga GNOME-filer hämtades i denna batch.
- Terminologi: `Assistant` → *assistent*, *multi-item container* → *behållare med flera widgetar*, *data model* → *datamodell*, *selection model* → *markeringsmodell*, *factory* → *fabrik*, *item* i listmodell → *objekt*. API-/klassnamn och katalogidentifieraren `listmodelviews` bevarades. Rubriken `ListView, GridView, ColumnView` är oförändrad eftersom den består av GTK-klassnamn.
- TM granskades: `Assistant` → *Assistent* stämde med tidigare GNOME-användning; matchen användes.
- `l10n-lint --language sv`: 0 fel/0 varningar och en informationsnotis för avsiktligt oförändrade klassnamn, utan `--gtk`. Egen kontroll av DocBook-taggar, länkattribut, URL:er och skyddade API-element passerade. Hunspell-undantag dokumenteras i `../hunspell-sv-undantag.md`.
- Katalog efter batchen: 479/2 303 översatta, 0 fuzzy och 1824 oöversatta. PO-statistiken omfattar också bildreferenser och kodexempel som inte ska översättas som löptext. Modulen är fortsatt ofullständig och har inte skickats till GNOME.
