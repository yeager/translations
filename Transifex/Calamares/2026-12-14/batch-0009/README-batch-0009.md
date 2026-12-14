# Calamares — huvudresursen, batch 9

Radgranskade 50 nya sträng-ID:n; totalt 450 av 882 i huvudresursen är nu genomgångna. Tjugofyra målsträngar korrigerades och alla 50 återlästes från Transifex.

Korrigeringarna gäller skrivbordsmiljöer och inloggningshanterare, OEM-omgångsidentifierare, licens-/regionterminologi och lösenordskriterier. Alla fem pluraliserade lösenordssträngar granskades i singular- och pluralform. Samtliga former skickades och återlästes via API. Batch 2 har också kompletterats retroaktivt med verifierade en-/pluralformer i PO-arkivet; dess liveöversättningar behövde inte ändras.

Kontroller: l10n-lint 0 fel/0 varningar (informationsnotiser för längdförhållande och förväntade skillnader mellan pluralformer); svlang anglicismer 0 och skrivregler 0; svlang naturalness 10/10 för den långa måltexten; msgfmt 50 översatta meddelanden. 23 exakta termbanksträffar granskades i sammanhang. Hunspell flaggade Calamares och kodmarkörer; inga ord lades till i ordlistan.

Transifex-rollen är översättare. Reviewer-flaggan kan inte sättas med den behörigheten.
