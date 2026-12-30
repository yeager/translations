# Dawarich – verifiering av senaste svenska leveransen

Patchen utgår från 6473705a4a38d82a216b20874826ab489aa78990 och innehåller integritetsuppföljningen. Den applicerades i ett separat Git-index.

Ruby 3.3.8, Psych 5.1.2 och I18n 1.15.2 verifierade 4 886 strängar i 15 kataloger, 4 249 direkta uppslag och 316 pluraluppslag utan fel. Både engelska och svenska fungerade för den korrigerade interpolationsnyckeln.

Projektets JavaScript-interpolator kördes med Node 24.24.0. Samtliga 711 uppslag, inklusive 168 pluraluppslag, passerade.

Projektet anger Ruby 4.0.10. Full Rails- och webbläsarkörning har inte genomförts. Tidigare språkgranskningar och verktygsrapporter finns i integritetsleveransen.
