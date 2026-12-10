# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn har radgranskats mot aktuell källa: 48 av 48 strängar. 21 översättningar rättades eller lades till och samtliga 48 måltexter verifierades genom Transifex API-readback.

Kontroller: `msgfmt --check` godkänd, `l10n-lint` utan fel eller varningar, `svlang skrivregler` utan fel och `svlang svengelska` utan träffar. Hunspell flaggade endast källmarkup, identifierare och tekniska egennamn.

`administration-menu.sv.po` innehåller den granskade resursen. `administration-menu-review.json` dokumenterar varje källrad, granskat mål, tidigare mål och API-verifiering. `live.json` och `resources.json` är API-snapshots. Övriga resurser i projektet återstår att granska.
