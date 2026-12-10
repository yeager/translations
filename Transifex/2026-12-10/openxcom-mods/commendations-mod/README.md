# OpenXcom Mods — Commendations Mod, svensk radgranskning

- Transifex-resurs: `o:openxcom:p:openxcom-mods:r:commendations-mod`.
- Alla 183 strängar granskades rad för rad mot källtext, nyckel och befintlig svensk text.
- 91 distinkta svenska mål korrigerades och sparades; alla 183 lästes tillbaka från API:t.
- Källans makron bevarades exakt. Platsmarkörskontrollen hittade inga avvikelser.
- PO innehåller 183 översatta meddelanden. TMX innehåller 183 käll-/målpar och alla Transifex-ID:n.
- `svlang` hittade inga skrivregelfel eller anglicismer. `l10n-lint` rapporterade 0 fel och 37 varningar, samtliga om ledande eller avslutande blanksteg som fanns i källsträngarna och har normaliserats bort.
- Hunspell-sv markerade 84 termer. De är främst egennamn, citatnamn, XCOM-begrepp och svenska sammansättningar; de lades inte automatiskt till i ordlistan. Se `hunspell-context.json` och `hunspell-unknown.txt`.
- Termbanken bekräftade bland annat `Alien → Utomjording`, `Soldier → Soldat`, `Mission → Uppdrag` och `medal → medalj`. Swedish TM hade inga exakta källsträngsträffar i de 183 raderna.
- Transifex-granskningsflaggan kunde inte sättas: API:t svarade `403 permission_denied`. Översättningarna är sparade och API-verifierade; kontot saknar granskarbehörighet för flaggan.

Filerna `review-changes.json`, `readback.json`, `api-summary.json` och `final-audit.json` innehåller ändringar och verifieringsunderlag.
