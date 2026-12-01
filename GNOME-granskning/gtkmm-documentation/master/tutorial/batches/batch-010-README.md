# gtkmm-documentation master/tutorial — batch 010

- 32 användarsynliga poster granskade med kontext ur `docs/tutorial/C/index-in.docbook` och den sparade POT-filen. Bildreferenserna `external ref=...` är teknisk metadata och lämnades orörda.
- Avsnitt: inmatningsfält, signaler, komplettering, ikoner och förloppsindikator. API-/klassnamn, metodnamn, DocBook-taggar och URL:er bevarades.
- TM: användes som jämförelsestöd; en generell träff för `Entry` bedömdes sakna rätt gtkmm-kontext och användes inte automatiskt.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (1 informationsnotis om meningsgräns); jämförelse av markup, skyddade element och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. Okända tekniska ord dokumenteras i `hunspell-sv-undantag.md`.
- Totalt efter batchen: 318/2 303 översatta; 1 985 oöversatta poster återstår (räkningen omfattar även bildreferenser och kodexempel som inte översätts som löptext); 0 fuzzy. Katalogen är inte komplett och har inte skickats till GNOME.
