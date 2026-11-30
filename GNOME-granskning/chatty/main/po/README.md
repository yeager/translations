# Chatty — svenska (`main/po`)

- GNOME-modul: [chatty](https://l10n.gnome.org/module/chatty/)
- Gren och komponent: `main/po`
- Aktuell aktivitetssida: [svenska översättningen](https://l10n.gnome.org/vertimus/chatty/main/po/sv/)
- POT: 2026-10-20 13:04+0000 (429 aktiva poster)
- Granskad: 2026-11-30
- Status: komplett lokalt; **inte inskickad till GNOME**

## Resultat

Alla 429 aktiva strängar har radgranskats mot aktuell POT och källkod. Före granskningen var GNOME-statistiken 429/0/0; efter granskningen är den lokala katalogen 429/0/0 (översatta/luddiga/oöversatta). Ändrade befintliga poster: 49. Nya översättningar: 0. Inga fuzzy-poster eller tomma strängar återstår.

Källkoden granskades från commit `02c43414bf4c73ef8d6c0b80262fe59cb4a16f5a`.

## Kontroller

- `msgfmt --check`: godkänd, 429 översatta meddelanden.
- `msgcmp` mot aktuell POT: godkänd.
- Egna jämförelser av platshållare, markup, radbrytningar och acceleratorantal: godkända.
- `l10n-lint` utan `--gtk`: 0 fel och 2 varningar. Varningarna gäller identiska svenska pluralformer för ”%s and %u other” och kolon i den bokstavliga smileyn `:)`; båda är avsiktliga. Lintens informationsnotiser om minnesträffar har granskats manuellt.
- Hunspell `sv_SE`: alla 41 okända former granskade; se [undantag](hunspell-sv-undantag.md).

## Arkivfiler

- Original: [chatty.main.sv.original.po](chatty.main.sv.original.po)
- Granskad: [chatty.main.sv.reviewed.po](chatty.main.sv.reviewed.po)
- Diff: [chatty.main.sv.review.diff](chatty.main.sv.review.diff)
- POT: [chatty.main.sv.pot](chatty.main.sv.pot)
- QA-data: [format-check.json](format-check.json), [l10n-lint-final.json](l10n-lint-final.json)
- Aktivitetssida som hämtades: [activity-current.html](activity-current.html)
