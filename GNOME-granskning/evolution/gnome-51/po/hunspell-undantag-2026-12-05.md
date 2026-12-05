# Hunspell-SV: Evolution gnome-51/po

Kontroll: `hunspell -d sv_SE -l` mot svenska målsträngar efter att markup, URL:er och filnamn filtrerats bort. Hunspell flaggade 1 005 unika tokens i katalogen. Inga stavningsförslag applicerades automatiskt.

## Granskade ändringar

- `Pretty Good Privacy` och `PGP`: produktnamn och vedertagen förkortning.
- `memon`: korrekt svensk pluralböjning av `memo`; se [ordbildning och böjning för memo](https://www.ordlista.se/ordbok/memo/).
- `grupprogramsviten`: svensk sammansättning för en svit av grupprogram.

## Övriga flaggningar

Listan [hunspell-unknown-2026-12-05.txt](hunspell-unknown-2026-12-05.txt) innehåller framför allt tidszons- och ortnamn, person- och produktnamn, protokoll och filformat (exempelvis CalDAV, CardDAV, IMAP, MIME och vCard), programinställningsnycklar, kommandoflaggor, sökord samt tekniska eller grammatiskt korrekta svenska sammansättningar och böjningar. Varje flaggning är diagnostisk; den är inte i sig belägg för ett stavfel. Rader som inte ändrats i denna delgranskning behöver fortsatt radgranskning.
