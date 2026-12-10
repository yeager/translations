# Deepin Scan Assistant: svensk radgranskning

Datum: 2026-12-10. Källa: live Transifex API och projektets källkontext.

Alla 169 aktuella rader i båda resurserna granskades manuellt: 166 i `scan-assistantts` och 3 i `desktopts`. Alla var översatta. Ingen tidigare radgranskning upprepades i onödan: samtliga 169 ID:n fanns redan i TMX från 7 december. De befintliga posterna uppdaterades efter denna granskning i stället för att dupliceras.

12 befintliga översättningar rättades via API och varje skrivning lästes tillbaka. Ändringarna omfattar filmarkering, tids-/sökvägsetiketter, skannerlägen och två produktbeskrivningar vars slutinterpunktion skulle följa källan. Fullständig före/efter-lista finns i `api-corrections-readback.json`; hela radgranskningen finns i `review.json`.

Granskningsverktyg användes: `l10n-lint`, `svlang`, `hunspell-sv`, `swedish-foss-terminology` och `swedish-tm`. PO-formatet passerade `msgfmt --check`. `l10n-lint` gav 0 fel och 1 varning; den svenska feltextens två meningar får korrekt punkt i stället för källans engelska kommaskarv. Övriga informationsfynd gäller pluralparenteser och svenska citattecken. `svlang` gav 10/10 i naturlighet och 0 skrivregelfynd. Hunspell flaggade endast filformatförkortningen TXT. `flatbäddens` verifierades som korrekt böjningsform med svensk skannerterminologi och lades till i `hunspell-sv`; verktyget har ingen ny release.

Den svenska TMX-filen på `yeager/swedish-tm` `main` uppdaterades direkt med alla 169 senaste granskade enheter och verifierades mot Transifex. GitHub-kvitto finns i `github-tmx-receipt.json`. Granskningsunderlaget ligger i `yeager/translations` `main`.

Transifex-kontot har översättarroll, så granskningsflaggorna förblir 0. Denna begränsning påverkar inte att översättningarna sparades och lästes tillbaka via API.
