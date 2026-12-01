# Chatty — svenska (`main/po`)

- GNOME-modul: [chatty](https://l10n.gnome.org/module/chatty/)
- Gren och komponent: `main/po`
- Aktivitet: [svenska översättningen](https://l10n.gnome.org/vertimus/chatty/main/po/sv/)
- Aktuell POT: hämtad från Damned Lies API 2026-12-01; 435 meddelanden.
- Status: komplett och inskickad i Damned Lies av Daniel Nylander 2026-12-01 11:57 UTC med ”Granskad och klar” (åtgärd 1582963).

## Resultat

Alla 435 meddelanden matchar senaste POT och är översatta; 0 fuzzy och 0 oöversatta. Den aktuella granskningen rättade 49 befintliga översättningar och lade till 6 översättningar för nya källsträngar. Damned Lies aktivitetssida visar 435/0/0, och den sammanslagna filen från åtgärd 1582963 matchar den granskade filens aktiva översättningar exakt.

`Last-Translator` är Daniel Nylander <gnome@danielnylander.se>. Svenska termen ”humörsymboler” och Chattys meddelandeterminologi har bevarats.

## Kontroller

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd, 435 översatta meddelanden.
- Egen jämförelse av platshållare, markup och acceleratorantal: godkänd. Den nya acceleratorn `_Ta bort` använder en giltig latinsk tangent.
- `l10n-lint --language sv --reference <aktuell POT>` utan `--gtk`: 0 fel och 2 dokumenterade varningar. Identiska pluralformer för “%s and %u other” är naturliga på svenska (”%s och %u till”). Regeln om blanksteg runt `:)` är en falsk signal eftersom tecknen är en bokstavlig smiley i både källtext och översättning.
- Hunspell `sv_SE` på de sex nya texterna: inga okända ord. Tidigare kontrollerade tekniska termer dokumenteras i [Hunspell-undantag](hunspell-sv-undantag.md).
- Översättningsminnet `swedish-tm/sv-gnome.po` söktes för nyckelsträngarna; inga direkt användbara träffar hittades.

## Arkivfiler

- [Original](chatty.main.sv.original.po)
- [Granskad](chatty.main.sv.reviewed.po)
- [Diff](chatty.main.sv.review.diff)
- [Senaste POT](chatty.main.live-2026-12-01.pot)
- [Damned Lies sammanslagna fil](chatty.main.sv.merged-2026-12-01.po)
- [Lintresultat](l10n-lint-final.json), [formatkontroll](format-check.json)
