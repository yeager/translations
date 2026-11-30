# QA-granskning

- `msgfmt --check --check-format`: godkänd.
- `l10n-lint --language sv --reference source.pot`: 0 fel/varningar.
- `svlang svengelska` efter borttagning av kända produktnamn, URL:er och platshållare: inga anglicismer. Full PO-körning flaggade ordet `issues` enbart inuti det oförändrade URL-sökvägssegmentet `/jira/issues/webhook`.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållare, Markdown-länksyntax och URL jämfördes exakt med källan. Inga HTML-taggar eller acceleratorer finns. Inga tre identiska bokstäver i följd.
- Hunspell-flaggor (`-ärende`, `-ärenden`, `-nyckel`, `-instansen`, `-insticksmodulen`, `-meny`) är svensk böjning/sammansättning. `title`, `issueKey` och `errors` är oförändrade variabelnamn.
- Swedish TM: exakta sökningar efter ärendetyp, ärendenyckel, gillamarkering, webhook, slutning och loggning gav inga relevanta träffar. `Fortsätt` var befintligt exakt TM-förslag men avvisades i knappkontexten eftersom knappen bara stänger dialogen; `Klart` har lagts till.
- Crowdin QA efter uppladdning: 24 godkända, 11 stavningsflaggor. Samtliga 11 gäller produktnamn eller svenska tekniska sammansättningar (Jira-ärende, Jira-meny, Jira-API, Jira-instansen, Jira-insticksmodulen, Discourse och API-nyckel).
- Två äldre `Fortsätt`-förslag från en annan översättare kunde inte tas bort (Crowdin svarade 403). Korrekt `Klart`-förslag finns för båda; godkännanden ändrades inte.
