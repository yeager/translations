# GNOME Taquin — master/help — svenska

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gnome-taquin/master/help/sv/>
- Aktuell POT: <https://l10n.gnome.org/POT/gnome-taquin.master/docs/gnome-taquin-help.master.pot>
- POT hämtad 2026-12-02; skapad 2026-12-01 11:51 UTC.
- Radgranskad 2026-12-02. Hjälpkatalogen innehåller 66 aktiva strängar.

## Resultat

Alla 66 strängar har jämförts med den senaste POT-filen och radgranskats. Ursprungsläget var 66 översatta, 0 fuzzy och 0 oöversatta. Slutläget är 66/0/0. 38 befintliga översättningar rättades; inga nya strängar behövde översättas.

Rättelserna omfattar bland annat spelinstruktioner, tangentbordsstyrning och svensk licensterminologi. `brickor`, `rubrikrad` och `startskärm` följer GNOME-terminologin. Taquin, namn, kortkommandon, länkmål, Mallard-markup och licensidentifierare bevarades.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd; 66 översatta strängar.
- Egen kontroll av PO-nycklar, markuptaggar, länk-/xref-mål, platshållare, keyseq-struktur och nordiska acceleratorer: godkänd; `_ä`, `_å` och `_ö` saknas.
- `l10n-lint --language sv --reference <POT>`: 0 fel, 2 varningar och 1 informationsnotis. Årtalsintervallet `2014-2019` bevaras oförändrat i upphovsrättsmetadata. Lintervarningen om gemener gäller länktexten `licensen …`, som passar den svenska meningen; versal skulle ge dubbleringen ”licensen Licensen”. Informationsnotisen gäller en omflyttad Mallard-tagg.
- Hunspell-SV (`sv_SE`): körd på översatt löptext. Rimliga namn- och licensundantag finns i [hunspell-undantag.md](hunspell-undantag.md); råutdata i `hunspell-unknown.txt`.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Filer

- Original: `gnome-taquin-help.master.sv.original.po`
- Granskad: `gnome-taquin-help.master.sv.reviewed.po`
- Diff: `gnome-taquin-help.master.sv.review.diff`
- Senaste POT: `gnome-taquin-help.master.pot`
- Validering: `validation-current.json`, `l10n-lint.json`

## Inskickningsstatus

Uppladdad till GNOME Damned Lies 2026-12-04 med kommentaren **Granskad och klar** (åtgärd [1583733](https://l10n.gnome.org/vertimus/gnome-taquin/master/help/sv/)). Aktuell POT kontrollerad 2026-12-04 (SHA-256 `28fe6154ac2ca1a082cc2399f09b4f0bc2b4c2ffee36322ea486c676a8a07609`); statistik 66/0/0. 38 befintliga översättningar rättades och inga nya strängar behövde översättas. Den inskickade sammanslagna PO-filen matchar den granskade filen exakt; `msgfmt --check --check-format` godkändes. l10n-lint: 0 fel, 2 varningar och 1 informationsnotis; samtliga varningar är dokumenterade.
