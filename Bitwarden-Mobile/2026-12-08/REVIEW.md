# Bitwarden Mobile – svensk L10n-granskning

Datum: 2026-12-08
Katalog: `src/Core/Resources/Localization/AppResources.sv.resx` i `yeager/mobile`.

## Resultat

- XML-kontroll: 905 svenska resurser, 0 saknade nycklar och 0 tomma värden. De 28 värden som sammanfaller med engelskan är varumärken, standardbeteckningar eller ord som stavas likadant på svenska.
- Jämförde platshållare mellan engelska och svenska för alla ändrade värden: inga avvikelser.
- `svlang skrivregler` och `svlang svengelska`: inga fynd bland de 37 ändrade värdena. Hunspell-kandidaterna Asset Links och Bitwarden-valv är avsiktliga teknik-/varumärkesformer.
- Använde termbanken för passkey och standardiserade till `lösenordsnyckel`.

## Ändringar

- Tog med de 16 uppdateringarna från grenen, inklusive gemener för svenska månadsnamn.
- Korrigerade och harmoniserade ytterligare formuleringar om lösenordsnycklar, autofyllning, krediteringar och booleska fält.
- Ersatte bland annat `nyckel`, `lösennyckel` och `passkey` när de avsåg passkeys. Bevarade produktnamnet Asset Links.

`sv-before-review.resx` är grenens fil före granskningen; `sv-before-branch.resx` är filen på `main` före grenens ändringar. `AppResources.sv.resx` är den granskade filen.
