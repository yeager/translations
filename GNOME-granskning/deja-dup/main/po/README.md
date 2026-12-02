# Déjà Dup — main/po — svenska

- GNOME-katalog: [https://l10n.gnome.org/vertimus/deja-dup/main/po/sv/](https://l10n.gnome.org/vertimus/deja-dup/main/po/sv/)
- Källa: aktuell POT från GNOME Damned Lies; källrevision `b6b60bdb4929e4fb554ff0ed688f7055a0c30b86`; SHA-256 `6a175a966259cbb22a17506836f6704c1c92c7d0cf3b976886063d6d828497de`.
- API-status före lokal granskning: **Översatt 343 · luddiga 3 · oöversatta 3 · totalt 349**.
- Lokal granskning mot samma POT: **översatta 349 · luddiga 0 · oöversatta 0**.
- Ändringar: **3** nya ifyllda strängar, **3** luddiga strängar granskade och upplösta, **121** PO-poster ändrade totalt (varav **115** tidigare icke-luddiga översättningar rättades).
- Status: färdig lokalt; **inte inskickad till GNOME**.

## Validering

- `msgfmt --check --check-format`: godkänd, 349 översatta meddelanden.
- `msgcmp` mot aktuell POT: godkänd.
- Egen kontroll av platshållare, `$`-variabler, HTML-markup, inlinekod, URL:er, pluralformer, radbrytningar och acceleratorer: godkänd.
- `l10n-lint --language sv --reference deja-dup.main.current.pot`: 0 fel, 1 varning. Varningen `same-plurals` för `Every %d day(s)` är väntad: båda formerna skrivs `Var %d:e dag`. Informationsnotiserna gäller oförändrade officiella produktnamn och flyttade acceleratorer. `--gtk` användes inte.
- Hunspell kördes med `sv_SE`; 45 unika ord som inte finns i ordlistan bedömdes som godtagbara. Undantagen gäller produktnamn, protokoll, kommandon, konfigurationsvärden och fackord; se [hunspell-exceptions.md](hunspell-exceptions.md).

## Filer

- `deja-dup.main.current.pot` — POT som granskningen matchar.
- `deja-dup.main.sv.original.po` — PO före ändringar.
- `deja-dup.main.sv.reviewed.po` — granskad PO.
- `deja-dup.main.sv.diff` — unified diff.
- `live-stats-2026-12-02.json` — Damned Lies-statistik före granskning.
- `validation-current.json` — kontrollresultat och verifieringsmetadata.

## Aktuell status 2026-12-02

Damned Lies visar den aktuella PO-filen som 343/3/3. Aktivitetssidan visar samtidigt att Anders Jonsson laddade upp en översättning 2026-12-01 20:33 UTC; den inskickade filen var 349/0/0. API:t erbjuder inte `UploadTranslation`. Vänta på att workflow uppdateras; skriv inte över den pågående inskickningen.
