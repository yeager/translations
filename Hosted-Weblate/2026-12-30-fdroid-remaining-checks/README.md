# F-Droid Swedish remaining checks

Three translations were improved through the Weblate API and verified by reading them back. The server string now uses the lowercase protocol name and restores the missing closing quote around the placeholder. The upstream Python source itself contains an unmatched quote. The translation retains the placeholder and semicolon.

A fresh has:check query found zero fdroidserver entries and two fdroiddata entries. Both remaining entries match check:multiple_capital. The translations use the proper spellings MythTV and libGDX. Weblate flags consecutive capitals in these names because the English sources use different capitalization. No checks were suppressed.

l10n-lint and msgfmt passed on the three-entry review catalog. svlang, Hunspell, local Swedish TMX and the FOSS terminology bank were used for supporting checks. The results do not establish maintainer approval.
