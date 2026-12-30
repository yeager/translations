# Shadow PR 1825

PR 1825 was merged on 2026-12-29. Both corrected Swedish usage strings now use the proper UID/GID placeholders. Upstream subsequently removed the duplicate trailing newlines in commit 1ea545baf984.

The merge commit still contained duplicate newlines, flagged by l10n-lint. The current master versions pass l10n-lint with zero errors and warnings. msgfmt format validation passes for the complete current Swedish catalog. The original PR's CI checks passed.

svlang and Hunspell were run on the usage strings. Hunspell flags technical identifiers. Translation memory and terminology lookup results are in tm.json and terms.json. No follow-up PR was needed because upstream already corrected the remaining issue.
