# Strata svensk lokalisering – pågående granskning

[PR 10838](https://github.com/Niko1221/Strata/pull/10838) har konflikt med upstream. Ingen ändring har skickats till PR:en i denna granskning.

Upstream har nu 23 katalogfamiljer. Den befintliga svenska grenen saknar 2 779 poster, har 187 föråldrade nycklar och 7 ändrade engelska källtexter. En platshållare saknades dessutom i en svensk text. Lokala förslag till konfliktlösning och korrigeringar finns i proposed-partial.patch. De behöver kompletteras med de saknade svenska katalogerna innan de kan publiceras.

Automatiska tester omfattade msgfmt, l10n-lint, svlang, hunspell, svensk termbank och översättningsminne. l10n-lint gav 0 fel och 55 varningar för de befintliga posterna. Rapporten omfattar inte de saknade posterna. Manuella stickprov av lokal maskinöversättning visade betydelsefel, så dessa förslag användes inte i patchen.

PR:ens ursprungliga version och upstream kan återskapas med refs.json och skripten. Den partiella patchen är arbetsmaterial och har inte byggts som en komplett applikation.
