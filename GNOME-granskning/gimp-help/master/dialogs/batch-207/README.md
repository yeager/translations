# Batch 207 — gimp-help/master/dialogs — 2026-11-30

Radgranskade 21 strängar mot den senaste POT, aktuell Damned Lies-fil, GNOME:s `master`-källkod och `swedish-tm`. De 20 nya raderna var oöversatta i aktuell Damned Lies-PO; alla 20 hade exakta träffar i GNOME-TM och kontrollerades manuellt mot kontexten. Fem lokala utkast förtydligades. En tidigare granskad rad om aritmetisk kodning korrigerades efter att valideringen upptäckte ett formatproblem: den svenska texten använder nu `5–10 procent`, och den felaktiga `python-format`-flaggan är borttagen eftersom källsträngen innehåller en vanlig procentsats, inte ett formatdirektiv.

**Resultat:** 20 nya översättningar, 1 rättad tidigare översättning, 0 fuzzy-statusar lösta. Katalogtäckningen ökade med 20 unika strängar: **2 601/3 170 granskade, 569 kvar**.

**Validering:** batchens `l10n-lint`: 0 fel, 0 varningar. Full katalog: 0 fel och 7 varningar, samma sju som i arkivets baslinje. `msgcmp` och `msgfmt --check --check-format` godkända. Platshållare, DocBook-markup, länkankare, URL:er och radbrytningar matchar. Hunspell-SV kördes; tekniska formatbeteckningar och etablerade GIMP-sammansättningar dokumenteras i `hunspell-sv-undantag.md`.

**Upstream:** POT SHA-256 `b0815a6cd893372f231d093d843cf55e5c224e708c4e7ccf73ef4b5a25d6b55f`; källkod `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`; Damned Lies visar 271 translated / 834 fuzzy / 2 302 untranslated (3 407 totalt). **Ingen uppladdning till GNOME gjordes.**
