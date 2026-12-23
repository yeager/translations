# MA Mobile – granskning av biblioteksåtgärder

Datum: 2026-12-23  
Källrevision: `999195c874b9f09c54eccb32f10d910702fe326d`  
Lokalise-projekt: `695520566a0e9085a45b61.13739013`  
Språk: svenska (`sv_SE`)

Tio åtgärdsnamn hämtades live från Lokalise och jämfördes med `ItemAction.kt`, `ItemActionResolver.kt`, `ActionsViewModel.kt` och anropskontexten i `BrowsableItemWithMenu.kt`. Alla hade aktiv svensk översättning och `is_unverified=false`.

- Biblioteksåtgärder: `Lägg till i biblioteket` / `Ta bort från biblioteket`.
- Spellistor: `Lägg till i en spellista` öppnar dialogen för val av målspellista; `Ta bort från spellistan` gäller den aktuella spellistan.
- Lyssningsstatus: `Markera som spelad` / `Markera som ospelad` gäller poddavsnitt och ljudböcker vars uppspelningsförlopp stöds.
- Favoritstatus: `Lägg till i favoriter` / `Ta bort från favoriter`; ogilla: `Ogilla` / `Ta bort ogilla-markeringen`.

I denna delgranskning behövde endast ogilla-frasen rättas; de övriga nio värdena lämnades oförändrade efter källkontextkontroll. Ändringen sparades till Lokalise och verifierades med separat GET-readback.

## Verktyg

- `l10n-lint`: 10 poster, 0 fel och varningar.
- `svlang skrivregler`, `svengelska` och `check`: inga problem.
- `svlang natural`: samtliga 10 poster fick 10/10 var för sig.
- Hunspell-SV: inga flaggade ord.
- Ingen exakt motsvarighet hittades i den lokala Music Assistant-TM-exporten för dessa åtgärdsetiketter; separat `swedish-tm` och `swedish-foss-terminology` CLI finns inte installerade här.
