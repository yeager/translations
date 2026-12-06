# Django People: granskning av svenska

- Transifex-resurs: `core`, 256 svenska strängar.
- Alla 256 käll- och målsträngar har granskats rad för rad; 73 översättningar korrigerades.
- Alla översättningstexter sparades och verifierades genom full återläsning från Transifex API.
- 248 strängar jämfördes med exakt källtext i svensk Transifex-TM. Felaktiga TM-matchningar ersattes med granskad svenska.
- Alla 256 strängar har bevarade HTML-taggar och formatplatshållare.
- `svlang skrivregler`: godkänd. Naturlighetsprov av löptext: 10/10.
- `l10n-lint`: 0 fel; 10 varningar avser källtexternas interpunktion eller källidentiska etiketter.
- Hunspell flaggar kvar enbart egennamn, identifierare och tekniska termer.
- Transifex tillät inte granskningsmarkering: API:t svarade `403 permission_denied` (ingen reviewer-behörighet). Reviewer-status är därför oförändrad.

Se `review-receipt.json`, `tm-exact-matches.json`, `lint-catalog.json` och `lint.json` för detaljerad evidens.
