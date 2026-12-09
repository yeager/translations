# LMMS radgranskning 2321–2400

Alla 80 poster granskades mot källa, LMMS-källkod, tidigare LMMS-översättningar, Swedish FOSS-termbank och granskningsverktygen. Alla 80 översättningar lästes tillbaka från Transifex API och jämfördes exakt.

## Ändrade strängar

- **2328 — LFO Controller:** `LFO-kontroller` → `LFO-styrenhet`, i linje med den tidigare granskade LMMS-strängen i `LfoController.cpp`.
- **2338 — Release:** `Släpptid:` → `Utklingningstid:`, i linje med LMMS-användningen för envelopens releasefas.
- **2345 — Note Panning:** `Panorering` → `Panorering av noter`, så att etiketten tydligt avser enskilda noter.

## Kontroller

- `msgfmt --check`: godkänd.
- `l10n-lint`: 0 fel och 0 varningar; två informationsmeddelanden om korta etiketter.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållare, radbrytningar och inledande/avslutande blanksteg: alla överensstämmer.
- Hunspell-träffar granskades individuellt; korta kontrollförkortningar och kontextuella musik-/nottermer lades inte in som generella ord utan bredare stöd.

Källkodsreferenser och live-readback finns i de tillhörande JSON-filerna.
