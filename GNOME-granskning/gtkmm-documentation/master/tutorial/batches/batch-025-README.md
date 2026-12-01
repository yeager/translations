# gtkmm-documentation master/tutorial — batch 025

- 36 poster granskade och översatta om Gio-resurser, program- och snabbmenyer, justeringsobjekt och dialogrutor.
- Källunderlag: sparad POT och lokal källkontext i `docs/tutorial/C/index-in.docbook`; inga GNOME-filer hämtades i denna batch.
- DocBook-taggar i samma ordning, attribut, klass-/metodnamn, API-argument, signaler, makron och länkar jämfördes. Egen kontroll: 0 avvikelser.
- `l10n-lint --language sv`: 0 fel, en falsk varning om `gtkmm-4-0` (exakt namn på äldre källgren, därför bevarat) och en informationsnotis; kördes utan `--gtk`.
- `hunspell -d sv_SE -l`: körd på översatt löptext; API-/klassnamn, förkortningar och makron dokumenterade i `../hunspell-sv-undantag.md` och rålistan `hunspell-unknown-batch-025.txt`.
- Efter batchen: 831/2 303 översatta, 0 fuzzy och 1 472 oöversatta. Av dessa är 84 bildreferenser, 184 kodexempel och 1 204 rubriker, länketiketter och löptext. Modulen är fortsatt ofullständig och inte inskickad till GNOME.
