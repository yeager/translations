# LMMS Transifex: radgranskning 641–720

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80; aktuella rader kontrollerades mot liveinventering, källkod, komponentkontext och svensk terminologi.
- Ändrade och verifierade via API: 3 (raderna 657, 664 och 669).
- Full live API-readback: 80/80 måltexter matchar granskningsbeslutet.
- Tomma måltexter: 0. `reviewed`/`proofread`: 0/80; kontot saknar granskarbehörighet, och flaggor sattes inte.
- LMMS huvudresurs: 3 048 rader. Raderna 1–720 är radgranskade; 2 328 återstår.

## Rättelser

- Rad 657, `Glass`: *Glasharmonika* namnger ett särskilt instrument. Här är `Glass` ett ljudmodellval för en stavresonator; översatt till *Glas*.
- Rad 664, `Selected keyboard mapping`: mikrostämmaren väljer en keymap som mappar MIDI-tangenter till skalsteg, inte en fysisk tangentbordslayout; rättat till *Vald tangentmappning*.
- Rad 669: källkoden beskriver hur SoundFont2 ger importerade MIDI-låtar ett standardljud. Formuleringen ändrad för att undvika att antyda att ljudet bäddas in i MIDI-filen.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster, 0 fel och 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållarkontroll: 0 avvikelser.
- Hunspell: 31 okända tekniska etiketter/namn manuellt granskade och behållna; se `main-rows-641-720-hunspell-reviewed.json`.
- TMX: 80 kontextmärkta enheter.

Källkodskällor: `source-evidence-641-720.md`.
