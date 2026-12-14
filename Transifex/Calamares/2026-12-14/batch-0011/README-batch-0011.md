# Calamares — huvudresursen, batch 11

Radgranskade 50 nya sträng-ID:n; totalt 550 av 882 i huvudresursen är nu genomgångna. Tretton målsträngar korrigerades och alla 50 återlästes från Transifex.

Korrigeringarna gäller lösenordsformulär, EFI-/uppstartsetiketter, filsystemsetiketter, volymgrupper och partitioneringsmeddelanden. Samma svensk term för uppstart och inaktivering används som i tidigare Calamares-rader. Texten för utökade partitioner anger tydligt att en primär partition behöver tas bort först.

Kontroller: l10n-lint 0 fel/0 varningar (två informationsnotiser om längdförhållande och mnemonic); svlang anglicismer 0 och skrivregler 0; svlang naturalness 10/10 för den långa måltexten; msgfmt 50 översatta meddelanden. 38 exakta termbanksträffar granskades i kontext. Hunspell flaggade Active Directory, EFI-systempartition och kortkommandofragment; inga ord lades till i ordlistan.

Transifex-rollen är översättare. Reviewer-flaggan kan inte sättas med den behörigheten.
