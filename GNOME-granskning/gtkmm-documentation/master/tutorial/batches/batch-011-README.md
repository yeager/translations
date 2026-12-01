# gtkmm-documentation master/tutorial — batch 011

- 32 användarsynliga poster granskade mot `docs/tutorial/C/index-in.docbook` och den sparade POT-filen.
- Avsnitt: stegningsrutor, värdejustering och förloppsindikatorer. API-/klassnamn, metodnamn, DocBook-taggar, platshållaren `<_:itemizedlist-1/>` och URL:er bevarades.
- TM: en exakt träff för `SpinButton` från GNOME:s Gnumeric användes som terminologistöd (`Stegningsruta`); övriga formuleringar översattes i gtkmm-kontext.
- Kontroller: `l10n-lint --language sv` utan `--gtk`: 0 fel/0 varningar (2 informationsnotiser om meningsgränser); jämförelse av markup, skyddade element, platshållare och URL:er: 0 avvikelser; `hunspell -d sv_SE -l` körd. `konstruktorn` dokumenteras som fackterm i undantagslistan.
- Totalt efter batchen: 350/2 303 översatta; 1 953 oöversatta poster återstår (räkningen omfattar även bildreferenser och kodexempel som inte översätts som löptext); 0 fuzzy. Katalogen är inte komplett och har inte skickats till GNOME.
