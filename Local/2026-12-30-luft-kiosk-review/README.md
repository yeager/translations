# Luft – granskning av kioskspråket

Babblebirds offentliga svenska läsvy kontrollerades den 30 december 2026. Samtliga 10 022 poster hade ett översättningsvärde. Jämförelsen mot det lokala granskningsunderlaget gav 9 899 träffar, 110 avvikande värden och 13 poster utan motsvarighet i det underlaget. Avvikelserna är inte automatiskt fel.

Två kiosktexter föreslås ändras från ”startar om” till ”återställs”. Dokumentationen beskriver att sessionen avslutas, hemkatalogen återställs och användaren loggas in igen. Förslaget undviker att antyda att datorn startas om. Se web/docs/src/content/docs/organizations/kiosks.md i Luft vid revision 275807feb2777bfbd06412f006b28717b0c6e00d.

Patchen kan appliceras på den kontrollerade revisionen. Fluent-syntaxen validerades och platshållarna bevarades. Lint för de två ändrade posterna finns i changed-lint.json. Lint för hela filen gav åtta falska träffar för värden som börjar med Fluent-selektorer. Stavnings- och stilkontroller finns i hunspell.txt och svlang.json.

Förslaget är lokalt och har inte sparats i Babblebird. Ingen PR skapades.
