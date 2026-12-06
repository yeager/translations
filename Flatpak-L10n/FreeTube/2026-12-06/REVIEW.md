# FreeTube: svensk l10n-granskning

Datum: 2026-12-06  
Projekt: [FreeTube](https://github.com/FreeTubeApp/FreeTube)  
Översättningsfil: `static/locales/sv.yaml`  
Officiell inskickningsväg: [Hosted Weblate](https://hosted.weblate.org/projects/free-tube/)

## Granskning

Hela svenska YAML-filen och engelska källfilen hämtades före redigering. Engelskan innehåller 1024 bladnycklar; alla har svensk motsvarighet. Den svenska filen har dessutom 7 extra nycklar som saknas i aktuell engelska; de har lämnats kvar. Granskningen identifierade och korrigerade 14 interpunktions- och UI-längdproblem. Alla andra aktiva strängar kontrollerades mot källan; engelska-identiska poster är produktnamn, protokoll, korta UI-termer eller formatnamn.

Den personliga svenska TM:n gav 33 exakta matchningar. Terminologi kontrollerades mot `swedish-foss-terminology`; `prenumeration`, `spellista`, `video`, `genväg` och `proxy` används konsekvent. Obsolete/extra YAML-poster har inte raderats.

## Kontroller

- `l10n-lint` över 1 022 par: 0 fel. De 29 kvarvarande varningarna gäller upprepade identiska källsträngar med olika YAML-kontext; samtliga interpunktions- och längdvarningar åtgärdades.
- `svlang skrivregler`: 0 fynd.
- Hunspell-SV 2026.12.5: okända ord kontrollerades; de är produktnamn, protokoll, identifierare, bildkvalitetsvärden eller avsiktliga tekniska sammansättningar.
- Nyckeltäckning: 0 saknade engelska nycklar.

## Inskickningsstatus

Ändringarna är inte uppladdade. Projektet hänvisar översättare till Hosted Weblate; dess API svarar för närvarande med rate limit och den tillgängliga webbläsarsessionen är utloggad. GitHub-PR-historiken kontrollerades och ingen svensk PR från den här arbetsomgången fanns. Se `status.json`.
