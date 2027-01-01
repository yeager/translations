# F-Droid – väntande Weblate-uppladdning

Två befintliga komponenter, website och website-tutorials, har kompletta svenska JSON-filer för uppladdning. Tidigaste tid är 1 januari 2027 kl. 10.25 svensk tid, efter den tidigare rapporterade rate-gränsen.

Upload.py jämför svenska och engelska fjärrfiler med sparade underlag. Endast granskade ändringar sammanfogas med den aktuella svenska filen. Ändrade källtexter eller konkurrerande översättningar ger konflikt och stoppar uppladdningen för komponenten. Skriptet laddar upp hela den sammanfogade filen och läser tillbaka ändringarna. Weblate kan skydda redan godkända texter. Ett avvikande återläsningsresultat räknas inte som verifierat.

Systemd-timern startar tjänsten vid angiven tid. Nya rate-limit- eller nätverksfel ger begränsade återförsök. Vid lyckad återläsning arkiveras resultatet i yeager/translations. Token läses från den befintliga behörighetsskyddade filen och ingår inte här.

Självtestet använder lokala filer och testar konflikter. Ingen liveuppladdning har gjorts ännu. De tre nya PO-komponenterna kräver separat behörighet att skapa språkfil och ingår inte i tjänsten.

## Simulerade flödestester

test_upload.py kör fem lokala tester för sammanslagning, konflikter, återläsning, upprepad körning och sparad väntetid vid HTTP 429 eller 503. Testerna använder simulerade svar och tillfälliga testuppgifter. De bekräftar ingen liveuppladdning.

Målfilernas 598 respektive 97 värden jämfördes också med de senaste lokala granskade JSON-filerna. Inga skillnader hittades.
