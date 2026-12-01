# GNOME Font Viewer — main/po (sv)

- Damned Lies: https://l10n.gnome.org/vertimus/gnome-font-viewer/main/po/sv/
- Senaste POT hämtad 2026-11-26; PO-revision i GNOME: 2026-08-23.
- Status före granskningen enligt Damned Lies: 209 översatta, 0 fuzzy, 0 oöversatta.
- Lokal status efter granskningen mot senaste POT: 209 översatta, 0 fuzzy, 0 oöversatta.
- Nya översättningar: 0.
- Rättade befintliga översättningar: 27.

Alla 209 aktiva strängar har radgranskats. Jag har rättat klumpiga programbeskrivningar, förtydligat OpenType-funktioner och typografiska termer, och korrigerat snabbtangenten för ”Stäng”. `Last-Translator` är Daniel Nylander <gnome@danielnylander.se>.

Validering: `msgfmt --check --check-format` godkänd (209 översatta meddelanden); `msgcmp --use-fuzzy` godkänd; `l10n-lint --language sv` gav 0 fel och 0 varningar. Lintens enda informationsnotering före snabbtangentskorrigeringen gällde `_Close`; den rättades till `_Stäng`. Hunspell kördes med `hunspell -d sv_SE`; ordlisteundantag listas i `hunspell-undantag.md`. Inga platshållare eller tekniska strängar ändrades.

Ingen ändring har skickats till GNOME.

## Validering inför inskickning (2026-12-01)

- Senaste POT: `gnome-font-viewer.main.live-2026-12-01.pot` (209 poster; SHA-256 `51edac2e4ca275d20575c31199e688ad279737a6f873f04bdaf9a6d1a54eed52`). Den granskade filen matchar POT exakt.
- 27 aktiva PO-poster ändrade jämfört med originalet.
- `msgcmp --use-fuzzy` och `msgfmt --check --check-format`: godkända.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Inga l10n-lint-varningar återstår.
- `hunspell -d sv_SE -l` kördes separat på filens svenska målsträngar. 27 unika flaggningar i pre-submit-listan; efter den sista rättningen gjordes en ny körning med 35 flaggade poster i `hunspell-pre-submit-unknown-2026-12-01.txt`. Exempel: `.ttf-format`, `Aa`, `glyfer`, `Färgglyfer`, `nfo`, `Akhand`, `glyfvarianter`, `CJK-skiljetecken`, `Fullbreddsformer`, `Halantformer`, `halvbreddsformer`, `kanaalternativ`. Flaggningarna är potentiella undantag (acceleratorfragment, produkt-/protokoll-/API-namn, formatkoder eller tekniska sammansättningar). Rålistan finns sparad; flaggningarna är inte automatiskt godtagna stavningar.
- Last-Translator: `Daniel Nylander <gnome@danielnylander.se>`.
## Inskickning till Damned Lies — 2026-12-01

Inskickad via Damned Lies API med kommentaren **Granskad och klar** (åtgärd 1583104). [Aktivitetssida](https://l10n.gnome.org/vertimus/gnome-font-viewer/main/po/sv/). Den senaste sammanslagna filen `gnome-font-viewer.main.po.merged-1583104.po` visar **209/0/0** och alla aktiva källnycklar, översättningar, pluralformer och fuzzy-flaggor matchar den granskade katalogen.
