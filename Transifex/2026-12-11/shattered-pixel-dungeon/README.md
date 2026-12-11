# Shattered Pixel Dungeon – svensk l10n

Datum: 2026-12-11
Källa: upstream v4.0.3 (GitHub release 25 november 2026)
Transifex-projekt: `o:shattered-pixel:p:shattered-pixel-dungeon`

## Resultat

Granskade och kompletterade 44 tidigare tomma strängar i `actors.properties`, `items.properties` och `windows.properties`. Alla 44 skickades till Transifex, markerades granskade via granskarrollen och lästes tillbaka med exakt måltext och `reviewed: true`.

Efter inskick: 5 121 av 5 121 strängar översatta, 0 tomma. 957 granskade och 4 164 befintliga översatta strängar kvar som ogranskade.

## QA

- Källtext verifierad mot upstream v4.0.3 och dess svenska resource-filer.
- Alla 44 poster kontrollerade för oförändrade formatplatshållare och escaped radbrytningar.
- `msgfmt --check`: godkänd.
- `l10n-lint`: 0 fel och 0 varningar.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang svengelska`: flaggar endast `backup.dat`-filnamnet i de strängar som beskriver just den filen; det tekniska filnamnet är avsiktligt oförändrat.
- Hunspell-ord som spelnamn, dvärg-/gnoll-termer och produktiva sammansättningar granskades manuellt.

## Filer

`live-rows.json`, `resources.json` och `stats.json` är snapshots från före inskick. `stats-after.json` och det uppdaterade `live-rows.json` visar läget efteråt. `proposal.json`, `sv-proposal.po` och `sv-reviewed.sv.po` innehåller de nya strängarna. `pre-upload-readback.json` och `readback.json` dokumenterar API-kontrollerna. TMX-kopian innehåller käll- och målsegmenten.
