# GIMP Help — master — dialogs — svenska

## Status 2026-11-29: radgranskning pågår

- Senaste POT: 3 407 poster, SHA-256 `b0815a6c…`; arbetsfilen matchar POT och har 3 407 översatta, 0 fuzzy och 0 oöversatta poster.
- Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta; statistiken är oförändrad sedan kontrollen.
- 380 poster har radgranskats i batch 147–149 och 151–167; 50 befintliga svenska texter har rättats och inga nya översättningar har lagts till. 908 poster återstår att radgranska.
- Batch 160 rättade “Glossary entry” till “ordlisteposten”; batch 161 rättade “Paths Dialog” till “Dialogrutan Banor”. Batch 164–167 harmoniserade färgscheman, dialognamn, ikoninställningar, namnlist, uppdateringssökning, ångringshistorik och verktygsförinställningar.
- l10n-lint: batch 164 har en dokumenterad DocBook-informationsnotis; batch 166 har en varning för bokstavlig Ctrl+1-9-notation inne i `<keycap>`; batch 167 har 0 fel och 0 varningar. Alla batchers markup och platshållare matchar.
- `ikontema` har lagts till i hunspell-sv och testas i båda ordlistorna. Övriga godtagna Hunspell-flaggor dokumenteras i respektive batch.
- Ingen inskickning till GNOME har gjorts. Batchbevis finns i `batch-164/` till `batch-167/`.

## Tidigare kataloggranskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/>.
- Ursprunglig lokal statistik vid granskningen 2026-11-23: 2 094 översatta, 148 fuzzy och 37 oöversatta poster.
- Katalogen fylldes lokalt mot en äldre POT under den tidigare granskningen. De äldre valideringsresultaten och terminologikorrigeringarna nedan gäller den körningen; katalogen genomgår nu ny radgranskning mot aktuell POT.
- Översättarmetadata: Daniel Nylander <gnome@danielnylander.se>.
- GNOME-inskick: inget.

## Riktad terminologikorrigering — 2026-11-26

Två befintliga poster använder nu **Fyll** som verktygsnamn och **fyllnadsverktyg** i löptext. Katalogens tidigare radgranskning och statistik ändras inte; ingen GNOME-inskickning har gjorts.
- Validering av termrättningen: `msgfmt --check --check-format` godkändes; l10n-lint rapporterade 0 fel och inga varningar i de ändrade posterna. Markup, platshållare, pluralformer och radbrytningar är oförändrade. Hunspell-SV markerade bara Wilber, GIMP-maskotens namn.
