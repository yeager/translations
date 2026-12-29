# OmniGet – tomma källsträngar

De sex poster som Weblate räknar som oöversatta har tomma värden även i den engelska upstream-filen vid commit i source-check.json.

Fyra poster är åtgärdsetiketter för felkort. I src/routes/+page.svelte visas åtgärdsknappen bara om etiketten innehåller text. canvas.visit.closed.left har också ett tomt standardvärde i closedText i VisitPanel.svelte. music.lyrics.source_none saknar direkt referens i sökningen av källkoden. Dess avsedda användning behöver bekräftas av projektet.

Ingen svensk text har lagts till där. För de avsiktligt tomma värdena skulle text kunna ändra gränssnittets beteende. Weblate kan fortsätta redovisa dem som tomma. Källfilens utformning avgör om de bör undantas från översättningsstatistiken.
