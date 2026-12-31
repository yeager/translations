# OpenClaw – svensk språkgranskning efter ombasering

[UI PR 199526](https://github.com/openclaw/openclaw/pull/199526) uppdaterades till c695cdc4b84d403346285a1b04b5ccd102963b4e. [Native PR 199519](https://github.com/openclaw/openclaw/pull/199519) uppdaterades till 49c651b8fa2b6db80de0c1ad9a93bb14aa170570. Basen var ef324df69abd820c03d64d0b5438b79aa0afb58c.

UI-katalogens minnesformat hade ändrats. 152 fortfarande matchande segment fick tidigare granskade svenska värden. 29 segment-ID:n saknade motsvarande källtext och överfördes inte. I de två inbyggda katalogerna återstod sex ändrade värden. Borttagna källnycklar återinfördes inte.

ledger.json innehåller källtext och före- och eftervärden. Förändringarna i de inbyggda katalogerna begränsades till svenska värden. JSON och JSONL parsades och platshållare jämfördes. Projektets fullständiga gränssnittstester kördes inte lokalt.

Msgfmt passerade och l10n-lint rapporterade noll fel och varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Verktygen kan flagga produktnamn och platshållare. CI och godkännande måste verifieras separat.
