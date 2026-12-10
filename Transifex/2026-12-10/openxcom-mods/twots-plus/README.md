# OpenXcom Mods — TWoTS+ svenskgranskning

**Klar:** alla 1 187 strängar har granskats rad för rad, översatts där översättning behövdes och verifierats via Transifex API. 0 strängar är tomma.

- Resurs: `o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence`
- Granskade block: 0–99, 100–199, 200–299, 300–399, 400–499, 500–599, 600–699, 700–799, 800–899, 900–999 och 1000–1186.
- Alla 1 187 mål lästes tillbaka från API:t; inga tomma mål eller källändringar återstod. Rad 900 rättades efter granskning: *below 10,000 feet* blev korrekt **på mer än 3 000 meters djup**.
- Full TMX med 1 187 poster finns i `sv-transifex-openxcom-mods-twots-plus.tmx` och har kopierats till `tools/swedish-tm/`. Batchfiler, PO-filer och readbackfiler dokumenterar granskningen.
- `msgfmt --check` godkänt. `svlang` fann inga skrivregelfel eller anglicismer. `l10n-lint` fann inga fel eller varningar i slutblocket. Hunspell-resultaten granskades manuellt; egennamn och speltermer lades inte automatiskt till i ordlistan.
- Transifex svarade med HTTP 500 när granskarflaggan skulle sättas. Innehållet är sparat och verifierat, men API:t visar inte posterna som proofread.
- Termval följer granskningens kontext, bland annat `alien → utomjording`, `armor → pansar` och `aqua plastics → akvaplast`.

Samtliga batchar och slutlig TMX är säkerhetskopierade till `yeager/translations` på `main`.
