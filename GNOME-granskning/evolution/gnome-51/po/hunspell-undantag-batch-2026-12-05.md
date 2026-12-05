# Evolution gnome-51 — Hunspell-SV, granskade poster 1–169

Kontrollerat med `hunspell -d sv_SE -l` efter att svenska meddelandevärden extraherats ur PO-katalogen. Inga Hunspell-förslag applicerades automatiskt. Resultatet innehåller 46 unika flaggade token i de 169 granskade raderna; varje fynd kontrollerades i sitt sammanhang.

## Tekniska namn, protokoll och format

- `Bogofilter`, `Pretty Good Privacy`, `PGP`, `Esq.`: produktnamn, krypteringsnamn och engelsk titel i användartext.
- `SIP`, `UID`, `URI`, `HHMM`, `24-timmarsformat`, `24-timmarsformatet`, `day-start-hour`, `day-start-minute`: protokoll, identifierare och tidsformat.
- `google`, `openstreetmap`, `minutes`, `hours`, `days`: bokstavliga GSettings-värden som måste behållas exakt.
- `-1`: särskilt numeriskt inställningsvärde.

## Korrekt svenska sammansättningar och böjningar

`Bogofilter-kommando`, `Privacy-nyckel`, `snabbmeddelandeadresser`, `URI-schemat`, `sidosättningsfält`, `grupprogramsviten`, `memon` och `24-timmarsformatet` är korrekta sammansättningar eller böjningar. Ordet `token` används om Bogofilters skräppostklassificering.

## Tokeniseringsfragment

`Fö`, `fö`, `Good`, `kmapp`, `ld re`, `meddelandetrå`, `mne`, `ndra`, `ndringar`, `ngel`, `ngra`, `ppna`, `rdigställande`, `rekomst`, `rhandsgranska`, `sammanträ`, `sö`, `terställ`, `tgärder`, `ver`, `xpandera` är delar som Hunspell rapporterar när det delar upp befintliga acceleratorer, formatterade produktnamn eller sammansatta ord. De är inte felstavade svenska ord i måltexten.

`HHMM`, enhetsvärdena, URI-schemat `map:`, filvägar och formateringsexempel är också avsiktligt oförändrade. Nya översättningar i batchen använder normala svenska ord; flaggade sammansättningar granskades manuellt.
