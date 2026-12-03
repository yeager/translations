# Epiphany — main/po — svensk granskning

- GNOME-modul: [Epiphany](https://l10n.gnome.org/module/epiphany/)
- Gren/katalog: `main/po`
- Aktivitet: https://l10n.gnome.org/vertimus/epiphany/main/po/sv/
- Aktuell POT: 2 december 2026 18:27 UTC, 1 042 meddelanden. Källfilens SHA-256 finns i [source-checksums.json](source-checksums.json).
- Upstream-källkod: commit `3830416895e4a33b5675ebacf5d5a5efbdd3ec16`.

## Resultat

Alla 1042 aktiva PO-poster radgranskades mot aktuell POT och upstream-källkod. Utgångsläget var 1015 översatta, 21 fuzzy och 6 oöversatta. Slutläget är 1042 översatta, 0 fuzzy och 0 oöversatta.

6 tidigare oöversatta strängar fylldes i. 152 befintliga översättningar rättades: 133 redan godkända strängar och 19 fuzzy-strängar. Två ytterligare fuzzy-markeringar togs bort efter granskning utan att ändra måltexten. Totalt ändrades 158 översättningsvärden och 160 PO-poster inklusive statusmarkeringar. `Last-Translator` uppdaterades till Daniel Nylander <gnome@danielnylander.se>.

Ingen fil har skickats till Damned Lies.

## Kontroller

- `msgcmp` mot aktuell POT: godkänd.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference <aktuell POT>`: 0 fel och 13 varningar. Tio tankstrecksvarningar gäller teckenkodningsidentifierare (exempelvis ISO-8859-13), två pluralvarningar gäller giltiga identiska svenska former (`min` och `spårare`), och en URL-varning beror på den avsiktliga lokaliseringen `example.com` → `exempel.se`.
- Hunspell `sv_SE`: 152 okända token; projektnamn, tekniska identifierare, koder, giltiga svenska sammansättningar och segmenteringsartefakter är dokumenterade i [hunspell-undantag.md](hunspell-undantag.md).
- Egna jämförelser av printf-platshållare, pluralformer, markup, radbrytningar och acceleratorer: inga avvikelser. Inga nordiska tecken används som acceleratorer.

## GNOME-TM

TMX har uppdaterats och pushats till `github/yeager/swedish-tm` på `main`: commit `5f7935d8` (ccd2c8b129b7f24c3b1de72afa57798e8c61189f1e1569514586378de842ed8c). Uppdateringen innehåller 1041 granskade kontextposter; 996 lades till och 16 äldre Epiphany-poster rättades. Detaljer finns i [tmx-update-report.json](tmx-update-report.json).
