# VideoLingo – svensk lokal katalog

Förslaget utgår från aktuell main enligt revision.txt och PR #542:s svenska katalog. sv.proposed.json innehåller samtliga 344 engelska nycklar. 161 saknade översättningar har lagts till och 51 föråldrade nycklar tagits bort. changes.tsv redovisar skillnaderna.

Underhållaren bad att PR:n skulle vänta tills gränssnittstexterna stabiliserats. PR:n har därför lämnats oförändrad. Förslaget har inte skickats till upstream.

Platshållare jämfördes för samtliga 344 värden. msgfmt passerade. l10n-lint rapporterade 0 fel och två varningar för [y/N], som behållits för att motsvara installationsprogrammets inmatning. Svlang, Hunspell, FOSS-terminologibanken och svenska TMX-minnen användes som stöd. Träffar i översättningsminnet är förslag.

Projektets fullständiga testsvit och gränssnitt har inte körts. De tidigare svenska texterna och README har inte genomgått en ny fullständig språkgranskning här.

## Test i separat arbetskopia

Projektets tests/test_ui_translations.py kördes mot main enligt revision.txt med förslaget och svensk språkregistrering i arbetskopian. Alla 23 tester passerade. Testloggen, registreringsändringen och installerade paketversioner finns i validation/. Detta verifierar testfilen i en separat Python-miljö. Hela applikationens testsvit och videobearbetning har inte körts.

## README-uppföljning

README.sv.proposed.md har jämförts med aktuell engelsk README. Förslaget kompletterar bland annat leverantörer, installationsalternativ och dokumentationslänkar. readme-followup.patch visar ändringarna. Alla 15 interna sökvägar kontrollerades mot källträdet eller det föreslagna svenska dokumentet. Kodblocken är oförändrade. Språkkontroller och terminologisökning finns i readme-qa/. Ingen ändring skickades till PR:n.
