# Strata – komplett lokalt diagnostikutkast

Alla 1 187 nycklar i words-katalogen har svenska värden. De nio TSV-filerna innehåller källnycklar och granskade texter. build.py kontrollerar att alla nycklar och numrerade formatmarkörer stämmer och bygger words-sv.json.

Msgfmt passerade. L10n-lint gav 0 fel och 0 varningar. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes som stöd. Verktygen verifierar inte applikationens beteende. Källrevisioner finns i refs.json.

Utkastet är ännu inte skickat till PR 10838.
