# Stavnings- och QA-undantag

Crowdins svenska stavningskontroll markerar dessa avsiktliga facktermer och namn i de ändrade strängarna. De har kontrollerats manuellt mot OpenProjects/GitHubs modell- och gränssnittskontext:

- `GitHub-ID`: etablerat produktnamn plus teknisk identifierare; strängen avser GitHub-ID-fältet.
- `Kodförråd`: naturlig svensk term för GitHub repository i integrationsmodellen; Crowdin accepterar inte sammansättningen automatiskt.
- `GitHub-användarnamn`: skiljer användarnamnsfältet från själva inloggningsåtgärden.
- `pull-begäran`, `GitHub-pull-begäran`, `GitHub-pull-begäranden`: konsekvent svensk term för GitHub pull request i attributnamn och pluralmodell.
- `API-nyckel`, `OpenProject`, `OpenProjects`: korrekta tekniska namn och böjning i hjälptexten.
- `webhooken`, `X-Hub-Signature-256`: korrekt fackterm och protokollheader; headern måste bevaras exakt.
- QA:s versalkontroll för `GitHub-ID` och produkt-/protokollnamn är falsk positiv; versalerna är egennamn och teknisk identifierare.

Övriga QA-poster efter uppladdningen är sedan tidigare existerande dubblettförslag och oförändrade stavningsflaggor i komponenten. Ändringarnas förhands-QA gav inga format-, platshållar-, plural- eller interpunktionsfel. `l10n-lint` flaggar tekniskt värde `256` som en numerisk mismatch; värdet måste behållas exakt i HTTP-headern.
