# Calamares — huvudresursen, batch 6

Radgranskade 50 nya sträng-ID:n; totalt 300 av 882 i huvudresursen är nu genomgångna. API:t kan returnera strängarna i varierande ordning, därför dedupliceras batcherna med sträng-ID. Tjugåtta måltexter korrigerades och alla 50 återlästes från Transifex.

Korrigeringarna omfattar bland annat konsekvent *lösenfras*, filsystemetiketter, partitioneringsmeddelanden och skillnaden mellan installation och konfiguration. Placeholder-värdenas betydelse i partitionsöversikten kontrollerades mot `FillGlobalStorageJob.cpp` i Calamares-källkoden. 24 exakta termbanksträffar bedömdes i kontext; tveksamma förslag som *dummy C++-jobb* och *Misslyckades öppna* användes inte.

Kontroller: l10n-lint 0 fel/0 varningar (fyra informationsnotiser om mnemonic/markup-gränser); svlang anglicismer 0, skrivregler 0; svlang naturalness 10/10 för alla nio måltexter över 100 tecken; msgfmt 50 översatta meddelanden. Hunspell flaggade tekniska namn, HTML/Qt-markeringar och kortkommandofragment. Inga ord lades till i ordlistan.

Transifex-rollen är översättare. Reviewer-flaggan kan inte sättas med den behörigheten.
