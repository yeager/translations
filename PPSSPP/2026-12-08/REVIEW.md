# PPSSPP – svensk L10n-granskning

Datum: 2026-12-08
Katalog: `assets/lang/sv_SE.ini` i `yeager/ppsspp` (standardgren `master`).

## Resultat

- 1 524 nycklar; inga dubbletter. Fem tomma översättningar i `translators2`–`translators6` är avsiktligt tomma extrafält för översättarnamn.
- Grenen tillförde åtta saknade poster. Alla åtta kontrollerades i sammanhang.
- `svlang svengelska`: inga anglicismer efter rättningen. `svlang skrivregler` flaggar endast tre befintliga URL:er med `www`, inte svensk text.
- Hunspell-kandidaterna består till stor del av produktnamn, filformat, knappar och tekniska beteckningar; de kan granskas i `hunspell-candidates.txt`.

## Ändringar

- Tog med åtta nya översättningar från grenen: systemprogramvaruuppdatering på skiva, statusfält samt Spline36- och NNEDI3-skalningslägen.
- Rättade `Toggla` till `Växla` på två ställen.
- Ersatte sex UI-användningar av `feedback` med `återkoppling` eller en mer specifik svensk formulering.

`sv-before-review.ini` är grenens fil före granskningen; `sv_SE.ini` är den granskade filen. `review.patch` visar ändringarna.
