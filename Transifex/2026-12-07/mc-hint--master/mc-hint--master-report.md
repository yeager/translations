# Midnight Commander mc.hint – svensk radgranskning

- Radgranskade samtliga 44 strängar. Förbättrade 40 svenska mål och sparade dem i Transifex.
- Läste tillbaka alla 44 rader via API. L10n-lint: 0 fel och 0 varningar. `msgfmt --check` och svlangs skrivregler passerade.
- Svengelska-kontrollen passerade när URL:er undantogs; den enda träffen i råtexten var ordet `issues` i den oförändrade GitHub-adressen.
- Hunspell flaggade 22 tekniska egennamn, tangentbeteckningar och sammansättningar; de finns dokumenterade i QA-underlaget.
- Transifex-flaggorna för granskning kan inte ändras med kontots behörighet.
