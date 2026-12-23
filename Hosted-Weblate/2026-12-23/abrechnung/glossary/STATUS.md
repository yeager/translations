# abrechnung/glossary — svensk förkontroll (2026-12-23)

Projekt: [abrechnung på Hosted Weblate](https://hosted.weblate.org/projects/abrechnung/glossary/)
Källkod: [SFTtech/abrechnung](https://github.com/SFTtech/abrechnung)

## Aktuell status

- Senaste upstream-release: v1.9.0, publicerad 2026-11-14. Senaste commit som kontrollerades: 2026-12-17. Projektet är aktivt.
- Aktuell komponentlista innehåller `frontend` (i18next v4, `libs/translations/src/lib/*.json`) och `glossary` (TBX, `*.tbx`).
- Projektets granskningsflöde är avstängt (`translation_review=false`); komponenten är olåst (`locked=false`) och ärver projektinställningen.
- Svensk statistik: 0/0 poster, 100 %, 0 fuzzy och 0 QA-fel. Engelsk källstatistik: 0/0 poster.
- Komponentens repository anges som `local:`.

## Källfil och validering

Weblate svarade 404 på den engelska filexporten eftersom källspråket inte innehåller några poster. Den befintliga kompletta TBX-exporten `../glossary-sv.tbx` är giltig XML men innehåller noll termposter. Ingen export gjordes om. `xmllint` godkände filen; `l10n-lint` utan `--gtk` rapporterar att det saknas engelska TBX-poster, vilket speglar den tomma källan. Hunspell och termjämförelse har inga poster att granska.

## Resultat

Ingen svensk ändring behövs eller kan göras i den här komponenten. Det finns inga källtermer och inga oöversatta termer. Blockeraren är att Weblate inte tillhandahåller en engelsk fil när komponenten är tom; API-statistiken visar ändå tydligt 0 källposter och 0 svenska poster.
