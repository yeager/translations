# QA – Saved Searches (2026-11-29)

- Crowdins QA-förkontroll accepterade inte payloadformatet först; rätt arrayformat gav tom resultatlista. Efter uppladdning rapporterade grenen 22/22 passerade och 0 misslyckade kontroller.
- `msgfmt --check --check-format` och `l10n-lint --language sv --terminology --reference source.pot` passerade.
- Maskinell kontroll av platshållare, radbrytningar, Markdown, teknisk identifierare och tre identiska bokstäver passerade för alla fem förslag.
- Hunspell flaggade endast `%{count}` (platshållare) och `saved_searches_min_trust_level` (teknisk identifierare).
- `svlang` gav 10,0/10 för fyra kandidater. E-postfrasen `Ett nytt resultat för den sparade sökningen … har hittats.` fick en falsk V2-varning; grammatiken är korrekt eftersom subjektet står först och hjälpverbet `har` står som andra satsled efter prepositionsfrasen.
- Inga ord med tre identiska bokstäver i följd förekommer.
