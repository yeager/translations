# Discourse Core latest: granskning av fem befintliga TM-förslag

De fem nya strängar som redan hade maskinellt TM-förslag hämtades på nytt från Crowdin API med aktuell källtext, kontext och måltext. Förslagen granskades manuellt och behölls eftersom de är korrekta i respektive UI-sammanhang:

- `279384` `Category` → `Kategori` (fältetikett och tabellrubrik).
- `279410` `Not set` → `Inte inställd` (tomt värde; överensstämmer med befintlig Discourse-användning).
- `279414` `Save` → `Spara` (knapp).
- `279426` `profile` → `profil` (substantiv i frågemall).
- `279432` `Flag` → `Flagga` (imperativ knapp/åtgärd).

Crowdin markerade posterna som TM-förslag, inte mänskligt godkända. QA gav inga flaggor för dessa fem. Inga dubblettförslag skickades upp. API-underlaget finns i `batch-014-existing-suggestions-live-review.json`.
