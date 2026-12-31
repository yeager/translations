# Strata – kompletta lokala utkast för GTUI, GUI och Live

De tre svenska JSON-filerna innehåller nu samtliga 895 engelska nycklar vid revisionen i refs.json. De sammanför tidigare svenska texter med 736 nya översättningar. build.py kontrollerar nyckeltäckning och numrerade formatmarkörer. Tidigare delutkast och granskningsrapporter finns separat i arkivet.

Msgfmt passerade. L10n-lint gav 0 fel och 4 varningar om versalisering och & i Q&A. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes. Nyckeltäckning styrker inte att hela gränssnittet fungerar eller att alla äldre texter är semantiskt korrekta.

Utkastet är ännu inte skickat till PR 10838. Andra katalogfamiljer och sammanslagning återstår. qa.py bygger granskningskatalogen.
