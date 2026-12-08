# LMMS Transifex: radgranskning 161–240

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Granskade rad för rad: 80/80, inklusive källtext, måltext, sammanhang, platshållare och förekommande HTML.
- Rättade och skickade via Transifex API: 16.
- Exakt API-återläsning: 16/16; granskarflaggor bevarades.
- Transifex-granskade/låsta rader inom intervallet: 3. Två redan granskade fel är dokumenterade med förslag eftersom den nuvarande API-rollen inte kan redigera dem: termvalet `Tillägget` i rad 189 och saknat avslutande blanksteg i rad 215.
- Totalt granskad huvudresurs: rader 1–240 av 3 048; 2 808 återstår.

## Verktygskontroller

- `msgfmt --check`: 80 översatta meddelanden, godkänd.
- `l10n-lint`: 0 fel; varningar/information gäller den Transifex-låsta avslutande blankstegsraden och en formatgräns i `%1`/`%2`-raden.
- `svlang natural`: 80/80 rader analyserade, poäng 8,5–10/10; inga analysfel.
- `svlang skrivregler`: inga skrivregelfel.
- `svlang svengelska`: inga flaggor.
- Platshållare och HTML-taggar: inga avvikelser.
- Swedish TM: 9 exakta källtextträffar hittades och jämfördes. Den äldre generiska termen `Loading plugin → Läser in insticksprogram` avvisades till förmån för LMMS-termvalet `insticksmodul`.
- Hunspell flaggade namn och tekniska termer för manuell bedömning; ordlistan uppdateras separat för validerade svenska ljudtermer.

Transifex visar att API-kontot saknar granskarbehörighet på resursen. Den manuella granskningen och översättningsändringarna är ändå sparade; serverns granskarstatus ändrades inte.
