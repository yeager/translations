# GIMP Help — master — dialogs — svenska

## Status 2026-11-29: radgranskning pågår

- Senaste POT: 3 407 poster, SHA-256 `b0815a6c…`; arbetsfilen matchar POT och har 3 407 översatta, 0 fuzzy och 0 oöversatta poster.
- Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta; statistiken är oförändrad sedan kontrollen.
- 320 poster har radgranskats i batch 147–149 och 151–164; 28 befintliga svenska texter har rättats, inga nya översättningar har lagts till. 928 poster återstår att radgranska.
- Batch 164 granskade 20 rader från `welcome-dialog.xml`. `Middle Gray` ändrades till `Mellangrå` och `dialogen Inställningar` till `dialogrutan Inställningar`. Batch 165 granskade ytterligare 20 rader och rättade fem formuleringar, bland annat ikonstorlek och `titlebar` → `namnlist`; Hunspell-undantagen dokumenteras i batchen. Batch 166 granskade ytterligare 20 rader och rättade åtta formuleringar; en lint-varning för Ctrl+1-9 inne i `<keycap>` dokumenteras eftersom källans kortkommandonotation bevaras.
- Batch 164: l10n-lint 0 fel/varningar och en dokumenterad DocBook-informationsnotis; markup och platshållare matchar. `Ikontema` har lagts till i hunspell-sv och täcks av test i båda ordlistorna.
- Ingen inskickning till GNOME har gjorts. Aktuella batchbevis ligger i `batch-164/`.

## Tidigare kataloggranskning

- GNOME-aktivitet: <https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/>.
- Ursprunglig lokal statistik vid granskningen 2026-11-23: 2 094 översatta, 148 fuzzy och 37 oöversatta poster.
- Katalogen fylldes lokalt mot en äldre POT under den tidigare granskningen. De äldre valideringsresultaten och terminologikorrigeringarna nedan gäller den körningen; katalogen genomgår nu ny radgranskning mot aktuell POT.
- Översättarmetadata: Daniel Nylander <gnome@danielnylander.se>.
- GNOME-inskick: inget.

## Riktad terminologikorrigering — 2026-11-26

Två befintliga poster använder nu **Fyll** som verktygsnamn och **fyllnadsverktyg** i löptext. Katalogens tidigare radgranskning och statistik ändras inte; ingen GNOME-inskickning har gjorts.
- Validering av termrättningen: `msgfmt --check --check-format` godkändes; l10n-lint rapporterade 0 fel och inga varningar i de ändrade posterna. Markup, platshållare, pluralformer och radbrytningar är oförändrade. Hunspell-SV markerade bara Wilber, GIMP-maskotens namn.
