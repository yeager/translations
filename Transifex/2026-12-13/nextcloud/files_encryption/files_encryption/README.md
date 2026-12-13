# Nextcloud `files_encryption` — svensk radgranskning

Granskade samtliga 78 rader mot källtext, måltext och sammanhang. 13 måltexter korrigerades och lästes tillbaka från Transifex API. Inga tomma mål återstår. Reviewer-flaggorna ändrades inte eftersom kontot har rollen translator.

## QA

- `msgfmt --check --check-format`: godkänd.
- `svlang skrivregler`: inga skrivregelfel.
- `l10n-lint`: 78 rader, 0 fel och 6 varningar. De sex varningarna gäller skillnader i slutinterpunktion där källan saknar punkt eller använder utropstecken.
- Hunspell markerade 34 förekomster: produktnamnet Nextcloud, förkortningar/algoritmnamn och tekniska kommandon (SSE, AES-256-CTR, HMAC-SHA256, `occ encryption:*`) samt sammansättningar som `standardkrypteringsmodul` och `krypteringsappen`. Dessa granskades manuellt som godtagbara i sammanhanget.
- TMX parsades som XML och innehåller 111 översättningsenheter inklusive redan granskade `settings-1`-rader.

Varje stabilt sträng-ID har ett `keep`- eller `change`-beslut i `reviewed-2026-12-13.json`. `settings-1-correction.json` dokumenterar separat att den tidigare pluralraden hade glidit tillbaka till en äldre felaktig översättning; även den återställdes och verifierades via API.
