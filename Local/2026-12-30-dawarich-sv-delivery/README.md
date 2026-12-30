# Dawarich – svensk lokal leverans

swedish-localization.patch innehåller språkregistreringen i Rails och samtliga 15 svenska kataloger. Underlaget gäller revisionen i revision.txt på dev. Uppföljningarna för huvudkatalogen och geofencing ingår.

Patchen applicerades på en ren kopia av revisionen. Filerna jämfördes sedan med den granskade arbetskopian. check-integration.py verifierade 4 886 strängar, YAML-nycklar, interpolationsfält och markup utan avvikelser. Språkväljaren har metadata för Svenska och se.

## Granskning

build-qa.py genererar granskningsunderlaget från en arbetskopia med patchen applicerad. msgfmt, l10n-lint och svlangs konsistenskontroll passerade. Svlang och Hunspell gav även heuristiska språkförslag. Svenska TMX-minnen och FOSS-termbanken kontrollerades. Minnesträffarna är kandidater för kontextuell bedömning.

Kontrollerna styrker katalogstrukturen. Hela katalogen har inte fått en oberoende manuell språkgranskning. Rails och webbläsargränssnittet har inte körts. Ruby saknades i miljön. Ingen PR har skickats.

För kontroll av en applicerad arbetskopia, kör `python3 check-integration.py /sökväg/till/dawarich`.
