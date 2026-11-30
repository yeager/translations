# Discourse `latest` — batch 010: gränssnittsspråk (2026-11-30)

## Omfattning och utgångsstatus

Färsk API-inventering visade 417 synliga strängar i grenen `latest`; 410 hade svensk översättning. Sju nya strängar saknade översättning. Källor, sammanhang och aktuell svensk status hämtades från Crowdin före arbetet. De berör språkval i gränssnittet och validering av språkväxlaren.

- Före batchen: 410/417 fraser och 2 782/2 902 ord översatta; 0 godkända.
- Filer: 892, 894 och 2545.
- Alla sju strängar var oöversatta; inga befintliga översättningar rättades.

## Terminologi och TM

Swedish FOSS terminology har `All languages` → `Alla språk`, `Language switcher` → `Språkväxlare` och `Site default` → `Systemets standard`. De två första formerna följdes; i beskrivningarna används den tydligare `webbplatsens standardspråk`. `swedish-tm/sv-discourse.tmx` gav inga exakta träffar för källfraserna.

`{{setting:...}}` och `{{settings:...}}` är tekniska märken och behölls exakt. Endast länketiketten efter `|` i det senare märket översattes; setting-identifierare och avgränsare är oförändrade. `%{language}` och `%{email}` behölls exakt.

## Uppladdning och verifiering

Sju förslag skickades via Crowdin-API och alla sju återlästes med exakt textmatchning. Godkännandestatus i filerna 892, 894 och 2545 var 0 före och efter; inga godkännanden ändrades. Efter batchen är `latest` 417/417 fraser och 2 902/2 902 ord översatta, med 0 godkända. Grenens QA-status är 397 passerade och 20 misslyckade; de två QA-flaggorna på sträng 279356 är dokumenterade ovan. Översättningarna skickas som förslag och godkänns inte automatiskt.

## Kontroller

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska` och `svlang skrivregler` passerade. Hunspell flaggade ord som ingår i oförändrade setting-identifierare. Egna kontroller bekräftade att `%{language}`, `%{email}` och alla setting-identifierare är oförändrade; endast texten efter `|` i länkmarkören översattes. Crowdin QA:s variabelflagga för `{{settings:...|Alla nödvändiga inställningar}}` är en falsk positiv: källkontexten säger uttryckligen att text efter `|` ska översättas, medan identifierare och avgränsare bevaras. QA:s stavningsflagga `settings` gäller samma tekniska markör. Inga markup-, accelerator-, `plugin`- eller trippelbokstavsproblem hittades.

## Granskade texter

- `279348` `All languages` → `Alla språk`
- `279350` `Language '%{language}' for '%{email}' was ignored because it is not allowed on this site.` → `Språket '%{language}' för '%{email}' ignorerades eftersom det inte är tillåtet på den här webbplatsen.`
- `279352` `Interface languages users can choose. Leave empty to use the site default for everyone. The site default is always included. Saved language choices are kept and used again if the language is allowed later.` → `Gränssnittsspråk som användarna kan välja. Lämna tomt för att använda webbplatsens standardspråk för alla. Standardspråket ingår alltid. Sparade språkval behålls och används igen om språket tillåts senare.`
- `279354` `Select at least one language in {{setting:allowed_user_locales}} before enabling this setting.` → `Välj minst ett språk i {{setting:allowed_user_locales}} innan du aktiverar den här inställningen.`
- `279356` `The language switcher requires at least one language in both {{setting:allowed_user_locales}} and {{setting:content_localization_supported_locales}}. {{settings:content_localization_language_switcher,allowed_user_locales,content_localization_supported_locales|All required settings}}` → `Språkväxlaren kräver minst ett språk i både {{setting:allowed_user_locales}} och {{setting:content_localization_supported_locales}}. {{settings:content_localization_language_switcher,allowed_user_locales,content_localization_supported_locales|Alla nödvändiga inställningar}}`
- `279360` `Allowed interface languages` → `Tillåtna språk för gränssnittet`
- `279362` `Languages users can choose for the interface. All languages includes future additions. Leave empty to use the site default for everyone. Saved language choices are kept and used again if the language is allowed later.` → `Språk som användarna kan välja för gränssnittet. Alternativet Alla språk omfattar även språk som läggs till senare. Lämna tomt för att använda webbplatsens standardspråk för alla. Sparade språkval behålls och används igen om språket tillåts senare.`
