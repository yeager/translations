# OctoPrint: svensk komplettering

- Transifex-projekt: `o:octoprint:p:octoprint`, resurs `messages`.
- Radgranskade och uppladdade 11 tidigare tomma poster. Alla 11 har exakt verifierad API-readback.
- Källans Python-placeholders och HTML-taggar bevarades; `plugin` återges som `insticksmodul`, medan `shell`-kodvärden och produktnamn lämnas oförändrade.
- Efter uppdateringen omfattar projektet 1982 strängar i 1 resurser: 1982 översatta, 0 tomma. Transifex visar 0 reviewer-granskade strängar i hela projektet; kontot kunde bara uppdatera översättningarna.
- Ingen exakt TM-träff fanns. Granskade käll-/målpar har lagts till i OctoPrint-TMX och gemensam Transifex-TMX.

## QA

- `l10n-lint`: 11 poster, 0 fel, 0 varningar.
- `svlang`: naturlighet 10/10; frekvensvarningar gäller OctoPrint-/plugin-namn.
- `svlang skrivregler`: inga problem.
- `svlang svengelska`: inga träffar.
- Hunspell: endast produktnamn flaggade.
- `msgfmt --check --check-format`: godkänd.
