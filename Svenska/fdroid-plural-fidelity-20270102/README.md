# F-Droid client – resource and plural checks

Compared the Swedish Weblate snapshot with the English resources in the upstream fdroidclient source checkout. All 492 translatable resource keys matched. English source text matched after normalizing Android escaping and whitespace.

All 14 exported Swedish plural forms preserved their expected formatting arguments. The 485 nonplural entries also preserved their arguments. The notification for saving app details is a progress message in RepoUpdateListener, so the Swedish present tense is appropriate.

The seven plural entries were checked with msgfmt, l10n-lint, svlang, Hunspell, Swedish FOSS terminology and Swedish TM. No changes were submitted. These checks cover resource identity and formatting, and do not establish complete semantic equivalence.
