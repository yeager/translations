# OpenXcom Mods — XCF svensk radgranskning

- Resurs: `o:openxcom:p:openxcom-mods:r:xcf` (Transifex visar resursnamnet X-Com Files).
- Batch 0001: 40 strängar manuellt granskade rad för rad; åtta måltexter korrigerades.
- Batch 0002: ytterligare 40 översatta strängar radgranskade; åtta befintliga måltexter korrigerades.
- Batch 0003: 40 tidigare tomma strängar översattes och granskades rad för rad. Batch 0004: ytterligare 40 översatta strängar radgranskade; tio befintliga måltexter korrigerades. Totalt 160 rader granskade, 40 nya översättningar och 26 rättade befintliga måltexter.
- Alla 40 måltexter lästes oberoende tillbaka från Transifex API och stämmer med granskningsfilen.
- API:t nekade granskningsflaggorna med HTTP 403 (`permission_denied`); kontot saknar granskarbehörighet för denna resurs. Ändrade måltexter är sparade; serverflaggan står kvar som ogranskad.
- Webbvyn bekräftade resursen och visade endast översättningskontrollen. Den gav ingen granskningskontroll för kontot.
- Swedish TM innehöll exakta återanvändbara matchningar för befintliga termer. Dessa användes utan att duplicera identiska poster. TMX-uppdateringen sparades i `yeager/swedish-tm` (commit `7abd9f76`): nya unika käll-/målpar i `sv-transifex-reviewed.tmx` och hela resursens 40 rader i `sv-transifex-openxcom-mods-xcf.tmx`.
- Terminologibanken bekräftade `Alien → Utomjording`. Spelkontexten följer tidigare OpenXcom TM för `Armor → pansar` och `Flashbang Grenade → Chockgranat`.
- Hunspell flaggade 17 namn, science fiction-termer och sammansättningar. De granskades manuellt; ingen produkt- eller påhittad spelterm lades till i den allmänna ordlistan.
- Batch 0002: `svlang` hittade inga anglicismer eller skrivregelfel. Hunspell-okända namn och böjningar granskades manuellt. `l10n-lint`: 0 fel och 0 varningar; `msgfmt --check`: 40 meddelanden, inga fel. Inga platshållarmissar.
- QA och readback för batch 0002 finns i `batch-0002-readback.json`, `qa-batch-0002.json`, `l10n-lint-batch-0002.json` och `hunspell-disposition-batch-0002.json`.
- Batch 0003: 40 nya måltexter lästes tillbaka från API:t. `svlang` hittade inga anglicismer eller skrivregelfel; `l10n-lint` gav 0 fel/varningar; `msgfmt --check` passerade; inga platshållare saknas. Hunspell-okända format- och projekttoken dispositionerades utan ordlisteändring.
- Återanvändning och QA finns i `tm-reuse.json`, `terminology-check.json`, `hunspell-disposition.json`, `svlang-*.txt` och `final-audit.json`.

## Resource status at API snapshot

The API reported 8,758 untranslated strings and 1,254 translated but unreviewed strings. The current batch reviews 40 of the latter locally; Transifex cannot record the reviewer flags for this account. The remaining strings still need work.

- Batch 0004: API:t läste tillbaka 40/40 måltexter. `svlang` rapporterade inga anglicismer eller skrivregelfel; `l10n-lint` gav 0 fel/varningar; `msgfmt --check` passerade; inga platshållarmissar. TMX-filerna uppdaterades med resursrader och unika allmänna termpar.
