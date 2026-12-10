# 0 A.D.-webbplatsen: radgranskning 2026-12-10

Projekt: `o:wildfire-games:p:play0ad-website`.
Resurser: `page-about-organization` och `page-media-unit-concepts`.

## Resultat

- Granskade och sparade 44 saknade svenska målsträngar: 43 på organisationssidan och 1 rubrik på sidan med enhetskoncept.
- Återanvände tidigare granskade 0 A.D.-termer och befintliga översättningar, bland annat `Enhetskoncept`, `Administrativ ledare`, `Grafik` och `Ljudkonstnär`. Organisationssidan har sedan den förra granskningen delats upp i fler, kortare strängar; därför granskades de nya raderna mot den tidigare texten och spelets terminologi.
- Bevarade personnamn, profil-URL:er, produktnamn och källans tekniska namn.
- Färsk Transifex-statistik efter skrivning: organisationssidan 44/44 översatta (0 tomma); enhetskoncept 1/1 översatt (0 tomma). API-återläsningen matchade alla 44 uppdaterade målsträngar.
- Transifex markerar inte de 44 uppdaterade strängarna som granskade. Granskarstatusen lämnades orörd.

## Verktyg och kontroller

- `l10n-lint`: 44 poster, 0 fel och 0 varningar.
- `svlang skrivregler`: inga skrivregelvarningar. `svlang check` flaggade endast namn/tekniska termer (`Wildfire`, `A.D.`, `SpiderMonkey`, `pathfinder`) och en längdsignal när många separata radetiketter lästes som en sammanhängande text. Termerna kontrollerades manuellt mot tidigare 0 A.D.-översättningar.
- `hunspell-sv` huvud- och utökat lexikon: kvarvarande utslag är `Wildfire`, `A.D.`, `SpiderMonkey`, `pathfinder` och `CI`, alltså namn eller etablerad förkortning; ingen svensk målterm flaggades.
- `swedish-foss-terminology`: bekräftar bland annat `Renderer` → `Renderare` med konfidens 1,0 och `Organization` → `Organisation` med konfidens 0,985.
- `swedish-tm`: ingen exakt TMX-träff för de nya segmenterade källraderna. Tidigare granskade 0 A.D.-webbplatssträngar i backupen användes som projektspecifikt minne.

## Källproblem

Källrad 39 innehåller `[Stan`](…`)` med en extra grav accent i länketiketten. Den oförändrade källsträngen har bevarats i översättningen och felet registrerats i `reviewed.json` för rapportering.

`msgfmt` är inte tillämpligt på dessa GitHub Markdown-resurser.
