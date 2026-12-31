# JASP Predictive Analytics – svenska för PR 130

Källrevision 1c72757ae2d475dd37705d2d30ea76514b350069.
R-katalogen extraherades med JASP:s egna funktioner från jasp-actions
revision 7abda29a4c11af777d0ade91213ae2fc0680fd18. Qt lupdate användes
för QML. Katalogerna innehåller 102 R-poster och 146 QML-poster.

Av 36 tidigare avlästa svenska R-poster matchar 32 PR-källan. De behålls
med två dokumenterade korrigeringar. Fyra äldre poster utgår och 70
nya R-texter har översatts. För QML har alla 146 texter utarbetats som
ett lokalt förslag. Den aktuella svenska QML-katalogen kunde inte
avläsas på nytt från Weblate på grund av anropsgränsen. Förslaget måste
därför jämföras med aktuella svenska mål innan någon import görs.
source-diff.json visar de 20 tillkommande QML-nycklarna.

## Kontroller

Alla 102 R-uppslag passerade i lokal R 4.6.1. Qt 6.11 kompilerade och
läste alla 146 QML-översättningar utan avvikelser. Projektets arbetsflöde
använder Qt 6.8 och R 4.5.1. Den låsta JASP-miljön och fullständiga
analyser har inte körts här.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-foss-terminology och
15 svenska översättningsminnen kördes. Lint rapporterade 0 fel och
11 varningar, främst interpunktion. Formatfält och HTML-taggar kontrollerades.
Gitleaks fann inga träffar.

Ingen uppladdning gjordes. PR:n är ett utkast och katalogerna behöver
stämmas av mot Weblate efter att källändringarna införlivats.

## Reproduktion

build.py använder de sparade källkatalogerna, R-live.json och
översättningsfilerna med radnummer. R-baseline.po är den spårade
katalogen, vars mål var tomma i den hämtade revisionen.
bash run-qa.sh upprepar verifieringen. Qt-testet kräver Qt6Core och g++.
R-miljön beskrivs i jasp-predictive-native-r-check-20261231.

För ny källutvinning, kör python3 fetch-source.py och bash extract.sh.
De extraherade filerna hamnar i den lokala R-cachen för jämförelse.
