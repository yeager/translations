# VBA-M – radgranskning av nya strängar

Kontrollerad 2026-12-19 via Transifex API. Resursen har 1 272 aktuella strängar; 1 253 fanns i den tidigare fullständiga granskningen. De 19 nytillkomna, tomma svenska strängarna har radgranskats, översatts och skickats in. API-återläsning bekräftar alla 19 mål. Inga tomma översättningar återstår.

## Rad för rad

| Rad | Engelska | Svenska |
|---:|---|---|
| 203 | Button press mode: load a game, or choose player 2's ROM. | Knapptryckningsläge: läs in ett spel eller välj spelare 2:s ROM-fil. |
| 553 | Network link server: run player 2's game here too, and send its picture and sound (button press mode) | Nätverksserver för länkspel: kör även spelare 2:s spel här och skicka bild och ljud (knapptryckningsläge) |
| 554 | Player 2's ROM in button press mode (empty: the game loaded here) | Spelare 2:s ROM-fil i knapptryckningsläge (tomt: spelet som lästs in här) |
| 741 | Button press mode links two players. | Knapptryckningsläget länkar samman två spelare. |
| 746 | the GBA link cable | GBA-länkkabeln |
| 747 | the Wireless Adapter | den trådlösa adaptern |
| 748 | the Game Boy link cable | Game Boy-länkkabeln |
| 749 | an unknown link | en okänd länk |
| 750 | The link server runs an older version of VBA-M, which links differently. Both players need the same version. | Länkservern kör en äldre version av VBA-M, som använder en annan länkmetod. Båda spelarna måste använda samma version. |
| 751 | The link server (VBA-M %s) speaks version %u of the link protocol and this VBA-M (%s) version %u. Both players need the same version. | Länkservern (VBA-M %s) har länkprotokollets version %u och den här VBA-M-versionen (%s) har version %u. Båda spelarna måste använda samma version. |
| 753 | The link server links in a mode this VBA-M does not know (%s). | Länkservern använder ett läge som den här VBA-M-versionen inte känner igen (%s). |
| 754 | The link server uses %s and this VBA-M %s. Choose the same link type on both. | Länkservern använder %s och den här VBA-M-versionen använder %s. Välj samma länktyp på båda datorerna. |
| 1228 | Link protocol | Länkprotokoll |
| 1229 | Each player runs the game on their own computer; the link's transfers go over the network | Varje spelare kör spelet på sin egen dator och länkdata överförs via nätverket |
| 1230 | Button press | Knapptryckningsläge |
| 1231 | This computer runs both players' games at full speed; the other player sends buttons and receives the picture and sound | Den här datorn kör båda spelarnas spel i full hastighet; den andra spelaren skickar knapptryckningarna och tar emot bild och ljud |
| 1232 | If the game runs slowly, use Button press mode. The server chooses the mode. | Om spelet går långsamt använder du knapptryckningsläget. Servern väljer läge. |
| 1237 | Player 2 ROM: | Spelare 2:s ROM-fil: |
| 1238 | Empty: the game loaded here | Tomt: spelet som lästs in här |

## Verktygskontroll

- `svlang` skrivregler: 0 problem; svengelska: 0 träffar.
- `hunspell-sv`: 7 oidentifierade token; samtliga är produktnamn, etablerade förkortningar eller produktnamnssammansättningar (GBA, Game Boy, VBA-M). Inga nya ord lades till i ordlistan.
- `l10n-lint`: 19 poster, 0 fel, 0 varningar.
- `swedish-foss-terminology`: termbankens kanoniska `link` → `länk` används konsekvent i länkserver-/länkkabel-/länkprotokollsterminologin.
- `swedish-tm`: inga exakta träffar i den generella Transifex-minnesfilen.
- Formatkontroll: inga platshållar-, skiljeteckens-, trippelbokstavs- eller gränsblankstegsmissar.
- Fullständigt TMX-minne med samtliga 1 272 aktuella rader finns i `sv-vba-m-reviewed.tmx`.
