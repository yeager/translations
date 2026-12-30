# Lokal installation av det svenska utkastet

Kopiera katalogen `mods/tuxemon/l18n/sv_SE` till motsvarande plats i en Tuxemon-arbetskopia av revisionen i `../revision.txt`. Spelet upptäcker katalogen och kompilerar PO-filen vid start. Välj sedan `sv_SE` i språkmenyn.

Utkastet innehåller 5 306 av 5 400 unika nycklar. Saknade översättningar faller tillbaka till engelska. Källkonflikter finns dokumenterade i `../source-collisions.json`. Utkastet är ännu inte inlämnat eller godkänt av projektet.

För att kontrollera leveransen från granskningskatalogen, kör `python3 test-delivery.py /sökväg/till/Tuxemon`. Testet använder projektets LocaleFinder, GettextCompiler och TranslatorPo, kontrollerar alla översatta värden samt testar engelsk reservtext och formatering.
