# Peach – svenskt JSON-utkast

Underlaget bygger på sparade Weblate-exporter från 30 december och källkod vid 945ae9bbcc3f6fb3a98271d8ac22a6a347497041. Det innehåller 76 särskilt granskade singularrättningar samt 220 pluralpar från det lokala översättningsutkastet. Hela utkastet är inte manuellt godkänt. Nyare Weblate-ändringar kan saknas.

De fyra JSON-filerna är lokala kandidater. De har inte skickats till Weblate eller lagts in i projektets källkod. Exporten använder en nyckel per enhet medan i18next behöver _one och _other. Publiceringsvägen för pluralformerna behöver verifieras i projektets Weblate-konfiguration innan uppladdning. Singularrättningarna har separat skydd mot ändrade källor och mål.

Lokalt i18next-test verifierade 1 100 pluralval. Formatkontrollerna gav noll lintfel och 42 varningar, huvudsakligen skiljetecken. Stavnings-, svlang-, termbanks- och TM-resultaten bifogas för fortsatt bedömning.

Uppdatering 30 december. Ytterligare fem pluralpar i manage har språkgranskats. Den ursprungliga lint- och TM-rapporten avser föregående version. Se den separata granskningsrapporten för dessa ändringar.

Ytterligare sex utvecklingssträngar har nu översatts. JSON-utkastet innehåller därmed 78 granskade singularrättningar. Den äldre samlade lint- och TM-rapporten gäller föregående version. Se 2026-12-30-peach-untranslated-dev för de nya kontrollerna.

Två slutliga språkjusteringar finns i 2026-12-30-peach-final-grammar. Den köade manifestfilen har uppdaterats.
