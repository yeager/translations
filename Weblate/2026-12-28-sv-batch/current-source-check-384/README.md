# Förnyad källkontroll

Källfiler hämtades från Weblate den 29 december. Aktiveringsförsök för samtliga nio saknade svenska kataloger gav åter HTTP 403. Inget utkast skickades till Weblate.

HelixScreen har sex nya källtexter sedan förra uttaget. Det svenska YAML-utkastet har nu 7 756 texter, inklusive dessa sex. Projektets format- och YAML-kontroller passerade. En text finns i Weblate men saknas i den lokala upstream-klonen (1a82574). Förslagen är fortfarande fuzzy i PO-filen.

OpenHangars Weblate-uttag innehåller 4 050 poster. En ny Babel-extraktion från upstream (fb3bea4) gav 3 917 poster, alla matchande Weblate. De 133 övriga behöver utredas mot Weblates gren och extraktionsinställningar. De två nya PO-filerna använder faktiska gettext-kontexter. Tidigare interna kontext-id:n var avsedda för lokal granskning. Alla förslag är fuzzy och kräver fortsatt betydelsegranskning.
