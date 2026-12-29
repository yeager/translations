# QuizDock – svenska

13 Weblate-kataloger med 3 139 engelska källblad, motsvarande 2 624 unika källtexter. Svenska översättningar finns i `sv/`. `sv.tsv` och `index.json` visar underlaget.

Weblate återlästes efter uppladdningen. 3 137 blad stämde exakt. De två saknade nycklarna är engelska ordinalformer `place_ordinal_two` och `place_ordinal_few`. Svenska ordinalregler använder formerna one och other, vilka finns med. Se `upload-readback.json`.

Platshållare, HTML-markörer, radbrytningar och gränsblanksteg kontrollerades. msgfmt och svlang skrivregler passerade. l10n-lint gav 0 fel och 184 varningar, främst skiljetecken. hunspell gav även tekniska ord och identifierare. svengelska gav sju träffar i kod, sökvägar eller platshållare. Termbank och svensk översättningsminnesfil kontrollerades. Automatkontrollerna ersätter inte en fullständig användartestning. Appen byggdes inte här.
