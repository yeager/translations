# eopkg

Granskad färsk API-inventering: 1325 rader i två pass. Alla rader lästes mot engelsk källtext och svensk måltext. 533 unika strängar har korrigeringar bekräftade genom API-återläsning. 534 rader har sparade förslag men Transifex avvisar ändringar med HTTP 409 eftersom källsträngen är låst.

Det finns 412 tomma svenska målsträngar i den aktuella inventeringen; förslag för de låsta raderna finns i `locked-proposals.json`. Hunspell hittar två stavfel i låsta live-rader (`Namm`, `uppfylda`); föreslagna former (`Namn`, `uppfyllda`) är sparade men kan inte skickas in.

QA: svlang hittar inga anglicismer och inga skrivfel i förslagen. Upprepade blanksteg i CLI-hjälpens formaterade exempel behålls. Förråd används för repository enligt granskad svensk FOSS-terminologi.
