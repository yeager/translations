# Peach – slutkontroll av svenska

Kontroll 2026-12-30. Weblate hade 3 914 svenska serverrader och 2 224 utvecklarrader i tillstånd 20 (översatta). Alla 6 138 ID:n återfanns i arkivet och måltexterna överensstämde med en färsk hämtning.

De två TSV-filerna innehåller hämtad måltext samt kinesisk och engelsk källtext. Tidigare delgranskningar och verifierade ändringar finns i övriga kataloger under Hosted-Weblate/2026-12-30-peach-final.

## Kontroller

- Inga skillnader i {{…}}-platshållare, kommandoflaggor eller printf-format i jämförelsen med kinesisk källa.
- msgfmt genomfördes med formatkontroll. Den genererade PO-filens metadata ger varningar om saknade huvudfält.
- l10n-lint, hunspell-sv och svlang med både språk- och svengelskakontroll kördes. Resultaten innehåller bland annat längd-, skiljeteckens-, kod- och radbrytningsflaggor. Dessa är granskningssignaler och har inte alla bedömts individuellt.
- Den lokala svenska översättningsminnesfilen omfattar 179 TMX-filer. Exakta normaliserade engelska källtextträffar hittades för 212 serverrader och 92 utvecklarrader.
- Terminologibanken användes för att identifiera fraskandidater med minst 0,95 i angiven konfidens. Träffarna kräver kontextuell bedömning.

Arkivmatchning och maskinkontroller bevisar inte fullständig språklig kvalitet eller att en mänsklig projektgranskare har godkänt texterna.
