# Strata – komplett lokalt basutkast

Basens 3 707 engelska nycklar har svenska värden. 199 saknade texter har översatts och 6 ändrade källtexter har omarbetats. Ytterligare 6 befintliga värden justerades för bland annat blanksteg, URL-exempel och gränssnittsterminologi. 186 föråldrade nycklar har uteslutits och listas i obsolete.json.

build.py kontrollerar nyckeltäckning och formatmarkörer för ändringarna. Alla basens formatmarkörer jämfördes dessutom separat. Msgfmt passerade. L10n-lint gav 0 fel och 44 varningar, främst om versalisering. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska TMX-minnen användes. Äldre värden är inte fullständigt manuellt granskade.

Källrevisionerna finns i refs.json. Utkastet är ännu inte skickat till PR 10838. Andra katalogfamiljer och sammanslagning återstår.
