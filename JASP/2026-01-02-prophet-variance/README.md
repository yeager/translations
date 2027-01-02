# JASP Prophet R residual variance

Corrected three Swedish labels that rendered variance as standard deviation.
The English strings and symbols are preserved, including σ². The labels occur
in R/prophet.R in https://github.com/jasp-stats/jaspProphet.

The first upload used Weblate's ignore-conflicts mode and skipped all entries.
A focused upload using replace-translated then updated all three; a fresh
download verified the values. Approved translations were not overridden.

Msgfmt and l10n-lint passed without warnings. Svlang, Hunspell Swedish,
Swedish TM and Swedish FOSS Terminology were run. Gitleaks was run before
archiving. Automated checks supplement the terminology review.
