# Nextcloud: android-common och auto_groups

Radgranskning av alla 22 rader (9 i `android-common`, 13 i `auto_groups`) mot aktuella Transifex-källor och befintliga svenska mål. Sju strängar korrigerades och lästes tillbaka från API:t. Åtta plural-/textformer ändrades. Inga reviewerflaggor ändrades.

Korrigeringarna omfattar svensk förkortning för timmar (`%d h`), borttagning av en extra punkt, tydligare svenska för Override Groups ("Undantagsgrupper"), kortare meningsbyggnad och konsekventa termer. `Auto Groups`, `Nextcloud` och appnamnen i jämförelselänkarna behålls som namn.

`l10n-lint`, `svlang skrivregler` och `svlang svengelska` gav inga träffar. `svlang natural` markerar endast den strukturerade Markdown-konfigurationsdelen som lång; den består av rubrik och punktlista. Hunspell-träffarna är egennamn i rubriker/länkar. Alla placeholders, URL:er och radbrytningar bevarades.

TM-kontrollen hittade tidigare granskad `android-common`-terminologi. De 22 granskade käll-/målformerna har lagts till eller ersatt befintliga enheter i `tools/swedish-tm/sv-transifex-nextcloud.tmx`.
