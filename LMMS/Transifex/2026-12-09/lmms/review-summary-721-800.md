# LMMS Transifex – rad 721–800

Rad 721–800 i resursen `o:lmms:p:lmms:r:lmms` har radgranskats manuellt med kontext från Monstro-syntens källkod. Samtliga 80 rader är genomgångna; 51 översättningar rättades och skickades till Transifex API med konfliktkontroll. Varje ändring lästes tillbaka och verifierades.

Granskningen rättade bland annat LFO-period (källkoden anger millisekunder per cykel), enveloppens ADSR-steg och fördröjning före attack, oscillatorernas modulation och synkronisering samt vågformsnamn. `Moog` behålls som varumärke.

QA: `msgfmt --check` lyckades. `l10n-lint` rapporterade 0 fel och 0 varningar. svlang rapporterade inga stilregelbrott eller anglicismer. Hunspell-sv uppdaterades med `envelop`, ADSR- och kurvtermer, LFO, Moog och vågformssammansättningen. Kontroll mot den uppdaterade ordboken godkände samtliga dessa ord; endast förkortningarna `Osc.`/`osc.` återstår som lexikonmarkeringar. Transifex-kontot kan spara översättningar men saknar granskarbehörighet, så granskad-status kan inte sättas via API.
