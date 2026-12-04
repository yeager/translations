# GNOME Text Editor — gnome-51/help (sv)

- Aktivitet: <https://l10n.gnome.org/vertimus/gnome-text-editor/gnome-51/help/sv/>
- Inskickning: [åtgärd 1582788](https://l10n.gnome.org/vertimus/action/1582788/qcheck/)
- Kommentar: ”Granskad och klar”
- Senaste POT: hämtad 2026-11-30, SHA-256 `7ad01dcbd277a527b8e60714881d18b12810459e9f2c204f9cef915395541809`
- Utgångs- och slutstatistik: 65 översatta, 0 fuzzy, 0 oöversatta
- Rättade befintliga översättningar: 24; nya översättningar: 0
- Damned Lies godkände uppladdningen. Den sammanslagna PO-filen matchar den granskade filen exakt för alla 65 poster.

`msgcmp --use-fuzzy`, `msgfmt --check --check-format` och l10n-lint (0 fel, 0 varningar) är godkända. Hunspell-SV:s 23 okända token är dokumenterade i `hunspell-unknown.txt`; de gäller markup, nyckelnamn, egennamn, licenstermer och svenska sammansättningar.

Damned Lies varnar för samtidig aktivitet i `main` för samma modul. Denna uppladdning gäller `gnome-51`; svenska teamets committers behöver samordna grenarna för att undvika divergens.

## POT- och statuskontroll — 2026-12-04

- Damned Lies aktivitetssida kontrollerad idag. Senaste POT har 65 poster, SHA-256 `db7eeb60318d526001078ee6f19ba9a369a32cdf9120bc83a6f2b82e4e3cd8d2`. Den aktuella PO-filen från tjänsten är 65/0/0; vår granskade fil matchar POT-nycklarna och är 65/0/0. Ingen ny textändring behövdes i den här kontrollen.
- `msgfmt --check --check-format` och `msgcmp --use-fuzzy` godkända. `l10n-lint --language sv --reference` kördes utan `--gtk`: 0 fel, 0 varningar och 0 informationsnotiser
- Hunspell-SV kördes med markup och acceleratorunderstreck borttagna. 14 flaggade token granskades; de är dokumenterade tekniska namn, Mallard-metadata eller korrekta svenska sammansättningar. Rålista: `hunspell-unknown-2026-12-04-refresh.txt`.
