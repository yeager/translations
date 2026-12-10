# OpenXcom Mods — TWoTS+ svenskgranskning

**Pågår:** den här resursen har 1 187 strängar. Raderna 0–99 är färdiggranskade, översatta och verifierade. 1 087 rader återstår.

- Resurs: `o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence`
- Vid start var alla 1 187 svenska mål tomma.
- De första 100 strängarna har granskats rad för rad mot källtext, nyckel, spelkontext och befintligt mål. 100 nya svenska mål är sparade i Transifex och lästa tillbaka exakt via API:t.
- Samtliga `{NEWLINE}`-markörer och numeriska/formeltoken kontrollerades. Inga platshållaravvikelser.
- `msgfmt --check`: godkänt, 100 meddelanden. `svlang`: 0 skrivregelfel och 0 anglicismer. `l10n-lint`: 0 fel och 2 varningar; båda är dokumenterade falska positiva/källartefakter i `batch-qa-0000-0099.json`.
- Hunspell-sv flaggade 75 ordformer, främst egennamn, spelterminologi och giltiga sammansättningar; de lades inte automatiskt till i ordlistan.
- Swedish TM hade fyra exakta källsträngsträffar i den här delen. `Axe → Yxa`, `Spear → Spjut` och `Flamethrower → Eldkastare` passade; `Bubble → Bubbla` avvisades i kontext eftersom det är en flytkompensator.
- Termbanken användes med kontextkontroll; bland annat `alien → utomjording`, `surface → yta` och `armor → rustning`.
- API:t nekar granskarflaggan (`403 permission_denied`). Översättningarna är sparade och API-verifierade, men kontot saknar rätt att markera dem som granskade.

`batch-0000-0099.json`, `review-proposal.json`, `readback-0000-0099.json` och `batch-qa-0000-0099.json` dokumenterar den färdiga delen. Arbetet fortsätter med nästa strängar.
