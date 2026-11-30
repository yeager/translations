# Jitsi – granskning 2026-11-29

- Samtliga 11 aktuella fraser radgranskades. Nio saknade översättningar tillkom, en maskinellt föreslagen `skrivbord` rättades till `dator` och den korrekta `mobil` behölls.
- `msgfmt --check --check-format`: godkänd. `l10n-lint` (svensk terminologi): inga fel eller varningar. `svlang skrivregler` och `svlang svengelska`: inga fynd.
- Hunspell-sv flaggar endast produktnamnen `Discourse`, `Jitsi` och sammansättningen `Jitsi-rums-ID`/`Jitsi-integration`. Crowdin QA 8/11 passerade; tre återstående stavningsflaggor gäller produktnamn och etablerad produktfunktion.
- Alla tio uppladdade texter återlästes exakt; `mobil` kontrollerades separat och behölls. Översättningsgrad 100 %, godkännandegrad 0 % oförändrad.
- Källans parenteser och avslutande skiljetecken bevarades; produktnamnen Discourse/Jitsi ändrades inte. Dialoggruppens etiketter bildar det avsedda svenska uttrycket ”Visa mötet inbäddat på mobil/dator”.
