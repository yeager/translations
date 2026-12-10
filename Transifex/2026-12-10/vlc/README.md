# VLC för iOS: svenska nya strängar

- Transifex-projekt: `o:yaron:p:vlc-trans`; resurs: `ios`.
- Radgranskade och uppladdade 13 nya, tidigare tomma poster. Alla 13 verifierades med exakt API-readback.
- Marknadsföringstext, bekräftelser för radering, SMBv1-varning och skadad mediebibliotekstext granskades i sammanhang. Radbrytningar och liststruktur bevarades.
- Efter uppdateringen omfattar projektet 15585 strängar i 18 resurser: 15585 översatta, 0 tomma. Reviewer-granskade strängar enligt Transifex: 3194.
- Exakt TM-sökning gav inga träffar. Granskade segment har lagts till i projektets TMX och gemensam Transifex-TMX.

## QA

- `l10n-lint`: 13 poster, 0 fel, 0 varningar.
- `svlang`: naturlighet 10/10 på rubrik-/radsegmenterade butikstexter; frekvensvarningar gäller varumärken och formatnamn.
- `svlang skrivregler`: inga problem.
- `svlang svengelska`: inga träffar.
- Hunspell flaggade endast produktnamn, filformat och protokoll.
- `msgfmt --check --check-format`: godkänd.
