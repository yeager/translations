# OpenXcom Mods — TWoTS+ svenskgranskning

**Pågår:** den här resursen har 1 187 strängar. Raderna 0–199 är färdiggranskade, översatta och verifierade. 987 rader återstår.

- Resurs: `o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence`
- Vid start var alla 1 187 svenska mål tomma.
- Raderna 0–99 och 100–199 har granskats rad för rad mot källtext, nyckel, spelkontext och befintligt mål. De 200 svenska målen är sparade i Transifex och lästa tillbaka exakt via API:t.
- Samtliga `{NEWLINE}`-markörer och numeriska/formeltoken kontrollerades. Inga platshållaravvikelser.
- Batch 0–99: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer, `l10n-lint` 0 fel och 2 dokumenterade varningar. Batch 100–199: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer och `l10n-lint` 0 fel/varningar.
- Hunspell-sv flaggade 75 ordformer i batch 0–99 och 193 i batch 100–199, främst egennamn, spelterminologi och giltiga sammansättningar; de lades inte automatiskt till i ordlistan.
- Swedish TM hade fyra exakta källsträngsträffar i den här delen. `Axe → Yxa`, `Spear → Spjut` och `Flamethrower → Eldkastare` passade; `Bubble → Bubbla` avvisades i kontext eftersom det är en flytkompensator.
- Termbanken användes med kontextkontroll; bland annat `alien → utomjording`, `surface → yta` och `armor → rustning`.
- API:t nekar granskarflaggan (`403 permission_denied`). Översättningarna är sparade och API-verifierade, men kontot saknar rätt att markera dem som granskade.

`batch-0000-0099.json`, `review-proposal.json`, `readback-0000-0099.json`, `batch-qa-0000-0099.json` och motsvarande filer för 0100–0199 dokumenterar arbetet. Transifex gav 500 server_error vid försök att sätta granskarflaggan för den nya batchen; innehållet är verifierat men flaggorna är fortsatt av. Arbetet fortsätter med nästa strängar.
