# Euro-Office – svensk Weblate-granskning

21747 rader i hämtningen. 6012 ändringar verifierade via Weblate API.
Kvar enligt hämtningen och verifierade ändringar: 10 tomma och 0 osäkra rader. 10 skrivskyddade rader.

Varje komprimerad komponentfil innehåller en JSON-rad per sträng med källa, tidigare och verifierad måltext, status och kontrollresultat. Kontrollerna kördes på måltexterna efter verifierade ändringar. Ordlisteträffar och terminologiförslag är vägledning och kan innehålla falska positiva träffar. Fältet review anger om raden ingick i en särskilt granskad ändringsomgång eller endast fick automatiska kontroller. Ett verifierat API-svar bekräftar lagrad text och status, inte språklig expertgranskning av varje oförändrad rad.

Verktygen var svlang (språkkontroll och regler), l10n-lint, hunspell-sv (sv_SE), swedish-tm (exakta träffar i svenska minnen) och swedish-foss-terminology. Ändringsloggen finns i changes.jsonl.gz. Skrivskyddade eller ändrade rader kan kräva åtgärd i källprojektet. Ingen API-nyckel ingår.
