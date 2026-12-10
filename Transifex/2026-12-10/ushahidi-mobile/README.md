# Ushahidi Mobile — svensk radgranskning

Granskningen omfattar båda svenska resurserna i projektet: 154 API-rader, 77 unika källsträngar som förekommer i båda resurserna. Samtliga 154 aktuella API-rader är avstämda mot Transifex och den tidigare radgranskade TMX-filen. Inga strängar saknas.

Den tidigare TMX-granskningen innehöll alla 154 poster som `reviewed-and-read-back` från 2026-12-07. Fyra anglicismer (`offline`) ersattes i två strängar, i båda resurskopiorna. Dessutom togs en onödig punkt bort från statussträngen `Task completed`. Alla sex API-skrivningar lästes tillbaka. Samma sex poster uppdaterades i `sv-transifex-reviewed.tmx`; de övriga 148 raderna återanvänder den tidigare verifierade granskningen.

Platshållare och HTML-taggar kontrollerades för alla rader: inga avvikelser. `msgfmt --check` passerade. `svlang` rapporterade inga anglicismer eller skrivregelfel. `l10n-lint` rapporterade 0 fel och 18 varningar, alla för avsiktlig svensk slutinterpunktion på fullständiga meningar eller små bokstäver i fristående delar av den sammansatta samtyckestexten. Detaljer finns i `l10n-lint-triage.json`.

Hunspell flaggade en korrekt svensk sammansättning, `aktivitetsvyn`. Den lokala `hunspell-sv`-ordlistan kompletterades med `aktivitetsvy` och `aktivitetsvyn`, med projektsträngen som belägg. Övriga okända träffar är varumärkesnamn, HTML-taggar, platshållare eller den tekniska funktionsbeteckningen Do Not Track. Ordlistans ändring sparas till `yeager/hunspell-sv` på `main`; ingen release skapades.

Transifex-kontot har översättarroll, så serverns granskningsflaggor står kvar på 0. Radgranskningen och API-återläsningarna finns i `review.json` och `readback.json`.
