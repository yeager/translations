# Evolution gnome-51 — Hunspell-SV, granskade rader 80–159

Kontrollerat med `hunspell -d sv_SE -l` på de 74 måltexter som ändrades i batchen. De 24 unika flaggade tokenen kontrollerades i sitt sammanhang; inga förslag applicerades automatiskt.

## Namn, tidsformat och tekniska identifierare

- `Bains-linjen`, `Bains-linjens`: Marcus Bains-linjens namn.
- `HHMM`, `time_t`, `UID`: tidsformat eller tekniska typer/identifierare.
- `day-end-hour`, `day-end-minute`, `day-start-hour`, `day-start-minute`, `day-second-zones`, `timezone`: GSettings-nycklar som bevaras exakt.
- `minutes`, `hours`, `days`: bokstavliga enhetsvärden i en enum; texten förklarar samtidigt deras svenska betydelser.
- `-1`: särskilt värde i inställningen.

## Korrekt svenska sammansättningar och böjningar

`24-timmarsformatet`, `dagsvy`, `dagsvyn`, `kalendervyn`, `uppgiftsvyn`, `Memon`, `memon` och `memolistan` är godtagna termer eller sammansättningar i Evolution. `Memon` följer modulens etablerade namn på vyn och listtypen.
