# GitLab Crowdin, svensk QA-kontroll

Kontrollerad 2026-12-19 via Crowdins gränssnitt efter att API-nyckeln för `api.crowdin.com` inte gick att använda från Secret Service. Den autentiserade Secret Service-nyckeln svarade 401 för GitLab-projektet. Ingen API-token användes efter den säkerhetsincident som noterades i statusrapporten.

## Komponenter och status

- Projekt `gitlab-ee`, id 288872; språk `sv-SE`.
- `gitlab.pot` (`fileId=16`, `/master/locale/gitlab.pot`): 37 887/37 887 strängar översatta; QA 37 460 godkända, 427 underkända vid start.
- `test.docx` (`fileId=61`): 1/1 sträng översatt; QA godkänd.
- Projektet hade en branch och inget arbetsflöde kopplat. Språksidan visade 100 % översatt, 0 % godkänt.
- Senaste officiella GitLab-release som kontrollerades: 19.7.0 (2026-12-17).

## Ändring och kontroll

Sträng 511692 saknade avslutande blanksteg i svenska måltexten trots att källan slutar med ett. Blanksteget lades till via Crowdin-redigeraren. Efter sparning visade redigeraren `No unsaved translations`; QA-filtervyn visade inte längre sträng 511692 bland mellanslagsavvikelserna.

Efter rättningen visade filtret `Spaces mismatch` 25 poster. Många var falska positiva: GitLab-källor visas som `Kontext| sträng`, där blanksteget efter `|` hör till själva strängen, men QA-kontrollen verkar jämföra hela kontextprefixet. De posterna ändrades inte utan källfilsexport och verifiering av strängvärden.

QA-vyn `All` visade initialt 427 poster, huvudsakligen med meddelandet `Entered translation duplicates the existing one`. Dubbletter är inte i sig översättningsfel och ändrades inte automatiskt. Ingen total efter-QA-räkning hämtades.

## Begränsningar och nästa steg

Crowdin PAT för standard-API:t råkade visas i verktygsutdata och ska återkallas/roteras innan fler API-anrop. Den nya tokenen ska sparas i Secret Service med projektåtkomst. En nedladdning av språkpaketet startades en gång via gränssnittet; ingen ny fil syntes i `~/Hämtningar` vid kontrollen. Försök inte hämta helfilen igen samma dag. Ingen fullständig lokal filgranskning gjordes i denna kontroll.
