# Veyon 4.11: svensk komplettering

- Transifex-projekt: `o:veyon-solutions:p:veyon`; aktuella resurser: `veyon_4_11` och `addons_4_11`.
- Radgranskade och uppladdade: 19 tidigare tomma poster. Alla 19 har verifierats med exakt API-readback.
- De tre `%n`-meddelandena är pluraliserade; både `one` (minut) och `other` (minuter) sparades. Qt-platshållare, CLI-syntax, registerexempel och källans blankrader bevarades.
- Efter uppdateringen omfattar projektet 6332 strängar i 9 resurser: 6332 översatta, 0 tomma. Transifex visar 0 reviewer-granskade strängar i projektet; den här insatsen ändrade endast översättningarna.
- Exakt TM-sökning gav inga befintliga träffar för dessa källtexter. TMX uppdaterad i både projektspecifik och gemensam Transifex-TM.

## QA

- `l10n-lint`: 19 poster, 0 fel, 0 varningar.
- `svlang skrivregler`: inga problem.
- `svlang svengelska`: inga träffar.
- `svlang check`: naturlighet 10/10; frekvensvarningar gäller tekniska namn, kommandosyntax och kodexempel.
- `msgfmt --check --check-format`: godkänd.
