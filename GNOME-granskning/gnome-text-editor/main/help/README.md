# GNOME Text Editor — main/help

- **Damned Lies:** [GNOME Text Editor, main, svenska](https://l10n.gnome.org/vertimus/gnome-text-editor/gnome-51/help/sv/)
- **Senaste POT:** hämtad 2026-12-04, SHA-256 `f8133149c0002687e683fa6794e2644b6b4c25919b5aee56b776ff820d0add10`; 65 aktiva meddelanden.
- **Radgranskning:** 65/65 poster. Alla strängar är översatta; 0 fuzzy och 0 oöversatta.
- **Ändringar:** 0 nya översättningar och 27 rättade befintliga PO-poster jämfört med originalet. 2 katalogposter ändrades sedan den föregående uppladdningen. Ändringsantalet avser aktiva PO-poster, inte antal pluralformer.
- **Filer:** [original](gnome-text-editor.main.help.sv.original.po), [granskad](gnome-text-editor-help.main.sv.reviewed.po), [diff](gnome-text-editor-help.main.sv.review.diff), [POT](gnome-text-editor-help.main.latest-2026-12-04.pot), [inskickad PO](gnome-text-editor.main.help.action-1583758.submitted.po), [sammanslagen PO](gnome-text-editor.main.help.action-1583758.merged.po).
- **Översättningsminne:** uppdaterat på `github/yeager/swedish-tm` `main`; commit `f07e4df4800d0452719067749074c60cee6bf083` verifierades, därefter korrigerades den gamla pluralminnesposten och TMX validerades igen.

## Statistik

| Källa | Översatta | Fuzzy | Oöversatta |
|---|---:|---:|---:|
| Före granskning | 64 | 1 | 0 |
| Granskad och sammanslagen PO | 65 | 0 | 0 |
| Aktuell PO-endpoint efter uppladdning | 64 | 1 | 0 |

## Validering

- `msgcmp --use-fuzzy` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference` (utan `--gtk`): 0 fel, 0 varningar, 0 acceleratorgränsnotiser. Varje UI-katalogs varning gäller två identiska svenska pluralformer av `år`, vilket är korrekt; acceleratornotiserna har granskats och använder ASCII-bokstäver.
- `hunspell -d sv_SE -l`: 9 unika träffar granskade; giltiga produktnamn, svenska sammansättningar, metadata och tekniska identifierare dokumenteras i [undantagslistan](../../HUNSPELL-EXCEPTIONS-2026-12-04.md).
- Egen kontroll av källnycklar, pluralformer, platshållare, markup, URL:er, radbrytningar och acceleratorantal: 0 avvikelser.

## Inskickning

Uppladdad 2026-12-04 med kommentaren **Granskad och klar** (åtgärd [1583758](https://l10n.gnome.org/vertimus/gnome-text-editor/gnome-51/help/sv/)). Aktivitetssidan visar sammanslagen statistik 65/0/0. Den nedladdade sammanslagna PO-filen har jämförts med den granskade filen: 0 skillnader. Damned Lies separata aktuella PO-endpoint svarar fortfarande med tidigare filinnehåll; detta är noterat ovan och i API-statusfilen.
