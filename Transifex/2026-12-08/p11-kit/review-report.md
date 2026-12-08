# p11-kit: svensk radgranskning

- Resurs: `o:freedesktop:p:p11-kit:r:master`
- Granskade: 305 av 305 strängar. Alla var omarkerade som granskade i Transifex före arbetet.
- Den svenska Transifex-minnesfilen innehöll redan matchningar för alla 305 källsträngar. De användes som referens; 103 översättningstexter förbättrades efter radgranskning.
- Transifex API-avläsning efter uppladdning: 305/305 exakta träffar, inga skillnader.

## Verktygskontroller

- `msgfmt --check`: godkänd, 305 översatta meddelanden.
- l10n-lint: 0 fel och 0 varningar; fem informationsnotiser om platsen för `%s` i svenska attributmeddelanden.
- svlang svengelska: inga flaggor.
- svlang skrivregler: en falsk flagga för blanksteg i C-formatuttrycket `%d != %d`; blankstegen ingår i formatuttrycket och behölls.
- Hunspell flaggade 105 ordformer, huvudsakligen PKCS#11-/RPC-/Windows-/kryptografitermer och tekniska sammansättningar; inga uppenbara vanliga stavfel återstod vid manuell kontroll.
- Formatplatshållare verifierades utan avvikelser.
