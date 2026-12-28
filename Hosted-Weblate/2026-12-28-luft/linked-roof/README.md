# Roof – svenska för Luft

Källan är https://github.com/Lantharos/Roof vid `8b44253201d4cbc6ddfe7d47952d912957595a11`. Lufts Babblebird-konfiguration länkar till Roof för bland annat aktivitetsfält och Start.

Patchen omfattar de 262 tidigare saknade posterna i shell, start, switchers och taskbar. Av dessa har 179 fått nya formuleringar och 83 har återanvänts från en exakt matchande engelsk text. Återanvändningen har kontrollerats mot sammanhanget. Befintliga översättningar i dessa filer har behållits.

Kör `python3 build.py` och `python3 check.py` i katalogen för att bygga och kontrollera patchen. Kontrollerna omfattar Fluent-syntax, variabler, pluralgrenar, msgfmt, l10n-lint, svlang, hunspell-sv och den svenska FOSS-termbanken. Stavnings- och termträffar behöver bedömas i sitt sammanhang. Resultaten finns i qa/. Patchen har även kontrollerats med git apply mot den angivna revisionen.

Ändringarna är lokala och arkiverade här. De har ännu inte skickats till Babblebird eller Roof. Övriga Roof-filer i reviewed/sv är oförändrade källkopior.
