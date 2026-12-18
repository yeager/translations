# Keycloak Weblate — livekontroll 2026-12-18

Kontrollerade alla nio svenska komponenter mot Weblate API efter den fullständiga granskningen 2026-12-16. Liveinventeringen omfattar 5 730 enheter: 5 730 översatta, 0 tomma och 0 fuzzy. Admin UI har 10 återstående Weblate-kontroller; de är samma tekniska namn och undantag som dokumenterades i den föregående granskningen.

En ändrad fuzzy-post i `admin-ui` var ofullständig och utelämnade information om tokenutfärdande auktoriseringsflöden och federerad klientautentisering. Den översattes fullständigt, sparades via Weblate API och lästes tillbaka. Se `fuzzy-fix-write-readback.json`.

QA på den rättade texten: `l10n-lint` utan fynd, `svlang skrivregler` utan fynd, `svlang svengelska` utan fynd, `msgfmt --check` utan fel. Hunspell flaggade endast JWT som identifierare. Termbanken gav ingen direkt källtextträff för auktoriseringsbeviljanden; `identitetsleverantör`, `token` och `klientautentisering` kontrollerades mot den befintliga Keycloak-terminologin. Projektets tidigare Keycloak-TMX gav ingen träff på hela källtexten; TM-filerna lämnades orörda.

`live-inventory.json` sparar aktuell status per komponent. `fuzzy-fix.po` och `fuzzy-fix-targets.txt` innehåller QA-underlag.
