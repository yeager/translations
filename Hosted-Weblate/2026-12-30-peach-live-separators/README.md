# Peach – avskiljare

Två svenska avskiljare förlorade avslutande blanksteg vid sparning i Weblate. API-uppladdningen och separata enhetsanrop accepterades, men återläsning visade fortfarande enbart komma och semikolon. Ingen lyckad rättning av dessa värden har verifierats. unit-readback.json innehåller resultatet. Källkoden använder värdena för att sammanfoga listor. En lösning behöver hantera mellanrummet vid sammanfogning eller stödja betydelsebärande blanksteg i resurserna.

Svlang-rapporten korrigerades 2026-12-30 efter att ett tidigare anrop hade fel syntax. Rapporten innehåller nu resultat från svlang check.
