# Discourse Core latest: batch 13 — onboarding och gränssnittsspråk

- 18 nya strängar radgranskades mot färsk källa och kontext från Crowdin API. Alla saknade svensk översättning; samtliga förslag skickades upp och återlästes.
- `prompt` återges som `instruktion` i gränssnittet; MCP-, Discourse- och verktygsidentifierare bevarades. HTML-länken och samtliga tre platshållare i prompten kontrollerades exakt.
- Svenska TM-arkivet gav inga exakta träffar. `msgfmt`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler` och anpassade format-/platshållarkontroller passerade. Hunspell/Crowdin QA markerade bara dokumenterade tekniska namn, produktnamn och kodidentifierare; se `batch-013-hunspell-exceptions.txt`.
- Underlag och API-kvitton finns med prefixet `batch-013`.
