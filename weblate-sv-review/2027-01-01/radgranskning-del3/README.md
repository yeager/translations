# Svensk radgranskning, del 3

Varje gzip-fil innehåller en JSON-rad per Weblate-enhet. checks är maskinkontroller från ursprunglig ögonblicksbild, inte manuell granskning. proposal innehåller lokala förslag med varierande grad av manuell granskning och deras publiceringsstatus. Avsaknad av förslag betyder inte att raden är manuellt godkänd. Även oförändrade manuellt lästa rader kan sakna förslag.

Publicering kan blockeras av lås, behörigheter, röstningskrav eller tillfälliga HTTP-fel. Endast status verified betyder att målet återlästs med översatt eller godkänd status. Status already-present anger att målet fanns vid kontroll. Kvarvarande förslag och rader utan förslag behöver fortsatt arbete. Ögonblicksbilderna kan skilja sig från aktuell Weblate. linguistic_review anger lästa lokala rader. PO-arkiv kan innehålla uttryckligen märkta maskinutkast med fuzzy-status för ännu ej granskade rader.
