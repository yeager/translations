# Peach – svensk granskning

Ögonblicksbild av Weblates svenska komponenter catalog, manage, server och dev, 2026-12-30. Engelska källtexter hämtades från Peach vid revision 945ae9bbcc3f6fb3a98271d8ac22a6a347497041. Katalogen innehåller 8 955 poster (1 588, 1 229, 3 914 respektive 2 224). Inga tomma eller fuzzy-poster i exporterna. 220 pluralnycklar kopplades till engelsk other-form. Pluralalternativen finns i plural-keys.json.

## Kontroller

l10n-lint, svlang, hunspell-sv, svensk terminologibank och installerade svenska TMX-minnen användes. Resultaten finns i respektive rapport. msgfmt kördes också på de exporterade PO-filerna. Lint rapporterade nio avvikelser i radbrytningsantal och 1 433 varningar. Radbrytningar och skiljetecken behöver bedömas i sitt sammanhang. Automatiken bevisar inte att varje översättning är semantiskt korrekt. Terminologi- och TM-träffar är förslag för bedömning, inte automatiska ersättningar.

## Kända problem

Weblate trimmar avslutande blanksteg i vissa sammansättningsfragment. Exempel är dev.common.commaSeparator och dev.common.clauseSeparator. Försök att spara blanksteg via API gav återläsning utan blanksteg. De berörda nycklarna används som avskiljare i kod. Detta kräver en ändring av hur avskiljare byggs eller lagras. Se även separat arkiv för försöket. Inga ändringar av dessa två värden kunde verifieras.

catalog.po är en arbetskatalog där msgid innehåller engelsk källtext och msgctxt anger komponent och nyckel. build.py förutsätter tidigare lokala källfiler och Weblate-exporter i /tmp. Rapporten är en ögonblicksbild och ska jämföras med aktuell upstream innan ändringar skickas.

Svlang-rapporten korrigerades 2026-12-30 efter att ett tidigare anrop hade fel syntax. Rapporten innehåller nu resultat från svlang check.
