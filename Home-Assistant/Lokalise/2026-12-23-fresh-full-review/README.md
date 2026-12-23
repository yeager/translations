# Home Assistant Core — färsk Lokalise-synk och svensk granskning

Datum: 2026-12-23

## Omfattning

- HA Core-källkod: `454105a479c32624746b2b963a4a0a572799637b`
- Färsk Lokalise-export: 81 178 nycklar, hämtad 2026-12-23 00:40 UTC.
- 71 250 källsträngar; 50 642 vanliga svenska strängar lintgranskades.
- 20 420 källreferenser: 20 403 råa svenska referenser matchar HA-källans mål exakt; 17 alias saknas i Lokalise och lämnades orörda.
- 203 saknade källnycklar hoppas över enligt instruktion. Två engelska källavvikelser exkluderades.

## Verktyg

- `l10n-lint`: 12 fel, samtliga råkar på escaped radbrytningar där HA-källa och Lokalise/API normaliserar CR/LF olika; inga innehålls- eller platshållarfel bekräftades. 2 692 varningar, huvudsakligen interpunktion/boundary; ingen massändring gjordes eftersom UI-kontext avgör.
- `svlang skrivregler`: fyra träffar på tekniska namn (`www` två gånger och `WattTime` två gånger), falska positiva.
- `svlang consistency`: ren.
- Hunspell: många falska positiva på variabler, produktnamn och tekniska identifierare; inget verifierat svenskt stavfel hittades i denna breda passering.
- `swedish-tm`: HA:s kanoniska TMX konsulterades. Den installerade `l10n-lint`-versionen accepterar inte TMX direkt för `--translation-memory`; därför redovisas ingen automatiserad TM-passering.
- `swedish-foss-terminology`: glossary/tooling granskades; inget konkret termfel bekräftades.
- `l10n-reference-check`: kontrollprogrammets isolerade indata saknar HA:s fullständiga nyckelalias/ID-karta och gav därför falska saknade-mål. Den oberoende råa Lokalise-kontrollen jämförde alla 20 403 faktiskt förekommande referenser och fann noll avvikelser.

## Lokalise-status

Nio svenska poster har fuzzy/unverified-flagga (tre Tesla-inloggningsfält, en tom pluralpost, en Engie-sträng och fyra System Monitor-strängar). De ändrades inte i denna granskningspassering.

Ingen översättning skrevs till Lokalise i denna passering; inga verifierade innehållsfel återstod efter kontroll av radbrytningar och interna referenser.
