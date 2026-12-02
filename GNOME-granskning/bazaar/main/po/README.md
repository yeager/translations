# Bazaar — main/po — svensk granskning

- **Damned Lies:** [Bazaar, main, UI, svenska](https://l10n.gnome.org/vertimus/bazaar/main/po/sv/)
- **Källkod:** [World/bazaar](https://gitlab.gnome.org/World/bazaar), commit `c63fa0f22ca7e32f7770d09e828216eca844605d`.
- **Senaste POT:** hämtad 2026-12-02; 805 aktiva poster; SHA-256 `950f956f9508ac2ce83b0a691e4030979e205a198e9940e494f38a963e7f441d`.
- **Aktuell PO från Damned Lies:** 805 översatta, 0 fuzzy, 0 oöversatta enligt pluralformsmedveten kontroll (`msgfmt --statistics` ger 805 translated messages). Aktivitetssidan visar samma 805/0/0, uppdaterad 1 december.
- **Räkningsrättning:** äldre lokala poster angav 21 oöversatta. Det kom av att en tidigare räknare tittade på `msgstr` även för pluralposter; den ignorerade `msgstr[0]` och `msgstr[1]`. PO-filen har 805/0/0 när pluralformer räknas korrekt.
- **Ändringar:** 0 nya översättningar, 92 rättade befintliga poster. Rättningar omfattar behörighetsterminologi, fjärrkällor, undermappsnamn, app- och runtime-termer, Pride-kategorier och stavning.
- **Status:** helt granskad lokalt mot senaste POT. Ingen uppladdning till GNOME har gjorts.
- **Last-Translator:** Daniel Nylander <gnome@danielnylander.se>.

## Validering

- `msgcmp` mot senaste POT: godkänd.
- `msgfmt --check --check-format`: godkänd; `msgfmt --statistics`: 805 translated messages.
- `l10n-lint --language sv --reference <latest POT>`: 0 fel och 7 varningar. Samtliga varningar är väntade identiska svenska pluralformer där svensk böjning är densamma (till exempel *program* och *år*). Verktyget kördes utan `--gtk`.
- Hunspell-SV (`hunspell -d sv_SE -l`): 42 unika flaggade token granskades; rimliga produktnamn, facktermer och sammansättningar dokumenteras i [hunspell-undantag-2026-12-02.md](hunspell-undantag-2026-12-02.md).
- Platshållare, markup, radbrytningar, URL:er och acceleratorantal: 0 avvikelser. Inga nordiska acceleratorer.
- Vissa informationsnotiser från lint är avsiktliga: `Get` blir `/` enligt källkommentaren; `N/A` blir `-`; datumformatet `4/15/2024` lokaliseras till `2024-04-15`; `%.*fK` och `%.*fM` är format-/enhetssuffix; acceleratorer får en svensk position.

## Arkivfiler

- [Original PO](bazaar.main.2026-12-02.original.po)
- [Granskad PO](bazaar.main.2026-12-02.reviewed.po)
- [Unified diff](bazaar.main.2026-12-02.diff)
- [Senaste POT](bazaar.main.latest-2026-12-02.pot)
- [PO som hämtades från Damned Lies](bazaar.main.latest-2026-12-02.sv.po)
- [Hämtningsmetadata](fetch-info-2026-12-02.json)
- [Valideringsresultat](validation-2026-12-02.json)
- [l10n-lint](l10n-lint-2026-12-02.json)
- [Formatkontroll](format-check-2026-12-02.json)
- [Hunspell-undantag](hunspell-undantag-2026-12-02.md)
- [Hunspell-rålista](hunspell-unknown-2026-12-02.txt)
- [Damned Lies-sida före lokal granskning](activity-before-review.html)
