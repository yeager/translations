# JASP Predictive Analytics – inbyggd R-kontroll

[PR 130](https://github.com/jasp-stats/jaspPredictiveAnalytics/pull/130)
kontrollerades vid revision 1c72757ae2d475dd37705d2d30ea76514b350069.

R 4.6.1 och testthat installerades i en lokal cache genom att hämta och
extrahera Ubuntu-paket. Inga systempaket installerades. Alla fem R-filer
parsades utan fel. Tre testfall med nio förväntningar passerade.

Testerna använder de tre oförändrade funktionerna från PR-källan.
Testharnessen omdirigerar enbart paketets namespace-uppslag till dessa
funktioner i en isolerad miljö. Full installation av JASP och hela
testsviten har inte genomförts.

För att upprepa på Ubuntu med motsvarande paketkällor och gh-åtkomst
kör setup-local-r.sh, sedan python3 fetch-source.py, bash parse-r.sh
och bash run.sh. Paketversionerna beror på tillgängliga paketkällor.
