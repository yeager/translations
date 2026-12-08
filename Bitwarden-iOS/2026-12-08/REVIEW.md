# Bitwarden iOS – svensk L10n-granskning

Datum: 2026-12-08
Katalog: `BitwardenResources/Localizations/sv.lproj/Localizable.strings` i `yeager/ios`.

## Resultat

- Granskade hela nyckeluppsättningen mot engelska `Localizable.strings`: 1 256 svenska nycklar, inga dubbletter och inga aktuella engelska nycklar saknas. Fyra svenska nycklar utan engelsk motsvarighet behölls.
- Gick igenom 16 strängar om passkeys och använde den etablerade svenska termen `inloggningsnyckel` konsekvent.
- `svlang skrivregler` och `svlang svengelska` gav inga fynd i de berörda formuleringarna. Hunspell flaggade bara produktnamnen Bitwarden och Send (samt ett falskt utslag från en escaped radbrytning i en befintlig beskrivning).
- Alla nyckel/värde-rader går att parsa som .strings-poster. De nya formuleringarna saknar formateringsplatshållare.

## Ändringar

- Förtydligade de två bekräftelsefrågorna om standardsparande. Behöll den etablerade knapplabeln ”Spara till Bitwarden”.
- Översatte sex saknade engelska nycklar: policybegränsning för fil- och textöverföringar via Send, exportbekräftelse, säkerhetsvarning och två texter om export av autentiseringskoder.
- Rättade inkonsekventa passkey-översättningar i samma fil, bland annat ”nyckel”, ”passerkod” och den oförändrade termen ”Passkey”.

`sv-before-review.strings` är filen på grenen före granskningen. `sv-before-branch.strings` är filen på `main` före grenens ändringar. `Localizable.strings` är den granskade filen.
