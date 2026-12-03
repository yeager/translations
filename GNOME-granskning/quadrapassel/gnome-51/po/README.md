# Quadrapassel — gnome-51 — gränssnitt

- GNOME-katalog: https://l10n.gnome.org/vertimus/quadrapassel/gnome-51/po/sv/
- Upstream-kod: https://gitlab.gnome.org/GNOME/quadrapassel/-/tree/gnome-51
- Grencommit: `e7ba395e2adc79105a73c7f6afa2272a374a3040` (2026-10-10).
- POT hämtad från Damned Lies API 2026-12-02; SHA-256 `c8a1b0925b67de8b989650f1af1a83277d9109ed5ddc8dfcd8c975d2592af0a6`.
- Svensk PO före granskning: 103 översatta, 0 fuzzy, 0 oöversatta. POT: 103 aktiva strängar.
- Hela katalogen radgranskad: 103 strängar. 0 nya översättningar; 54 befintliga poster rättade. Slutresultat: 103 översatta, 0 fuzzy och 0 oöversatta.

## Granskningsnoteringar

Rättade bland annat stela formuleringar, inkonsekventa termer för fallande klossar och slumptalsfrö, felaktig översättning av `Hold` (reservfunktionen), samt `Game View` till `spelplan`. `Tetris` och produktnamnet behålls. Acceleratorer har bevarats eller flyttats till naturliga svenska bokstäver; inga å/ä/ö-acceleratorer används.

`swedish-tm` användes som stöd. Träffarna för Quadrapassel kontrollerades mot aktuell kod och granskades manuellt. Felaktiga äldre TM-formuleringar ersätts med de granskade paren.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot aktuell POT: godkänd.
- `l10n-lint --language sv --reference quadrapassel.gnome-51.latest.pot`: 0 fel, 0 varningar; två informationsnotiser om korrekt flyttade acceleratorer. `--gtk` användes inte.
- Egen kontroll av PO-nycklar, platshållare, markup, källradbrytningar och acceleratorantal: godkänd.
- Hunspell-SV: tre godtagna undantag (produktnamn/sammansättning och spelnamn); se `hunspell-undantag.md`.
- `Last-Translator`: Daniel Nylander <gnome@danielnylander.se>.

## Insändningsstatus

Lokalt färdiggranskad men blockerad för insändning. Aktivitetssidan visar att en annan gren (`main`) har pågående aktivitet och anger att användaren behöver vara inloggad och medlem i Swedish-teamet för att skapa en åtgärd. Ingen ändring har skickats till Damned Lies.

## Arkivfiler

- [Original PO](quadrapassel.gnome-51.sv.original.po)
- [Granskad PO](quadrapassel.gnome-51.sv.reviewed.po)
- [Unified diff](quadrapassel.gnome-51.sv.review.diff)
- [Aktuell POT](quadrapassel.gnome-51.latest.pot)
- [API-statistik](live-stats.json)
- [Aktivitetsstatus efter granskning](activity-status.json)
- [Lintresultat](l10n-lint-final.json)
- [Formatkontroll](format-check.json)
- [Hunspell-undantag](hunspell-undantag.md)
- [Källfiler och SHA-256](source-checksums.json) · [Upstream-commit](upstream-commit.json)
## Live-status 2026-12-02

Damned Lies varnar för pågående aktivitet på grenen main. Live-API 2026-12-02 visar 103/0/0 och uppladdningsåtgärd finns; vänta tills grenvarningen är borta.


## Live-kontroll 2026-12-03

API-statistik: 103/0/0. API:t erbjuder `UploadTranslation`, men aktivitetssidan fortsätter att varna om pågående aktivitet på `main` och uppmanar till aktivitet i en enda gren åt gången. Uppladdningen avvaktar därför tills den konflikten har lösts. Aktuell aktivitetssida och API-svar sparades i `activity-current-2026-12-03.html`, `live-stats-2026-12-03.json` och `available-actions-2026-12-03.json`.
