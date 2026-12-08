# Gufw – svensk L10n-granskning

Datum: 2026-12-08
Katalog: `po/sv.po` i `yeager/gufw` (standardgren `master`).

## Resultat

- 990 aktiva meddelanden; 0 fuzzy och 0 tomma översättningar. 36 tidigare tomma poster kompletterades. Föråldrade poster lämnades orörda.
- `msgcmp` mot aktuell `po/gufw.pot`: inga avvikelser. `msgfmt --check`: 990 översatta meddelanden.
- `l10n-lint`: 0 fel. Två varningar gäller oförändrade speltitlar (`Majesty: The Fantasy Kingdom Sim` och `Savage: The Battle for Newerth/Savage XR`).
- `svlang` flaggade `www` i en URL som stavningskandidat och orden Task/Streamer i egennamnen Task Force Dagger och Vibe Streamer. Övriga nya/ändrade formuleringar granskades.
- Hunspell-kandidaterna sparas som underlag; ändrade översättningar kontrollerades särskilt för produktnamn, protokoll och portnummer.

## Ändringar

- Kompletterade felmeddelanden, profilinställningar och tjänstebeskrivningar.
- Rättade en felkopplad NFS-översättning (`NFS (Chris Lowth)` pekade på Return to Castle Wolfenstein), portfel (`4000:40003` och `8080/tcp` i stället för `8008/tcp`) och termen `Tech 2`.
- Översatte protokollnamn för nätverkstid, DNS, DAAP, SSDP och STUN; rättade service- och produktnamn samt kategorinyckelns semikolon.
- Uppdaterade revisionsdatum, språkmetadata och översättaruppgift i PO-huvudet. Rensade även felaktig malltext i kommentaren och rapportlänken.

`sv-before-review.po` är grenens fil före granskningen; `sv-before-branch.po` är filen på `master` före grenen. `sv.po` är den granskade filen.
