# Svensk kontroll av tal och formatmarkörer

Aktuella Weblate-exporter hämtades för Hypha, Noark, po4a, PyPA, EasyEffects och flera F-Droid-komponenter. Taljämförelsen omfattade sex PO-filer. Övriga exporter använder andra format och ingick inte i tal- och markörjämförelsen.

74 kandidater granskades i sitt sammanhang. Skillnaderna beror främst på utskrivna tal, svensk talnotation, ackordsbeteckningar och diagrametiketter. En engelsk etikett i po4a:s diagram ändrades från ”up-to-date” till ”aktuell”. Hela den aktuella svenska PO-filen skickades via Weblate API och ändringen återlästes. Se change.json och result.json.

Msgfmt passerade. L10n-lint rapporterade ett fel för diagrammets klammerparenteser, som är läsbara etiketter och inte formatargument. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd för kontrollen. Den automatiska granskningen omfattar inte alla semantiska fel.
