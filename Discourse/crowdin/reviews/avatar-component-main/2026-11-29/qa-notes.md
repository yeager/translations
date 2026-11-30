# Avatar Component – granskning 2026-11-29

- 7 av 7 aktuella strängar radgranskades och nyöversattes; 198 ord blev översatta. Inga tidigare översättningar fanns att rätta.
- `l10n-lint --language sv --terminology --glossary discourse-glossary.tsv --reference source.pot`: inga fel eller varningar.
- `svlang skrivregler` och `svlang svengelska`: inga fynd.
- `msgfmt --check --check-format`: godkänd.
- Hunspell (`sv_SE`) flaggar `px`, `F5`, `cmd`, `shift`, samt identifieraren `header_avatars_size` och källans ord `size`. Detta är enheter, tangentbordsgenvägar och tekniska identifierare som ska bevaras. Inga svenska ord flaggades.
- Crowdin QA flaggar sex strängar för ovanstående stavningsvärden; den sjunde passerar. Flaggorna är rimliga och inte språkfel.
- Formatkontroll bekräftar bevarad identifierare `header_avatars_size`, uttrycken `ctrl+F5` och `cmd+shift+R`, siffror/enheter och interpunktion.
- Alla 7 översättningar exakt återlästa via Crowdin API. Slutstatus 100% översatt, 0% godkänt; godkännandelistan oförändrad.
