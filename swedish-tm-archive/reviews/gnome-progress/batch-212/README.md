# Batch 212 — gimp-help/master/dialogs — 2026-11-30

20 strängar radgranskades mot den senaste POT, aktuell Damned Lies-PO, GNOME-TM och `GNOME/gimp-help`-källkod på commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Alla 20 hade exakta engelska källnycklar i GNOME-TM; sju formuleringar förbättrades mot källsammanhanget och GIMP-termerna. TM-importen lade till 2 poster, uppdaterade 6 och fann 12 redan identiska.

**Resultat:** 10 nya översättningar. Fyra fuzzy-översättningar rättades och avfuzzades; tre korrekta fuzzy-texter avfuzzades utan textändring. En befintlig felöversättning av maskskapandet rättades och två redan översatta rader behölls. 18 PO-poster ändrades. Unik radgranskning: **2 701/3 170; 469 återstår**.

**Validering:** batch-l10n-lint 0 fel/0 varningar/0 info. Full katalog 0 fel/7 varningar, samma sju som batch 211. `msgcmp` godkänt; `msgfmt --check` körs när hela modulen är färdig. DocBook-markup, länkar, platshållare, URL:er, radbrytningar och acceleratorer matchar. Hunspell-SV kördes med `sv_SE`; undantag dokumenteras i `hunspell-sv-undantag.md`.

Damned Lies före uppladdning: 271 översatta / 834 fuzzy / 2 302 oöversatta av 3 407. Lokal arbetsfil: 3 407/0/0. **Ingen GNOME-inskickning.**
