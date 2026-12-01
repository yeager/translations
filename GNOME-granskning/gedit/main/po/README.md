# gedit – granskning av gränssnittet, main/po

- Damned Lies: https://l10n.gnome.org/vertimus/gedit/main/po/sv/
- Gren: `main`
- Granskningsdatum: 2026-11-30
- Senaste POT: `gedit.main.live-2026-12-01.pot`, hämtad 2026-12-01 (POT skapad 2026-11-29)
- Upstream-commit: `205a772b403773f6b65d411b3bf71a3aa2177493`

## Omfattning och resultat

Alla 574 aktiva POT-poster har granskats mot aktuell gedit-källkod. Damned Lies visade före arbetet 570 översatta, 2 fuzzy och 2 oöversatta poster. Den granskade filen har 574 översatta, 0 fuzzy och 0 oöversatta poster: 2 nya översättningar och 136 rättade befintliga översättningar. De två fuzzy-posterna ingår bland de rättade befintliga översättningarna.

Granskningen rättade bland annat gedit-beskrivningarna, insticksmodulsterminologin, utskrifts- och filbläddrartexter samt felaktiga värdena för filbläddrarens filterläge. Tekniska värden och identifierare (`none`, `hide-hidden`, `hide-binary`, `filter_mode`, `onload/tree_view`, `TRUE`) är bevarade. Argument, platshållare, pluralkatalogens två former, acceleratorer och radbrytningar har kontrollerats.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv`: 0 fel; en rimlig pluralvarning dokumenterad. Båda formerna är identiska eftersom *dokument* har samma singular- och pluralform på svenska.
- Egen kontroll av POT-nycklar, C-formatplatshållare, markup, radbrytningar, pluralformer och acceleratorer: inga avvikelser; inga acceleratorer med å, ä eller ö.
- Hunspell-SV (`sv_SE`): tekniska namn och källkodsvärden undantogs från ordkontrollen. De fyra kvarvarande ordlisteanmärkningarna är korrekta svenska sammansättningar eller böjningsformer; se [hunspell-undantagen](hunspell-exceptions.md).

Ingen fil har skickats in till GNOME.
