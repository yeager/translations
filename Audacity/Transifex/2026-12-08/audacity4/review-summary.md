# Audacity 4 (Transifex) – granskningskvitto

Datum: 2026-12-08

- Live-resurs `o:audacity:p:audacity:r:audacity4`: 4 147 rader, 0 tomma översättningar.
- Jämförelse med arkiverad full TS-katalog: 90 livevärden skilde sig från den sparade katalogen. Dessa 90 rader granskades mot källa, UI-kontext och tidigare arbete; 54 översättningar förbättrades och 36 befintliga värden behölls.
- 54 API-ändringar skickades och lästes tillbaka. Full export efter batchen innehåller 4 147 rader och bekräftar alla 54 målvärden.
- `l10n-lint`: 0 fel och 0 varningar på batchen. `svlang skrivregler`: 0 fynd. Hunspell: 0 okända ord. Qt-platshållare kontrollerades i samtliga 54 ändringar.
- Terminologin för ljudduckning kontrollerades mot svenskt ljudmaterial och termbanken; `Gain reduction` följer termbankens `Förstärkningsreducering`.
- Transifex granskningsflagga avslogs med HTTP 403 (`permission_denied`). Textändringarna är sparade; flaggorna går inte att sätta med den aktuella behörigheten.

Detta kvitto täcker de 90 avvikelserna från det sparade TS-underlaget, inte hela 4 147-radersresursen. Övriga rader ingår fortsatt i den övergripande radgranskningen.
