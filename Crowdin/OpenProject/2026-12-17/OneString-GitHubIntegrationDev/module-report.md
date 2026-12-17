# Modulrapport

### OpenProject – `/dev/github_integration/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: OpenProject v18.0.2 (2026-12-09), kontrollerad mot GitHub Releases. Fil 7749 var aktiv utan arbetsflöde.
- Före: 33/34 fraser, 198/200 ord; efter: 34/34 fraser och 200/200 ord (100 %).
- 1 ny sträng (`GitHub identifier`), 7 rättade sträng-ID:n och 9 former totalt. 4 dolda duplicate-strängar granskades mot sina masterposter men ändrades inte.
- Alla 9 former skickades upp via API med `addToTm: false`; både direktläsning och aktiv språklista matchade. Hela filens 34 synliga strängar och 39 former lästes tillbaka; 0 avvikelser från granskad fil.
- Projektstatus: 11102/12261 → 11103/12261 fraser, 1159 → 1158 saknade, ofärdiga filer 37 → 36 av 144.
- QA före uppladdning markerade bara stavnings-/versalförslag för `GitHub-ID`, `Kodförråd`, `GitHub-användarnamn`, `pull-begäran`, API-/produktnamn och den exakta protokollheadern. Efteråt: 16 godkända/18 flaggade; de kvarvarande 18 inkluderar befintliga dubblett- och stavningsflaggor. Alla undantag dokumenteras i `spelling-exceptions.md`.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar; en informationsnotis för tekniska värdet `256`), svlang (10/10, 0 skrivregelfel), Hunspell med dokumenterade undantag, TBX (8 termer/0 missar), samt struktur, platshållare, pluraler, markup, länkar, URL:er, acceleratorer och radbrytningar passerade. TM-kandidater granskades manuellt; ingen accepterades automatiskt.
- Komplett aktuell svensk fil återlästes från API och jämfördes. Crowdin native filhämtning hade tidigare gett HTTP 403; komplett officiell engelsk fil är sparad från OpenProject dev-commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`, svensk katalog från paginerade API-poster.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-GitHubIntegrationDev/`.
