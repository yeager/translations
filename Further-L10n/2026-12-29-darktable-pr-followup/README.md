# Darktable – kontroll av inskickad svensk PR

[PR 23660](https://github.com/darktable-org/darktable/pull/23660) var öppen och sammanfogningsbar vid kontrollen. Den lokala revisionen motsvarade PR:ns aktuella huvudrevision. GitHubs PO-kontroll passerade.

40 ändrade poster jämfördes med PR:ns bas. Den lokala granskade arbetsfilen hade samma måltexter som PR:n för gemensamma aktiva poster. Ingen ytterligare push behövdes. Se swedish.patch, changes.json och pr-state.json.

Msgfmt och git diff --check passerade. L10n-lint gav noll fel och en varning. Svlang, svengelska, hunspell-sv, terminologibanken och översättningsminnet användes som stöd. Facktermer och kodfragment ger utslag i ordlistan. Fullständig manuell granskning av hela katalogen är inte styrkt.
