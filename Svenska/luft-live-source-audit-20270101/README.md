# Luft – jämförelse med huvudgrenarna

9653 poster från Babblebird jämfördes med Fluent-källorna på de aktuella huvudgrenarna för Luft och Roof. Alla engelska källposter stämde. För Luft saknades 238 svenska nycklar på huvudgrenen och 191 översättningar skilde sig. För Roof skilde sig 8 översättningar. Resterande 9216 stämde. Exakta revisioner finns i summary.json.

Skillnaderna omfattar sparade Babblebird-granskningar. En skillnad visar inte i sig att huvudgrenens formulering är fel. Ingen separat PR skapades. Leverans till huvudgrenarna behöver följas upp via projektens Babblebird-flöde.

audit.py läser offentliga data med begränsad anropsfrekvens. Jämförelsen använder Fluent-syntaxträd och bortser från kommentarer och formatering. Komprimerade ögonblicksbilder innehåller källor och översättningar utan användaruppgifter.
