# GVfs – master/po – svenska

- GNOME-modul: [GVfs](https://l10n.gnome.org/module/gvfs/)
- Gren/katalog: `master/po`
- Aktivitet: https://l10n.gnome.org/vertimus/gvfs/master/po/sv/
- Senaste POT hämtad 2026-12-03; POT-datum 2026-11-26 13:05 UTC; SHA-256 `feb00ff2613b15585c2d92c6bb80f91fdeb11f685d0fbd8f5c27c24ab2bf073e`.
- Upstream-källkod: commit `926dd3cdda7b2c8b4dfabe98e88ddc24e4a9365f` (2026-11-30).

## Resultat

Alla 419 aktiva poster radgranskades mot senaste POT och upstream-källkod. Utgångsläge och slutläge: 419 översatta, 0 luddiga, 0 oöversatta. Inga nya strängar behövde översättas; 113 befintliga PO-poster rättades, inklusive pluralformer för två felmeddelanden. Katalogen är komplett. Ingen inskickning till Damned Lies har gjorts.

## Kontroller

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <latest-POT>`: 0 fel och 0 varningar. Kvarvarande informationsnoteringar gäller ändrad ordgräns när svensk meningsbyggnad skiljer sig från källan.
- Hunspell `sv_SE`: kontrollerad; tekniska namn och sammansättningar dokumenterade i [hunspell-undantag.md](hunspell-undantag.md).
- Egna jämförelser av printf-platshållare, pluralformer, radbrytningar, markup och URL:er: 0 avvikelser. Översättningsbara metavariabler lokaliserades; flaggor och tekniska identifierare bevarades.

GNOME-TM synkas separat till `yeager/swedish-tm` main med katalogkontexten `gvfs/master/po`.

TMX-uppdateringen skickades till `yeager/swedish-tm` main i commit `bac983d2c68190b64a4fa61bf42575c56bb9bad3`. Den innehåller 421 kontextposter (419 strängar samt två pluralformer) och rättar 105 äldre GVfs-poster.
