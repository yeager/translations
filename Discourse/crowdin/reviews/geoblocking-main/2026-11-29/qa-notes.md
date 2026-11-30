# Geoblocking – granskning 2026-11-29

- Alla 8 aktuella strängar radgranskades och översattes.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` med svensk terminologi, `svlang skrivregler` och `svlang svengelska`: inga fel eller fynd.
- Hunspell-sv flaggar tekniska inställningsnycklar och produkttermen `Geoname-ID`; Crowdin QA 6/8 passerar och de två kvarvarande stavningskontrollerna gäller `Geoname-ID`.
- Samtliga 8 texter exakt återlästa. Översättningsgrad 100 %, godkännandegrad 0 % oförändrad.
- Inställningsnycklarna `geoblocking_blocked_countries` och `geoblocking_blocked_geoname_ids` bevarade exakt. `ISO 3166`, URL-formatinstruktion och kolon bevarade. Felmeddelandet är kort och opersonligt.
