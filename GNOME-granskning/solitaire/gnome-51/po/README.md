# Solitaire — `gnome-51/po` — svensk radgranskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/solitaire/gnome-51/po/sv/>.
- Gren: `gnome-51`; källkod kontrollerad i upstream-förvaret `wwarner/Solitaire`, gren `gnome-51`, commit `e9b9e1384cce7291d99d58d5ae1d135bc1c7281e`.
- Senaste POT hämtad 2026-11-30; SHA-256 `a48784ebb872b41d9c6752cca3a131a9b258e42334fe898b7de16bc3699d6f17` (oförändrad från 2026-11-29).
- Upstream före och efter granskningen: 144 översatta, 0 fuzzy, 0 oöversatta. Aktivitetssidan visar inga pågående åtgärder eller reservationer.
- Alla 144 strängar radgranskades. 39 befintliga översättningar rättades; inga nya strängar behövdes. Slutresultatet är 144/144, 0 fuzzy och 0 oöversatta.
- Källkodskontroll visade att FreeCell är spelet Kungen, inte Napoleon på S:t Helena. Spelet Spider lokaliserades som Spindelharpan. Kortspelsdelarna översattes efter funktionen i koden: talong, kasthög, hög på spelplanen, grundhög, fri cell och pyramidhög. `Solitaire`, `Tri-Peaks` och spelnamnen i kod/filformat behålls där de fungerar som produkt- eller identifierarnamn.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgfmt --check --check-format --statistics`: godkänd, 144 översatta meddelanden.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar. Tre informationsnotiser gäller gränstecken och acceleratorplacering; acceleratorantalet bevaras.
- Egen kontroll: 0 nyckel-, platshållar-, accelerator- eller nordisk acceleratoravvikelse.
- `hunspell-sv`: rapporterar många engelska källkommentarer och PO-metadata tillsammans med produktnamn, speltermer och kodidentifierare. Svenska avvikelser som behålls är främst `Solitaire`, `Tri-Peaks`, `Klondike`, `FreeCell`, `Yukon`, `SVG-filerna`, `gresource` och sammansättningen `kasthög`; inga felstavade svenska UI-ord lämnades kvar. Underlaget `hunspell-unknown.txt` sparas för reproducerbarhet.
- `swedish-tm` användes som stöd; osäkra träffar godtogs inte automatiskt.

## Filer

- `solitaire.gnome-51.sv.original.po`: PO hämtad från Damned Lies före granskning.
- `solitaire.gnome-51.sv.reviewed.po`: komplett, granskad katalog.
- `solitaire.gnome-51.sv.review.diff`: unified diff.
- `latest-2026-11-29.pot`: aktuell POT.
- `validation.json`, `l10n-lint.json`, `hunspell-unknown.txt`: kontrollresultat.

## Inskickning

Den granskade PO-filen skickades till Damned Lies 2026-11-30 kl. 13:48 UTC med kommentaren **Granskad och klar**. Aktivitet [1582680](https://l10n.gnome.org/vertimus/action/1582680/qcheck/) bekräftar uppladdningen och sammanslagning till 144/0/0. Både den inskickade och den sammanslagna PO-filen jämfördes mot den granskade filen: 0 översättningsskillnader bland 144 aktiva poster. SHA-256 för den sammanslagna filen: `c1ee4ab4a4beda64ac0885f8b71dadddfeafd4b21ca76dc3694bd773f655519c`.
