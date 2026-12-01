# GtkSourceView — master/po

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gtksourceview/master/po/sv/>
- Aktuell POT: 115 aktiva poster. Den hämtade svenska katalogen hade 3 oöversatta och inga fuzzy-poster; den granskade filen har 0 oöversatta och 0 fuzzy.
- Granskning: hela katalogen är radgranskad. Kodnings- och filfel är ifyllda, och syntaxmarkerings- samt färgschematexter är språkligt rättade.
- Acceleratorer: inga `_ä`, `_å` eller `_ö` förekommer.
- Validering: `msgfmt --check` utan fel. `l10n-lint --language sv` har 0 fel och 0 varningar; informationsnotiser gäller oförändrade tekniska namn, formatsträngar och en acceleratorplacering.
- Hunspell: ASCII, CG, OpenGL, RPM, UTF-8 och regex är avsiktliga tekniska termer.
- GNOME-inskick: inget.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gtksourceview.master.live-2026-12-01.pot` (115 poster; SHA-256 `577a1166a76a90cbcf81f418e575e0177ca39234d3fe27c83b4668b5c395ea0f`). Den granskade filen matchar POT exakt.
- 8 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 25 unika flaggningar sparade i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `CG`, `Shader`, `Language`, `ObjC-huvud`, `-huvud`, `GDB-logg`, `OpenGL`, `Shading`, `LLVM`, `gettext-översättning`, `RPM`, `spec`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583108). [Aktivitetssida](https://l10n.gnome.org/vertimus/gtksourceview/master/po/sv/). Den senaste sammanslagna filen `gtksourceview.master.po.merged-1583108.po` visar **115/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.

Statistik-API:t låg efter uppladdningen (112/0/3); aktivitetssidan och den hämtade sammanslagna PO-filen bekräftar slutresultatet.
