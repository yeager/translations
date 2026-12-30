# Dawarich – integritet och platsförfrågningar

Fyra svenska katalogtexter har förtydligats. Punkter i integritetszoner skiljs från familjens historik, offentliga framsteg beskrivs tydligare och videons lagringsregel nämner att filen tas bort. En längre katalogtext för platsförfrågningar fick även källtextens avslutande ”Visa begäran:”.

Den längre platsförfrågan används inte av de granskade e-postmallarna. De använder separata nycklar för meddelandet och länken. Den kompletterade texten lägger därför inte till en extra länk i de mallarna.

Patchen utgår från 6473705a4a38d82a216b20874826ab489aa78990 och innehåller även tidigare svensk lokalisering och Ruby-korrigeringen av interpolationsnyckeln. Den tidigare leveransen finns i dawarich-map-language-followup. Inga ändringar har skickats till upstream.

Strukturkontrollen passerade för 15 filer och 4 886 strängar. Msgfmt, l10n-lint, svlang, Hunspell, FOSS-termbanken och 15 svenska översättningsminnen användes för de fyra ändrade texterna. Full Rails-körning har inte gjorts.
