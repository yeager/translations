# MuseScore Studio svensk radgranskning

Källfilerna är från MuseScore Studio 4.7.8 (2026-12-03). Arbetet gäller enbart `sv`; `sv_SE` lämnades orörd. Transifex har separata mål för Swedish och Swedish (Sweden). Issue #35935 begär att projektet konsoliderar översättningen till `sv`.

## Granskning

- `musescore_sv.ts`: 7 425 strängar; l10n-lint 0 fel och 95 varningar; Qt lrelease skapar 7 425 översättningar, 0 oavslutade; svlang 0 anglicismer.
- `instruments_sv.ts`: 3 171 strängar; 37 tidigare tomma poster kompletterade; l10n-lint 0 fel och 279 varningar; Qt lrelease skapar 3 171 översättningar, 0 oavslutade; svlang 0 anglicismer.
- Fel korrigerade omfattar platshållare, felaktig radbrytning, HTML-taggar, tangentbordsacceleratorer, engelska UI-rester och instrumentbeskrivningar.
- Många källidentiska termer är noter, dynamik, internationella musiktermer och egennamn; de behölls när en svensk översättning vore felaktig.

## Inskickning

Inte uppladdat. Transifex API svarade behörighetsfel för projektet; kontot behöver först få åtkomst till Swedish (`sv`). Använd inte Swedish (Sweden) (`sv_SE`).

Se `review-report.json` och rapporterna `*-lint-reviewed.json` för detaljer.
