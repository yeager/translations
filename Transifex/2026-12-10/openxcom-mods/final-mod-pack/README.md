# OpenXcom Mods — Final Mod Pack svenskgranskning

**Status: komplett för den aktuella resursen.** Alla 1 487 strängar har
radgranskats, kompletterats eller behållits efter kontroll och lästs tillbaka
från Transifex API. Senaste readback visar 1 487/1 487 ifyllda mål och inga
tomma strängar. Inga nya översättningar utanför granskade intervall upptäcktes.

- Resurs: `o:openxcom:p:openxcom-mods:r:final-mod-pack`
- Intervall: `0000–0099`, `0100–0199`, `0200–0299`, `0300–0399`, `0400–0499`,
  `0500–0599`, `0600–0699`, `0700–0799`, `0800–0899`, `0900–0999`,
  `1000–1099`, `1100–1199`, `1200–1299`, `1300–1399`, `1400–1486`.
- 143 mål var redan ifyllda när granskningen inleddes. De kontrollerades också;
  befintliga översättningar behölls eller rättades efter källtext och kontext.
- Fem formuleringar finslipades efter naturlighetskontroll och skickades till
  Transifex. Hela resursen verifierades därefter på nytt via API.
- Full PO: `final-mod-pack-reviewed.sv.po`.
- Full TMX: `sv-transifex-openxcom-mods-final-mod-pack.tmx`. Blockvisa PO-,
  TMX- och readbackfiler finns också för granskning och återanvändning.

## Kontroller

- Transifex API-readback: 1 487 mål matchar de lokala granskade strängarna;
  0 tomma mål; inga nya poster utanför granskade block.
- Platshållarkontroll: inga avvikelser.
- `msgfmt --check`: godkänt för full PO och blockfiler.
- `svlang`: naturlighetspoäng 10/10; inga skrivregelfel eller upptäckta
  svengelskaord. De 402 frekvensvarningarna gäller främst ortnamn, egennamn,
  speltermer och ovanliga sammansättningar; de behandlades inte automatiskt
  som stavfel.
- `l10n-lint`: 0 fel och 2 varningar. Båda varningarna gäller slutpunkt efter
  källans förkortning `D.R.C.`; målet `KONGO-KINSHASA` är ett landsnamn och ska
  inte ha någon slutpunkt.
- Hunspell-träffar granskades manuellt. Projektspecifika speltermer och
  egennamn lades inte automatiskt till i den allmänna ordlistan.

Transifex-kontot saknar behörighet att sätta granskarflaggan: API:t svarade
HTTP 403 `permission_denied`. Översättningarna är sparade och API-verifierade,
men flaggorna är inte satta.

Säkerhetskopian och TMX-filerna sparas i `yeager/translations` på `main`.
