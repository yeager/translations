# 0 A.D. – svensk l10n-status

Datum: 2026-12-11
Transifex-projekt: `o:wildfire-games:p:0ad`

## Resultat

Den tidigare statuskontrollen från samma dag var inaktuell. En ny API-kontroll hittade 48 tomma strängar i `public-templates-other`. Samtliga 48 beskrevs, kvalitetssäkrades, skickades till Transifex, lästes tillbaka och markerades granskade via granskarrollen.

Efter uppdateringen visar hela projektet 7 486 av 7 486 strängar översatta och granskade, 0 tomma.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint --terminology`: inga problem.
- `svlang svengelska`: inga träffar.
- `svlang skrivregler`: inga skrivregelfel.
- Bevarade den källtextinterna radbrytningen i den enda sträng som innehöll en sådan.
- Granskade forntida grekiska, egyptiska, kushitiska och romerska referenser; TMX-sökningen gav inga exakta källträffar för dessa poster.

## Filer

`public-templates-other.json`, `public-templates-proposal.json`, `public-templates-review.sv.po`, `public-templates-readback.json`, `stats-after.json`, QA-utdata, uppladdningsskript och `public-templates-reviewed-20261211.tmx` bevarar underlaget.
