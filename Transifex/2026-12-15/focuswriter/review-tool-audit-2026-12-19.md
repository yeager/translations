# FocusWriter: verktygskontroll 2026-12-19

Kontrollen gjordes mot den aktuella sparade Transifex-snapshoten med 442 rader. Projektets tidigare radgranskning omfattar samtliga 442 rader; inga nya översättningar behövde ändras i den här kontrollen.

- **svlang skrivregler:** 0 skrivregelproblem. Radvis kontroll av språkheuristiken gav sex träffar: `identifiera` och `fokusera på` är etablerade svenska uttryck i dessa UI-strängar; två passivträffar gäller en sessionsstatus och en licensrad. Ingen träff kräver ändring.
- **svlang svengelska:** 0 träffar.
- **hunspell-sv:** 35 rader med okända ord/token. Listan innehåller främst FocusWriter, Qt, kortkommandon, formatnamn, tidsformat och tekniska sammansättningar; tidigare manuellt granskad lista behålls.
- **l10n-lint:** 442 poster; 0 fel och 0 varningar. Informationsnotiser om identiska formatnamn och längd bedömdes som avsiktliga.
- **Struktur/skiljetecken:** inga platshållar-, snabbtangent- eller blankstegsmissar. De 19 avslutande skiljeteckenavvikelserna är menyetiketter där källans `...` har lokaliserats till svensk ellips `…`; de är avsiktliga och följer svensk typografi.
- **swedish-foss-terminology:** 246 av 442 rader har relevanta termbanksträffar i den tidigare kontrollen; de överensstämmer med kanoniska termer.
- **swedish-tm:** den tidigare exakta TM-jämförelsen gav inga exakta par för denna snapshot. Inga TM-förslag användes utan kontextuell verifiering.

Radvis heuristikresultat finns i den lokala granskningens auditfil; omkörningarnas JSON- och stavningsutdata är sparade i den lokala Transifex-arkivkatalogen.