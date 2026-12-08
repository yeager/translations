# Bitwarden Clients – svensk L10n-granskning

Datum: 2026-12-08
Kataloger i `yeager/clients`: browser, desktop och web.

## Resultat

- Sammanlagt 319 nycklar tillagda av grenen: 10 i browser, 46 i desktop och 263 i web.
- Alla tre svenska kataloger har samma nycklar som motsvarande engelska kataloger. Ingen saknad nyckel eller tom översättning.
- `l10n-lint`: 0 fel. Browser och desktop har 0 varningar. Web har en upprepningsvarning för siffran `0` i ett Quartz-cron-exempel; den är avsiktlig syntax.
- `svlang skrivregler` och `svlang svengelska`: inga fynd bland tillagda strängar. Hunspell-kandidater granskades; de flesta är platshållare, produktnamn, tjänstenamn eller PAM-/Quartz-termer.
- Radgranskade de nya strängarna. Rättade en upprepning i NFC-meddelandet (`på på`) och harmoniserade ”begäranden om förlängning” samt ”tilldelade målsystem”.

## Arkiv

Varje komponentmapp innehåller granskad JSON, ursprunglig branchversion, versionen från `main` före ändringen, verktygsrapporter och en diff.
