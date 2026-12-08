# KiCad svensk l10n-granskning — 2026-12-06

## Omfattning

Granskade Hosted Weblate-komponenterna `master-source`, `v9`, `v10` och `glossary`. Jämförde gemensamma källsträngar mellan versionerna för att undvika dubbelarbete: master-katalogens överlapp med v10 var redan komplett före arbetet; endast saknade/nya master-strängar fylldes på.

## Resultat och inskickning

- `master-source`: 14 488/14 488 aktiva strängar översatta; 0 fuzzy; 0 saknade inklusive pluralformer. Full PO uppladdad via Weblate API, revision `57d63df3cde42f460eb82e54183159123ff58f89`.
- `v10`: fullständig svensk katalog efter komplettering; 11 678 översatta strängar; 0 fuzzy/tomma; uppladdad via API.
- `v9`: fullständig svensk katalog efter komplettering; 10 124 översatta strängar; 0 fuzzy/tomma; uppladdad via API.
- `glossary`: kompletterade oförändrade tekniska standardtermer och skickade upp via API.

## Kontroller

`msgfmt --check-header --check-domain --statistics` godkände master-katalogen: 14 488 översatta meddelanden. `l10n-lint` för master: 0 fel, 156 varningar. Kvarvarande varningar är bland annat projektets tekniska ord, inkonsekvent interpunktion och vissa källtexter med avsiktliga mellanslag. De två XML-/markup-problemen i hjälpdokumentation rättades; exempel i KiCad-regelspråk behåller nu exakt källans tekniska identifierare. Svenska TM och FOSS-terminologiresurser användes som stöd; stavningskontroll användes och resterande flaggor granskades som huvudsakligen tekniska namn/termer.

Weblate visar för master 100 %, 0 fuzzy och 140 felande kvalitetskontroller. Den exporterade PO-filen har 26 tomma singulära `msgstr`-fält på pluralposter, men båda `msgstr[0]` och `msgstr[1]` är ifyllda; inga aktiva poster saknar svensk text.

## Filer

`*.sv-api-original.po` är serverexport före ändring, `*.sv-reviewed.po` är lokalt granskad fil och `*.sv-api-final.po` är export efter inskickning. JSON-filer innehåller Weblate-status och l10n-lint-resultat. Stora gemensamma TM- och terminologidatabaser kopieras inte hit.

## KiCad v10 follow-up review (2026-12-06)

A focused second pass over the already complete `sv` catalog corrected 12 clear issues in the saved final export: terminology for the issue tracker, technical identifiers in DRC documentation, spelling/grammar in labels and dialogs, and source punctuation. The complete revised catalog is `v10.sv-quality-reviewed.po`; its exact 12-entry diff is `v10-quality-review-diff.json`.

Validation: `msgfmt --check-header --check-domain --statistics` passes with 11,678 translated messages and no fuzzy or empty active entries. `l10n-lint` reports 104 warnings and one escaped-newline mismatch in a long existing expression-functions help string. The warning/error is in that entire inherited help string, not a syntax error in the PO; the catalog was not uploaded while this structural discrepancy remains to be reviewed. `svlang skrivregler` reports 0 findings on changed text; Hunspell candidates are recorded in `v10-quality-hunspell.txt` for manual interpretation.

The Weblate live API returned HTTP 429 with a retry delay of 12,660 seconds during this pass. Therefore current server status and upload are pending; the prior saved API export is the basis for this local review.

## KiCad follow-up: direktare formuleringar (2026-12-07)

Tog bort onödigt tilltal med ”Vänligen” i 35 aktiva v10-strängar, 27 v9-strängar och 34 master-strängar. v9 omfattar även två versionsegna källsträngar. Ändringarna är sparade som separata uppföljningsfiler; de tidigare API-exporterna och den första lokala v10-granskningen är bevarade oförändrade.

`msgfmt --check-header --check-domain --statistics` godkänner samtliga tre uppföljningsfiler: v10 11 678, v9 10 124 och master 14 488 översatta meddelanden. Alla har 0 fuzzy, 0 tomma aktiva poster och 0 kvarvarande aktiva ”Vänligen”. `l10n-lint` för v10 rapporterar 1 befintligt fel och 105 varningar; master 1 fel och 138 varningar; v9 0 fel och 50 varningar. Felen gäller radbrytningsantal i de långa, ärvda ”Expression functions”-hjälptexterna, inte de ändrade strängarna. De behålls för separat källnära granskning.


## KiCad follow-up: Expression functions (2026-12-07)

Granskade de långa hjälpartiklarna mot respektive katalogs engelska källtext. Rättade felkopplade och saknade funktionsbeskrivningar i v10 och master, översatte löptexten och behöll Markdown-strukturen, funktionssignaturerna, platshållarna och kodexemplen. Översättningarna har nu samma antal radbrytningar som respektive källa (v10: 158; master: 195).

Efter rättningen passerar `msgfmt --check-header --check-domain --statistics` med 11 678 översatta meddelanden i v10 och 14 488 i master. `l10n-lint` rapporterar 0 fel för alla tre uppföljningskataloger: v10 101 varningar, v9 50 och master 137. v9:s hjälpartikel lämnades orörd eftersom lint inte flaggade radbrytningar där. De här uppföljningsfilerna är fortfarande inte uppladdade till Weblate.


## KiCad follow-up: terminologikontroll (2026-12-07)

En sista termkontroll mot KiCad-ordlistan och etablerade strängar i den svenska katalogen preciserade `.cmp`-meddelandet (fotavtryckstilldelningsfil), `pad stack` (kragstapel), DRC-kommandot (Kör DRC) och annoteringsvarningen (fel i numreringen). Källornas platshållare är bevarade. `terminology-followup-review.json` dokumenterar termerna och kontrollresultaten. `msgfmt` passerar och l10n-lint har 0 fel i v9, v10 och master.


## KiCad follow-up: gemensamma strängar mellan versionerna (2026-12-07)

Jämförde 9 105 aktiva källsträngar som delas av v9, v10 och master. Harmoniserade de åtta poster som hade olika svenska översättningar: bugtracker-termen, versaler i enhetsvalet, felaktiga mellanslag, stavning och interpunktion. `Felspårare` följer den etablerade v9-termen. `Centimeter` behåller versal eftersom det är ett menyval och övriga enhetsval där också börjar med versal. Ändringslistan finns i `shared-string-consistency-diff.json`.


## KiCad follow-up: cachetextermer (2026-12-07)

Granskade samtliga gemensamma cache-strängar i v9, v10 och master. Förtydligade tidsgränsen för radering av 3D-cachefiler, skrev om cache-rensning idiomatiskt och tog bort onödigt bindestreck i `cachefil`. Ändringarna är identiska mellan de tre versionerna; se `cache-terminology-followup-diff.json`.
Cacherensningens slutinterpunktion följer källan; lint-kontrollen visar inga nya varningar.


## KiCad follow-up: stavning och betydelse (2026-12-07)

Granskade Hunspell-SV- och svlang-flaggor i kontext. Rättade stavfel i rutnätsstorlek, designblock, designregelkontroll, allmänna inställningar, nätströmförsörjningssymbol, begränsning, sökväg och ”okänt lödytenummer”. Rättade även felaktig betydelse i ERC/DRC-allvarlighetsbeskrivningarna och förbättrade argumentet för filhanteraren. Tekniska sammansättningar som `fjärrresurs` och `källlager` behölls efter kontextgranskning. Se `spelling-context-review.json`.
Ytterligare två belägg av `desigblockets` rättades till `designblockets`. Stavningsgranskningen hittade dessutom `Rutnäntsstorlek`, `almänna`, `strömförsörjningssybol`, `designregelkonstroll`, `desingregelkontroll`, `okändt`, `Sölvägen`, `begräsning` och `stäckade`; dessa rättades enligt källkontexten. Slutversionernas antal aktiva strängar och gemensamma översättningar verifierades på nytt.


## KiCad follow-up: lånord och tekniska termer (2026-12-07)

Använde svlang-anglicismkontrollen och verifierade termer mot KiCads ordlista och etablerad svensk terminologi. Den lokala TMX-exporten hade kodningsproblem i utdraget och användes inte som beslutsunderlag. Ersatte synliga lånord `gap`, `backup` och `plugin` med kontextpassande svenska termer; behöll kodidentifierare och exempelnamn. I master rättades även Git-meddelanden där `commit`, `stash` och `push` var felaktigt eller onödigt angliciserade. Se `anglicism-context-review.json`.

## KiCad follow-up: svensk kvalitet och versionskonsistens (2026-12-08)

Radgranskade ytterligare felaktiga och otydliga svenska formuleringar i de kompletta `sv`-katalogerna för `master-source`, v9 och v10. Rättade sammanlagt 21 poster: 13 i master och fyra gemensamma i vardera v9/v10. De fyra gemensamma strängarna är nu konsekventa mellan samtliga tre versioner. Bland korrigeringarna finns `felrapporteringstjänst` för bug tracker, stavfelet `bibliotektabell`, felaktig interpunktion, SI-mellanslag och förbättrad beskrivning av källagerkartor. Inga obsolete-poster ändrades.

Alla tre filer har samma aktiva antal som före granskningen och 0 fuzzy eller tomma aktiva poster. `msgfmt --check-header --check-domain --statistics` passerar för alla tre. `l10n-lint` rapporterar 0 fel; varningarna är 124 för master, 43 för v9 och 101 för v10. Svenska skrivregler och anglicismkontroller kördes på master; kvarvarande fynd gäller andra befintliga katalogposter. Hunspell-flaggor i ändringarna gäller produktnamn, KiCad-sammansättningar, R-serievariabler och SI-enhetssymboler.

`msgfmt --check-format` passerar master. För v9 och v10 finns två respektive ett tidigare fel i samma långa procenthjälptext; samma fel uppstår med de oförändrade föregående uppföljningsfilerna och ligger utanför dessa 21 ändringar. De behölls för separat kontroll mot källans formatmarkering. En färsk API-läsning av Hosted Weblate svarade HTTP 429; ingen filuppladdning gjordes. Fullständiga PO-filer, ändringslista och kontrollresultat finns i `master-source.sv-quality-reviewed-2026-12-08.po`, `v9.sv-quality-reviewed-2026-12-08.po`, `v10.sv-quality-reviewed-2026-12-08.po` och `quality-review-followup-2026-12-08.json`.

## Weblate-uppladdning och återläsning (2026-12-08)

De fullständiga granskade filerna skickades till Weblate via API. Importjobben slutfördes utan varningar: master-source accepterade 105 strängar, v9 accepterade 8 och v10 accepterade 9. Konfliktläget `replace-approved` avvisades eftersom översättningsgranskning är avstängd; `replace-translated` användes därefter.

En ny PO-export från Weblate verifierades mot de lokala katalogerna. v9 och v10 matchar på alla aktiva målsträngar. Master-source har fortfarande nio aktiva målsträngar som inte matchar granskningsfilen. PATCH-anrop för de berörda enheterna gav tillfälligt de förväntade värdena men de syntes inte i den efterföljande PO-exporten. Hel filersättning är inte tillgänglig med kontots behörighet, och ett försök att köra Weblates repository-commit gav 403 (permission denied). Därför är master-source ännu inte fullständigt inskickad/verifierad.

Se `weblate-upload-readback-2026-12-08.json` och `live-merge-quality-review-2026-12-08.json` för jobbutfall, revisions-id:n och återläsningsresultat.
