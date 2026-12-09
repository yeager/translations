# LMMS Transifex: radgranskning 561–640

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80; aktuella källtexter och ID:n kontrollerades mot liveinventeringen, varje rad jämfördes med källkodsförekomst/komponent och svensk terminologi.
- Ändrade och verifierade via API: 9 (raderna 579–581, 585–587, 596, 604–605).
- Ändringar återlästa via full aktuell API-inventering: 9/9. Samtliga 80 måltexter matchar det radvisa granskningskvittot.
- Tomma måltexter: 0. `reviewed`/`proofread`: 0/80; kontot saknar granskarbehörighet, och flaggor sattes inte.
- Huvudresurs: 3 048 rader. Raderna 1–640 är nu radgranskade; 2 408 återstår.

## Motivering till ändringarna

- Raderna 579–581 och 585–587: `Above/Below Ratio` är kompressionsförhållandet för nedåt-/uppåtkomprimering enligt LOMM-källkodens beskrivningar; *kompressionsgrad* byttes till den etablerade ljudtekniska termen *kompressionsförhållande*.
- Rad 596: LOMM-verktygstipset definierar `Range` som maximal gain increase. *Maximal dämpning* angav motsatt riktning; rättat till *Maximal förstärkning*.
- Raderna 604–605: `Lookahead` är kompressorns förhandsavkänning med fast latens, inte förhandsgranskning av ljud. Regleringen avser längden på denna avkänning.

## QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster, 0 fel; en längdvarning och två informationsnotiser om etikettlängd.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållarkontroll: 0 avvikelser.
- Hunspell: 24 okända fackord/standardförkortningar manuellt granskade och behållna; se `main-rows-561-640-hunspell-reviewed.json`.
- TMX: 80 kontextmärkta enheter.

Källkod och termunderlag: `source-evidence-561-640.md`.
