# Roof – svenska för Luft

Källan är https://github.com/Lantharos/Roof vid `8b44253201d4cbc6ddfe7d47952d912957595a11`. Lufts Babblebird-konfiguration länkar till Roof för bland annat aktivitetsfält, Start, snabbinställningar och inloggning.

Patchen omfattar 751 saknade poster i de länkade filerna samt 15 i Roofs tandem.ftl, som inte ingår i Lufts aktuella Babblebird-konfiguration. Totalt 566 formuleringar har skrivits för granskningen och 200 har återanvänts från exakt matchande engelska texter och kontrollerats i sitt sammanhang. Befintliga översättningar har behållits.

Kör `python3 build.py` och `python3 check.py` i katalogen för att bygga och kontrollera patchen. Kontrollerna omfattar Fluent-syntax, variabler, pluralgrenar, msgfmt, l10n-lint, svlang, hunspell-sv och den svenska FOSS-termbanken. Resultaten finns i qa/. Stavnings- och termträffar behöver bedömas i sitt sammanhang. l10n-lint rapporterade inga fel och 47 varningar. svlang gav stilträffar. Fluent-körningen gjorde 4 240 formateringar utan fel. För att köra runtime.mjs behövs @fluent/bundle och @fluent/syntax.

Patchen har kontrollerats med git apply mot den angivna revisionen. Ändringarna är lokala och arkiverade här. De har ännu inte skickats till Babblebird eller Roof. keyboard.ftl är en oförändrad källkopia.

Befintliga Roof-texter har också granskats. Bland annat rättades kortkommandodialogens innebörd, utloggningens nedräkning och felmeddelanden i Tandem. Rättningarna finns i linked-roof/corrections/.
