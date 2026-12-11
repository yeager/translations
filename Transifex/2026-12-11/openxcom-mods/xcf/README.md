# OpenXcom Mods — XCF svensk radgranskning

- Resurs: `o:openxcom:p:openxcom-mods:r:xcf` (Transifex visar resursnamnet X-Com Files).
- Batch 0001: 40 strängar manuellt granskade rad för rad; åtta måltexter korrigerades.
- Alla 40 måltexter lästes oberoende tillbaka från Transifex API och stämmer med granskningsfilen.
- API:t nekade granskningsflaggorna med HTTP 403 (`permission_denied`); kontot saknar granskarbehörighet för denna resurs. Ändrade måltexter är sparade; serverflaggan står kvar som ogranskad.
- Webbvyn bekräftade resursen och visade endast översättningskontrollen. Den gav ingen granskningskontroll för kontot.
- Swedish TM innehöll exakta återanvändbara matchningar för befintliga termer. Dessa användes utan att duplicera identiska poster. TMX-uppdateringen sparades i `yeager/swedish-tm` (commit `7abd9f76`): nya unika käll-/målpar i `sv-transifex-reviewed.tmx` och hela resursens 40 rader i `sv-transifex-openxcom-mods-xcf.tmx`.
- Terminologibanken bekräftade `Alien → Utomjording`. Spelkontexten följer tidigare OpenXcom TM för `Armor → pansar` och `Flashbang Grenade → Chockgranat`.
- Hunspell flaggade 17 namn, science fiction-termer och sammansättningar. De granskades manuellt; ingen produkt- eller påhittad spelterm lades till i den allmänna ordlistan.
- `svlang`: inga anglicismer eller skrivregelfel. `l10n-lint`: 0 fel och 0 varningar. `msgfmt --check`: 40 översatta meddelanden, inga fel.
- Återanvändning och QA finns i `tm-reuse.json`, `terminology-check.json`, `hunspell-disposition.json`, `svlang-*.txt` och `final-audit.json`.

## Resource status at API snapshot

The API reported 8,758 untranslated strings and 1,254 translated but unreviewed strings. The current batch reviews 40 of the latter locally; Transifex cannot record the reviewer flags for this account. The remaining strings still need work.
