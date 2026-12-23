# Music Assistant: dark ambient-terminologi

Datum: 2026-12-23. Uppdateringen gjordes i Lokalise och verifierades med API-readback.

## Ändring

Nyckeln `common.media.genre.dark_ambient.description` beskrev semi-acoustic recording procedures som inspelningsmetoder “med både akustiska och elektroniska inslag”. Det lade till en specifik förklaring som inte finns i källan. Formuleringen ändrades till “semiakustiska inspelningsmetoder”, som följer källtermen direkt och den svenska formuleringen i MA:s äldre sv-SE-snapshot.

## Verifiering

- Källan är aktuell MA Server `music_assistant/translations/en.json` vid commit `95fe1049afc1bde31916df5e3d5ea7e18df807b4`.
- API-preflight verifierade projekt, key ID, translation ID samt exakt EN- och tidigare SV-segment. API-readback matchar ny text; `is_fuzzy=false`, `is_unverified=false`.
- `l10n-lint`: en post, 0 fel och 0 varningar.
- `svlang skrivregler`, consistency och svengelska: rena. `svlang natural`: 10/10.
- Hunspell-sv flaggade `ambientmusik` och `semiakustiska`, båda accepterade sammansättningar/fackord i den här kontexten. `semiakustisk` används i svensk produkttext om musik.
- MA:s äldre svenska snapshot har “semi-akustiska inspelningsmetoder”. Den kanoniska TMX innehåller ingen exakt engelsk träff för aktuell källtext; termen granskades mot MA:s snapshot och svenskt bruk.
