# Stavningsundantag och valideringsanteckningar

## Hunspell (`sv_SE`)

Följande träffar i den granskade filen är tekniska formatnamn eller programvariabler och ska behålla sin stavning:

- `iCal`, `iCalendar`, `iCal-URL`, `iCalendar-token` och `ICS-post` är namn på kalenderformat, URL:er och ICS-innehåll.
- `%{meeting}`, `%{actor}`, `%{base}`, `%{count}`, `%{end_date}`, `%{error}`, `%{interval}`, `%{link}`, `%{name}`, `%{old_value}`, `%{project_name}`, `%{schedule}`, `%{time}`, `%{title}`, `%{value}`, `%{weekday}`, `%{zone}` och liknande namn är variabler som används av programmet.
- `HH:MM` är formatmallen för klockslag.
- `:e` är svenskt ordningstalsuffix i dynamiskt genererade uttryck, exempelvis `%{count}:e vecka`.

Hunspell markerar dessa som obekanta ord men de är avsiktliga. Inga synliga svenska ord i ändringsmängden lämnades med stavfel.

## Övriga kontroller

- `msgfmt --check --check-format` godkändes för delta- och fullfilen.
- `l10n-lint --language sv` kördes utan `--gtk`: 0 fel. Varningarna gäller källtext utan avslutande punkt där svensk fullständig mening har punkt, samt identiska svenska pluralformer där formuleringen naturligt är densamma. Dessa bedömdes manuellt.
- `svlang skrivregler` hittade inga skrivregelfel. `svlang natural` bedömde ändringsmängden som naturlig svenska (9,2/10); den enda anglicismmarkeringen avser `%{meeting}`, en programvariabel som måste bevaras.
- Pluraler, platshållare, markup, radbrytningar och acceleratorer jämfördes direkt mot Crowdin API-källsträngarna. Alla 170 ändrade former passerade.
- TBX-kontrollen gav 0 termmissar. 752 exakta TM-källträffar granskades som möjliga referenser; ingen träff accepterades automatiskt. En felaktig TMX-fil kunde inte parsas och användes inte.
