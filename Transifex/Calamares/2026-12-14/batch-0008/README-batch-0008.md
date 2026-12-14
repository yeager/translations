# Calamares — huvudresursen, batch 8

Radgranskade 50 nya sträng-ID:n; totalt 400 av 882 i huvudresursen är nu genomgångna. Tjugoen måltexter korrigerades och alla 50 återlästes från Transifex.

Korrigeringarna gäller fil- och konfigurationssökvägar, licensvillkor, LUKS-nyckelfiler, ortens språk-/region-/tidszonsinställningar och paketkategorier. *Plugin* återges som *insticksmodul*; *codec* som *kodek*. Licensvillkorstexterna är omformulerade till idiomatisk svenska utan att ändra villkoren.

Kontroller: l10n-lint 0 fel/0 varningar (en informationsnotis om mnemonic); svlang anglicismer 0 och skrivregler 0; svlang naturalness 10/10 för alla fyra måltexter över 100 tecken; msgfmt 50 översatta meddelanden. 31 exakta termbanksträffar granskades i kontext. Hunspell flaggade EULA/LUKS, program- och kodmarkörer samt delade sammansättningar; inga ord lades till i ordlistan.

Transifex-rollen är översättare. Reviewer-flaggan kan inte sättas med den behörigheten.
