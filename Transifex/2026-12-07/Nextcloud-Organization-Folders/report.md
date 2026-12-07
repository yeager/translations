# Nextcloud Organization Folders: svensk radgranskning

Granskade samtliga 277 svenska rader mot aktuell källtext, översättning och UI-sammanhang. Kompletterade fyra tomma rader och förbättrade eller rättade totalt 72 översättningar. Samtliga 277 rader lästes tillbaka från Transifex efter ändringarna.

Termen för rollen *manager* är konsekvent översatt med **ansvarig** eller sammansättningar som **mappansvarig** och **kalenderansvarig**. Variabler och HTML-taggar kontrollerades.

Kontroller: `msgfmt --check --check-format` godkänd; `l10n-lint` 0 fel och 0 varningar (en informationsnotis gäller en naturlig omflyttning av variabeln `{organizationProvider}`); svlang skrivregler utan fel; svengelska utan anglicismer. Hunspell markerade endast kod, produkt-/variabelnamn och andra tekniska termer.

TMX uppdaterad med granskningens aktuella måltexter och publicerad till `yeager/swedish-tm` main med innehållsverifiering.
