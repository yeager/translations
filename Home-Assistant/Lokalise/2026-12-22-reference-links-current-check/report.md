# Home Assistant Core – kontroll av Lokalise-referenser

Granskad 2026-12-22 mot Core `454105a479c32624746b2b963a4a0a572799637b` och råa svenska Lokalise-värden hämtade med `disable_references=1`.

## Resultat

- Tolv källreferenser kontrollerades: elva från den aktuella Core fuzzy-batchen och den tidigare Teslemetry-länken som hade markerats `readback-needs-review`.
- `l10n-reference-check --project ha --check`: 12 referenser, 0 problem. Samtliga mål har råa `[%key:…%]`-länkar och upplöst svensk text som matchar ägaren.
- Den äldre Teslemetry-länken pekar på `component::teslemetry::issues::key::title`; rå Lokalise-readback visar länken och vanlig API-readback matchar ägarens svenska text.
- Ingen översättning behövde ändras i denna kontroll. En tillfällig key-id-probkonvertering på en Bayesian-länk återställdes till dess verifierade källnyckelreferens och kontrollerades igen.

## Språkkontroller av upplösta referenstexter

- `l10n-lint`: 18 rader, 0 fel och 0 varningar.
- `svlang skrivregler`: 0 träffar.
- `svlang svengelska`: 0 träffar.
- Hunspell-sv markerade endast platshållarnära `name` och `vehicle`.

Bilagorna innehåller råa käll-/målsträngar, Lokalise-ID:n och maskinella granskningsresultat.
