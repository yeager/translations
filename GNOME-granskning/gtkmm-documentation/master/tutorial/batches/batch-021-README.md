# gtkmm-documentation master/tutorial — batch 021

- Granskade 40 C++-kodexempel och översatte endast engelska förklarande kommentarer. Kod, API-/variabelnamn, indrag, radbrytningar och resten av kodinnehållet är oförändrade; egen kodjämförelse: 0 avvikelser.
- Källunderlag: sparad POT och lokal källkontext i `docs/tutorial/C/index-in.docbook`; inga GNOME-filer hämtades i denna batch.
- `l10n-lint --language sv`: 0 fel och 43 varningar, utan `--gtk`. Av varningarna gäller 40 skyddat `<code>`-innehåll där endast kommentarer avsiktligt översatts och 3 ord som upprepas över kodradbrytningar. Kodjämförelsen bekräftar att ändringarna ligger enbart i kommentarer.
- `hunspell -d sv_SE -l`: kod-/API-identifierare och avsiktliga fackord dokumenterade i `../hunspell-sv-undantag.md`; inga kända stavfel lämnades kvar.
- Efter batchen: 687/2 303 översatta, 0 fuzzy och 1 616 oöversatta. Av dessa är 84 bildreferenser, 184 kodexempel och 1 348 rubriker, länketiketter och löptext. 11 av de återstående kodexemplen innehåller kommentarer vars ordliste-/identifierarinnehåll ska bedömas separat. Modulen är fortsatt ofullständig och inte inskickad till GNOME.
