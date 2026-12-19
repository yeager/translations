# OpenProject — `/release/repositories/config/locales/en.yml`

Kontrollerad 2026-12-19 via Crowdin API. Projekt 36223; komponent 21665, branch `release` (8225). Projektet är öppet. Komponenten är aktiv och har inget separat arbetsflöde. Senaste release verifierad på [OpenProjects officiella releasesida](https://github.com/opf/openproject/releases/latest): **18.0.2**, publicerad 9 december 2026.

## Resultat

- Före: 0/2 synliga strängar och 0/19 ord. Fyra befintliga dolda översättningar lämnades orörda.
- Efter: 2/2 strängar och 19/19 ord (100 %).
- Nya strängar: 2. Rättade tidigare översättningar: 0.
- `Webhook user` → `Användare i GitLab`.
- `**Referenced in Snippet:** …` → `**Hänvisning i kodsnutt:** … med nummer %{snippet_number} i arkivet …`.
- Två första formuleringar gav felaktiga stavnings-/parentesflaggor. De ersattes innan färdigställandet. Slutversionerna gav inga QA-problem.
- Crowdin-projektet visar efteråt 6/6 passerade QA-kontroller, 0 misslyckade och 0 ofullständiga. Projektet har 11 154/12 313 strängar och 68 886/78 415 ord översatta; aktiva ofärdiga filer 31, saknade strängar 1 159.

## Källa och sammanhang

Crowdins källfilsendpoint gav HTTP 403. Den fullständiga engelska filen hämtades en gång från officiella taggen `v18.0.2` och sparades lokalt. De två synliga API-strängarna verifierades mot sina nycklar i filen och den officiella Ruby-koden. Källkoden beskriver webhook-användaren som den OpenProject-användare vars API-nyckel autentiserar webhookanrop. Därför återges fältet som `Användare i GitLab` i sin GitLab-inställningskontext.

`Snippet` står i GitLab-sammanhang för kodsnuttfunktionen. `work package` återges som `arbetspaket`. `repository` återges som `arkiv`, i linje med OpenProjects etablerade arkivterminologi. Översättningen bevarar alla åtta `%{...}`-platshållare, länkar, fetmarkering, kolon och radbrytning.

Den kompletta svenska YAML-exporten hämtades endast en gång idag (10 207 byte). Av 124 API-källrader var 2 synliga och 122 dolda dubletter; dolda strängar ändrades inte. Tretton engelska reservvärden i den lokala exporten hade YAML-foldning som avvek i blanksteg från källraderna. Endast dessa lokala serialiseringar normaliserades i den granskade fullfilen, så fullfilens logiska värden återger källan exakt. Ingen oöversatt reservtext skickades upp.

## Validering

- Crowdin QA: båda nya strängarna passerade; efter färdigställandet 6/6 passerade, 0 misslyckade.
- `l10n-lint` utan `--gtk`: delta 0 fel/0 varningar; full PO 0 fel/19 varningar (ordagranna engelska reservvärden i dolda/inte redigerbara rader); terminologikontroll 0 fel/0 varningar.
- `msgfmt --check --check-format`: delta och full PO godkända.
- Hunspell `sv_SE`: endast `GitLab` flaggades, dokumenterat produktnamn. Inga Crowdin-stavningsflaggor finns kvar.
- `svlang`: 10/10 för båda strängarna; inga skrivproblem eller anglicismer.
- TBX: 4 projekttermer kontrollerade, 0 termmissar. Den globala Swedish FOSS TBX/CSV-exporten validerades också: 325 973 CSV/JSON-termer och 325 971 TBX-termer.
- Egna jämförelser: platshållare, Markdown-länkar, fetmarkering och radbrytning är oförändrade. De fyra tidigare API-översättningarna är identiska före/efter. De sex målraderna matchar den granskade fullfilen exakt; oöversatta reservvärden matchar engelska källan.

## Artefakter och status

Källfil, full svensk originalexport, API-rader före/efter, granskad YAML och PO, delta, diff, TBX/glossary, QA-, stavnings-, terminologi-, struktur-, release- och uppladdningskvitton ligger här.

Komponentstatus gick från 0/2 till 2/2 strängar och från 0/19 till 19/19 ord. Projektet gick från 11 152/12 313 till 11 154/12 313 strängar och från 68 867/78 415 till 68 886/78 415 ord; aktiva ofärdiga filer minskade 32 → 31 och saknade strängar 1 161 → 1 159. De två nya strängarna väntar på projektgodkännande.
