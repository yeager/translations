# Peach – samlad svensk granskning

Elva aktuella Weblate-kataloger med 13 183 poster kontrollerades med msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologibank och översättningsminne. Källtexterna på engelska hämtades från den lokala källkodsversionen 945ae9bb. Rapporten innehåller kontrollernas sammanfattningar och kontrollsummor för de lokala rapporterna. Termträffar och minnesvarianter är förslag för bedömning.

Sju lintfel gäller radbrytningar i längre utvecklartexter. Styckeindelningen är oförändrad i dessa sju fall. Det bevisar inte att all Markdown eller innebörd är korrekt.

27 fragment saknar inledande eller avslutande blanksteg jämfört med den engelska källan. Bland annat används listavskiljare vid sammanfogning i frontend och Python. Efter uppladdningsförsök och separat API-läsning återkom alla 27 med samma normaliserade text som före försöket. Inga av de avsedda blankstegsändringarna kunde verifieras live. Ändra inte fler gånger utan att utreda källformatet och Weblates automatiska blankstegshantering. Den kinesiska källtexten för exempelvis shell:format.listSeparator är ”、”. Weblates dokumentation beskriver automatisk anpassning av kantblanksteg. Detta är en möjlig förklaring, inte en bekräftad serverkonfiguration.

Källkodens anropsställen behöver bedömas med projektet. Förslag är att låta språkmedvetna formatteringsfunktioner hantera avskiljare och mellanslag, med tester för både svenska och kinesiska. Någon sådan ändring har inte skickats.
