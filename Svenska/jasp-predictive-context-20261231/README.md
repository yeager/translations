# JASP Predictive Analytics – kompletterad svensk kontextgranskning

Underlaget gäller PR 130 vid 1c72757ae2d475dd37705d2d30ea76514b350069. Kontrollera aktuellt PR-huvud före eventuell import.

Elva poster har justerats i R- och QML-katalogerna. Ändringarna gäller bland annat styrdiagram för binära data, tabeller över avvikande observationer, sannolikhetsmått och formuleringar i varningar. changes.json redovisar varje ändring. Basfilerna innehåller föregående förslag och refine.py återskapar de nya katalogerna.

## Kontroller

- 102 R-uppslag och 146 Qt-uppslag passerade i lokala körmiljöer.
- Msgfmt, formatmarkörer och HTML-taggar kontrollerades. L10n-lint gav 0 fel och 11 varningar.
- Svlang, hunspell-sv, svensk FOSS-termbank och 15 svenska översättningsminnen kördes. Gitleaks fann inga träffar.
- Term- och minnesträffar är förslag som kräver bedömning i sammanhang.

## Status

Förslaget är lokalt. Aktuella svenska QML-mål kunde inte läsas från Weblate på grund av anropsgränsen. Jämför med aktuella mål innan import så att andra bidrag bevaras. PR:n är ett utkast och en fullständig JASP-körning har inte gjorts.
