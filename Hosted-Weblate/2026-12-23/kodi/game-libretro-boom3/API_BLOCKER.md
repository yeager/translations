# API-uppladdning blockerad

- Kodi-tokenen användes aldrig igen efter säkerhetsincidenten. Ingen serverändring har skickats för Boom3.
- Anonyma GET-anrop till statistik och enhetslistan returnerade HTTP 429 (`throttled`) och angav 83 454 sekunder till nästa tillgängliga anrop. Svaret dokumenterades 2026-12-23.
- Tokenrotation är ännu inte bekräftad. Den granskade filen kan därför inte laddas upp med den befintliga tokenen.
- Serverns aktuella enskilda QA-fel och aktuell statistik efter uppladdning kan inte verifieras medan API:t spärrar anrop. De senast tillgängliga förvärdena är 250/282 översatta, 0 fuzzy och 14 felande kontroller.

Nästa steg när spärren hävts och en roterad token finns: hämta komponentstatus och svensk statistik på nytt, skicka `delta-upload.po`, läsa tillbaka alla 57 ändrade strängar och uppdatera efterstatistiken. Projektets `translation_review=true`; filen ska inte godkännas av översättarkontot.

- Weblate-webbläsaren är utloggad (”Logga in” visas). Ingen filuppladdning gjordes i webbläsaren.
