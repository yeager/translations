# OpenCloud Transifex: 2026-12-19

Granskade och skickade 34 nya/tomma svenska strängar via Transifex API i fem resurser: web-files (16), web-admin-settings (4), web-pkg (2), web-runtime (4) och iOS (8). Varje sträng verifierades med API-readback. Efteråt visar live-statistiken 0 oöversatta strängar i samtliga fem resurser.

Sju iOS-översättningar återanvändes från `sv-opencloud.tmx` efter kontroll av källkommentarer och iOS-kontext. De övriga 27 raderna översattes och granskades här. `Space` följer projektets etablerade term `arbetsyta`; end-to-end-kryptering följer projekt-TM:s `totalsträckskryptering`.

Kontroller: l10n-lint 0 fel/0 varningar, svlang skrivregler utan träffar, inga svengelska-träffar i översatta texter, `msgfmt --check --check-format` godkänd. Den exakta pluralformen för `%{spaceCount}` täcker singular och plural.

Projektets aktuella release är [OpenCloud Web v8.2.3](https://github.com/opencloud-eu/web/releases/tag/v8.2.3), publicerad 2026-11-17, inom 24-månadersgränsen.

TMX `sv-opencloud.tmx` uppdaterades med 27 nya enheter och sju readback-verifierade poster. Filen innehåller nu 3 371 unika TUID:n.
