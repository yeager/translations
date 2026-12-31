# Langflow – lokal svensk komplettering

[PR 14864](https://github.com/langflow-ai/langflow/pull/14864) hade ett misslyckat paritetssteg på commit 3e449e2dc8d7a1a51bada8c7e6d3bd3fb442de73. CI-loggen rapporterade 1 139 problem. Den svenska filen saknade 1 137 engelska nycklar och hade två avvikande platshållare.

sv-refined.json är ett lokalt granskningsutkast. De saknade nycklarna fylldes genom återanvändning av entydiga befintliga översättningar, en lokal Argos-modell och en terminologipass. Sju föräldralösa nycklar utelämnades. De två befintliga platshållarfelen rättades.

Projektets check-i18n.mjs passerade med utkastet i en lokal kopia av PR-grenen. Det styrker nyckel- och platshållarparitet. Det styrker inte översättningarnas språkliga kvalitet.

Utkastet innehåller maskinöversättningar med kända språkfel och är inte färdiggranskat. Ingen ändring har pushats till PR:en. CI-felet kvarstår därför där. Fullständig kontextgranskning och ytterligare korrigering behövs före inlämning.

translate.py kräver ctranslate2, sentencepiece och den lokala Argos-modellen för engelska till svenska. refine.py tillämpar terminologin. review-ledger.json visar källtext och förslag för de saknade nycklarna. Msgfmt, l10n-lint, svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Lint rapporterade 0 fel och 35 varningar.
