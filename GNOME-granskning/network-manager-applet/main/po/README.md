# NetworkManager anslutningsredigerare – main

- **Aktivitet:** https://l10n.gnome.org/vertimus/network-manager-applet/main/po/sv/
- **Källkod:** https://gitlab.gnome.org/GNOME/network-manager-applet/-/tree/main
- **Katalog:** `network-manager-applet/main/po`
- **Granskad:** 2026-12-03
- **Källrevision:** `c5aaef96e7f004a58c9a57e9da7e709caf9f4f23`
- **POT SHA-256:** `9cf3c1058fb39b1b5d5e117a46045977c0ef50fd5b1d0758ef7a050713cb1c65`
- **Original:** serverns svenska PO som hämtades inför granskningen.

## Resultat

Alla **870** aktiva strängar har radgranskats mot den aktuella POT-filen. **217** befintliga översättningar har korrigerats och **0** nya strängar behövde översättas. Slutfilen innehåller **870 översatta, 0 fuzzy och 0 oöversatta** strängar. `Last-Translator` är `Daniel Nylander <gnome@danielnylander.se>`.

## Validering

- `msgfmt --check`: godkänd, 870 översatta meddelanden.
- `msgcmp --use-fuzzy` mot senaste POT: godkänd; katalogen har 870 av 870 aktuella källposter.
- `l10n-lint --language sv`: 0 fel. Två varningar dokumenteras: copyrightårens bindestreck behålls exakt och svenskans singular/plural av ”år” är identiska i `%d year ago`.
- Egen kontroll: 0 skillnader i platshållare, markup, URL:er, radbrytningar, acceleratorantal eller POT-nycklar; 0 nordiska acceleratorer.
- Hunspell `sv_SE`: alla okända ord har granskats. Godtagna protokollnamn, filändelser och tekniska sammansättningar dokumenteras i [hunspell-undantag](hunspell-undantag.md).

## Översättningsminne

GNOME-TM innehåller nu 876 singular- och pluralpar för katalogen. 195 äldre NetworkManager-par skrevs över med de granskade översättningarna; samtliga aktuella par verifierades. Se [TMX-uppdateringsrapporten](tmx-update-2026-12-03.json).

Uppladdad till Damned Lies 2026-12-03 med kommentaren **Granskad och klar** (åtgärd [1583539](https://l10n.gnome.org/vertimus/network-manager-applet/main/po/sv/)). Aktivitetssidan visar 870/0/0; både uppladdad och sammanfogad PO-fil matchar den granskade filen semantiskt. Se [verifieringsunderlaget](upload-2026-12-03/submission-verification.json).
