# OpenXcom Mods — TWoTS+ svenskgranskning

**Pågår:** den här resursen har 1 187 strängar. Raderna 0–499 är färdiggranskade, översatta och verifierade. 687 rader återstår.

- Resurs: `o:openxcom:p:openxcom-mods:r:twots-the-world-of-terrifying-silence`
- Vid start var alla 1 187 svenska mål tomma.
- Raderna 0–99, 100–199, 200–299, 300–399 och 400–499 har granskats rad för rad mot källtext, nyckel, spelkontext och befintligt mål. De 400 svenska målen är sparade i Transifex och lästa tillbaka exakt via API:t. Fyra formuleringar i 200–299 korrigerades efter QA och verifierades på nytt; två ytterligare termjusteringar där (solitonvågor och molekylär sköld) lästes tillbaka via API innan dokumentationen uppdaterades.
- Samtliga `{NEWLINE}`-markörer och numeriska/formeltoken kontrollerades. Inga platshållaravvikelser.
- Batch 0–99: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer, `l10n-lint` 0 fel och 2 dokumenterade varningar. Batch 100–199: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer och `l10n-lint` 0 fel/varningar. Batch 200–299: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer och `l10n-lint` 0 fel; en varning om dubbla `{NEWLINE}`-markörer är en falsk positiv eftersom de är avsiktliga platsmarkörer för två radbrytningar. Batch 300–399: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer och `l10n-lint` 0 fel/varningar. Batch 400–499: `msgfmt --check` godkänt, `svlang` 0 skrivregelfel/anglicismer och `l10n-lint` 0 fel/varningar.
- Hunspell-sv flaggade 75 ordformer i batch 0–99, 193 i batch 100–199, 125 i batch 200–299, 98 i batch 300–399 och 95 i batch 400–499, främst egennamn, spelterminologi och giltiga sammansättningar; de lades inte automatiskt till i ordlistan.
- Swedish TM hade fyra exakta källsträngsträffar i den här delen. `Axe → Yxa`, `Spear → Spjut` och `Flamethrower → Eldkastare` passade; `Bubble → Bubbla` avvisades i kontext eftersom det är en flytkompensator.
- Termbanken användes med kontextkontroll; bland annat `alien → utomjording`, `surface → yta` och `armor → rustning`.
- API:t nekar granskarflaggan (`403 permission_denied`). Översättningarna är sparade och API-verifierade, men kontot saknar rätt att markera dem som granskade.

`batch-0000-0099.json`, `review-proposal.json`, `readback-0000-0099.json`, `batch-qa-0000-0099.json` och motsvarande batchfiler för 0100–0199, 0200–0299 och 0300–0399 dokumenterar arbetet. Transifex API gav 500 server_error vid försök att sätta granskarflaggan för batcherna 100–199, 200–299, 300–399 och 400–499; batch 0–99 gav 403-behörighetsfel. Innehållet är verifierat, men granskarflaggorna förblir av. Batch 200–299 och tillhörande rättelser är säkerhetskopierade till yeager/translations på main. Batch 300–399 är säkerhetskopierad till yeager/translations på main. Batch 400–499 är QA-granskad, API-verifierad och säkerhetskopieras dit. Arbetet fortsätter med nästa strängar.
