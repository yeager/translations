# Bitwarden iOS – svensk L10n-granskning

Datum: 2026-12-08
Katalog: `BitwardenResources/Localizations/sv.lproj/Localizable.strings` i `yeager/ios`.

## Resultat

- Granskade ändringar och hela nyckeluppsättningen mot engelska `Localizable.strings`: 1 256 svenska nycklar, inga dubbletter och inga aktuella engelska nycklar saknas. Fyra svenska nycklar utan engelsk motsvarighet behölls.
- `svlang skrivregler` och `svlang svengelska` gav inga fynd i de åtta berörda formuleringarna. Hunspell flaggade endast produktnamnen Bitwarden och Send.
- Kontrollerade att alla nyckel/värde-rader går att parsa som .strings-poster; de åtta berörda formuleringarna använder inga formateringsplatshållare.

## Ändringar

- Förtydligade de två bekräftelsefrågorna om standardsparande. Behöll den etablerade knapplabeln ”Spara till Bitwarden”.
- Översatte sex nycklar som saknades i svenska: policybegränsning för fil- och textöverföringar via Send, exportbekräftelse, säkerhetsvarning och två texter om export av autentiseringskoder.
- Använde `återkoppling` i nya sammanhang enligt svensk terminologi.

`sv-before-review.strings` är filen på grenen före granskningen. `sv-before-branch.strings` är filen på `main` före grenens ändringar. `Localizable.strings` är den granskade filen.
