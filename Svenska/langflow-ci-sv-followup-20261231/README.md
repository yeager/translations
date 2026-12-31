# Langflow – svensk komplettering

[PR 14864](https://github.com/langflow-ai/langflow/pull/14864) saknade 1 137 engelska nycklar och hade två avvikande platshållare på commit 3e449e2dc8d7a1a51bada8c7e6d3bd3fb442de73.

sv-refined.json innehåller den lokala svenska katalogen. review-ledger.json visar källtext och förslag för de saknade nycklarna. Arbetet kombinerar lokal maskinöversättning, återanvändning, terminologi och riktade kontextkorrigeringar. Kontextkorrigeringarna finns i context-overrides.tsv. De två befintliga platshållarfelen rättades och sju föräldralösa nycklar togs bort.

Projektets check-i18n.mjs passerade för alla nio språk. Kontrollen hoppade över 259 dynamiska nyckelanvändningar. msgfmt passerade. l10n-lint rapporterade 0 fel och 38 varningar, bland annat interpunktion och sammansättningar. svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Automatiska fynd omfattar även platshållare och produktnamn. Kontrollerna ersätter inte funktionstestning i gränssnittet.

translate.py kräver ctranslate2, sentencepiece och den lokala Argos-modellen för engelska till svenska. refine.py tillämpar terminologi och kontextkorrigeringar. Ursprungliga underlag och kontrollresultat finns i katalogen.
