# Flatseal svensk l10n-granskning

- Källkod: `tchx84/Flatseal`, branch `master`, commit `79b303b9779a2b6355b2b2eeb0c7155d25f9959f`.
- Fil: `po/sv.po` (hela katalogen hämtad och granskad lokalt).
- 149 aktiva strängar. Tre fuzzy och en tom sträng kompletterades. 47 katalogposter ändrades; samtliga 149 aktiva strängar granskades mot källtext och sammanhang.
- Inga obsolete-poster fanns i katalogen; inga obsolete-poster ändrades.
- PO-headerns revisionsdatum och Last-Translator uppdaterades.

## Kontroller

- `msgfmt --check --statistics`: 149 översatta meddelanden.
- `l10n-lint` 1.23.35: 0 fel, 0 varningar. Endast informationsnotiser om mnemonic-markörer som flyttats till naturliga svenska bokstäver och oförändrat personnamn.
- `hunspell-sv` 2026.12.5: alla träffar granskades; kvarvarande kandidater är namn, tekniska identifierare, exempelvärden eller giltiga sammansättningar.
- Swedish-TM: fem exakta matchningar kontrollerades; fyra befintliga strängar behölls enligt minnet och `Permissions` följer Flatseals egen etablerade användning av “Behörigheter”.
- Swedish FOSS Terminology: högkonfidensposter för bl.a. `Sandbox`, `Keyboard shortcuts`, `Location`, `Reset`, `Socket` och `Variables` kontrollerades mot sammanhang. Termbankens splittrade förslag för `permission(s)` behandlades som vägledning; projektets egen konsekventa UI-term “behörighet” behölls.
- Svenska skrivregler: inga fel hittades.

## Inskickning

Pull request: https://github.com/tchx84/Flatseal/pull/917

Se `sv-original.po`, `sv-reviewed.po`, `l10n-lint.json`, `po-diff.json`, `swedish-tm-exact-matches.json`, `terminology-check.tsv` och `hunspell-sv-report.txt` för granskningsunderlaget.
