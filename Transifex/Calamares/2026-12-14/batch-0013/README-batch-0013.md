# Calamares — huvudresursen, batch 13

Radgranskade 50 nya sträng-ID:n; totalt 650 av 882 i huvudresursen är nu genomgångna. Tjugosju målsträngar korrigerades och alla 50 återlästes från Transifex via API.

Granskningen omfattade kontroll av systemkrav, volymgrupper, filsystems- och partitionsstorlekar, värdnamn och tangentbordskonfiguration. Korrigeringarna återställer exakt innebörd i systemkravsmeddelandena, förbättrar svenska felmeddelanden och gör enhetsformatet MiB tydligt. Variabler och HTML-taggar bevarades.

Kontroller: l10n-lint 0 fel/0 varningar; svlang anglicismer 0 och skrivregler 0; svlang naturalness 10/10 för längre texter; msgfmt 50 översatta meddelanden. Hunspell flaggade namn och tekniska förkortningar; inga ord lades till i ordlistan. Termbankens matchningar kontrollerades i kontext.

Transifex-rollen är översättare. Reviewer-flaggan kan inte sättas med den behörigheten.
