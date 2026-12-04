# Welcome to GNOME — main/ui — svenska

- Damned Lies: <https://l10n.gnome.org/vertimus/welcome-gnome-org/main/ui/sv/>
- Källkod: <https://gitlab.gnome.org/Teams/Websites/welcome.gnome.org/-/tree/main>
- Granskad: 2026-12-02 mot senaste tillgängliga POT. Aktivitetssidan anger 291 meddelanden och visar POT uppdaterad 2026-12-01.
- Status före granskning: 291 översatta, 0 fuzzy, 0 oöversatta.
- Status efter granskning: 291 översatta, 0 fuzzy, 0 oöversatta.
- Nya översättningar: 0. Korrigerade befintliga poster: 161.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Granskning

Samtliga aktiva poster jämfördes med senaste POT och granskades rad för rad. Rättelserna gäller bland annat Git- och bidragsterminologi, naturlig svensk syntax, konsekvent skrivning av produktnamn och tydligare instruktioner. Produktnamn, källans knappnamn och tekniska identifierare har bevarats där texten hänvisar till dem.

## Validering

- `msgcmp` mot aktuell POT: godkänd; alla 291 nycklar matchar.
- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference welcome.gnome.org.main.ui.pot`: 0 fel, 0 varningar och 14 informationsnotiser. Notiserna gäller bland annat oförändrade egennamn, svensk omflyttning av Markdown-formatering samt kolon som introducerar ett kommandoblock. De är avsiktliga.
- `hunspell -d sv_SE`: kört på samtliga svenska strängar. Namn, identifierare, källans engelska knapp-/etikettnamn och tekniska sammansättningar redovisas i [hunspell-undantag.md](hunspell-undantag.md); rålistan finns i `hunspell-unknown.txt`.
- Egen strukturell kontroll: inga skillnader i platshållare, HTML-taggar, URL:er, Markdown-länkmål eller radbrytningar. Kodspann jämfördes som mängd eftersom svensk meningsordning flyttar exempelvis `.ssh` och `.pub` utan att ändra innehållet.
- Acceleratorer: ej tillämpligt; katalogen innehåller inga acceleratornycklar.

## Filer

- Original: `welcome.gnome.org.main.ui.sv.original.po`
- Granskad: `welcome.gnome.org.main.ui.sv.reviewed.po`
- Unified diff: `welcome.gnome.org.main.ui.sv.review.diff`
- POT: `welcome.gnome.org.main.ui.pot`
- l10n-lint: `l10n-lint.json`
- Hunspell-undantag: `hunspell-undantag.md`

## Inskickningsstatus

Uppladdad till GNOME Damned Lies 2026-12-04 med kommentaren **Granskad och klar** (åtgärd [1583740](https://l10n.gnome.org/vertimus/welcome-gnome-org/main/ui/sv/)). Aktuell POT kontrollerad 2026-12-04 (SHA-256 `0525a056bc4327f5eb59d3679da0bb09c5cfd2d74bd0c6b6bf047b1da15a7e36`); statistik 291/0/0. 161 befintliga översättningar rättades och inga nya strängar behövde översättas. Den inskickade sammanslagna PO-filen matchar den granskade filen exakt; `msgfmt --check --check-format` godkändes. l10n-lint: 0 fel och 0 varningar; strukturella kontroller godkända.
