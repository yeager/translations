# LobeHub – svensk källtextgranskning

Canary 8c9c3ef1c19f490e60bfb6211bea1fb190d8a793 jämfördes med PR 25853, huvud c836ad70da627cd7f918ee29e5673952f0d9c2ce. Av nycklarna matchar 27 389 utan upptäckt strukturavvikelse. 769 saknar svenska, 35 har ändrad engelska och 493 svenska nycklar saknar motsvarighet i aktuell engelska. drift.tsv innehåller jämförelsen.

changed-source-review.tsv innehåller kontextanteckningar för alla 35 ändrade källtexter. Särskilt viktiga fall gäller kvoten för reläanslutningar, förnyelse av abonnemang och fjärrvisning av andra datorer. Automatisk lint av dessa 35 poster rapporterade noll fel och två varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

Projektet anger i AGENTS.md att övriga språk ska genereras av auto-i18n. Den senaste körningen, 52642346360, avslutades med cancelled under Update i18n och hoppade över PR-steget. Genereringen behöver slutföras i projektets arbetsflöde. Inga genererade kataloger eller PR-grenar ändrades.
