# Förnyad källkontroll

Källfiler hämtades från Weblate den 29 december. Aktiveringsförsök för samtliga nio saknade svenska kataloger gav åter HTTP 403. Inget utkast skickades till Weblate.

HelixScreen har sex nya källtexter sedan förra uttaget. Det svenska YAML-utkastet har nu 7 756 texter, inklusive dessa sex. Projektets format- och YAML-kontroller passerade. En text finns i Weblate men saknas i den lokala upstream-klonen (1a82574). Förslagen är fortfarande fuzzy i PO-filen.

OpenHangars Weblate-uttag innehåller 4 050 poster. En ny Babel-extraktion från upstream (fb3bea4) gav 3 917 poster, alla matchande Weblate. De 133 övriga behöver utredas mot Weblates gren och extraktionsinställningar. De två nya PO-filerna använder faktiska gettext-kontexter. Tidigare interna kontext-id:n var avsedda för lokal granskning. Alla förslag är fuzzy och kräver fortsatt betydelsegranskning.

OpenHangars Weblate-källor kontrollerades också mot samtliga 4 050 aktuella enheter. Inga tillägg, borttagningar eller ändringar hittades.

Meadowboard och Rotorflight har nu JSON-utkast med samma struktur som Weblates aktuella källfiler. Meadowboard har 2 323 förslag. Rotorflight har 2 095 förslag och tio kvarlämnade källvärden, enligt den separata rapporten. JSON-formatet kan inte markera fuzzy. Filerna är därför uttryckligen utkast och ska inte importeras innan betydelsegranskningen är klar.
