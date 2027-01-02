# F-Droid website source extraction review

At upstream commit d191fea4ff34483ce4526d756d414e59dca4826c, the
checked-in POT files still matched the Weblate-aligned Swedish drafts.
Re-extracting Markdown with po4a 0.74 and the project's tools/i18n.sh rules
found 13 new and 22 removed documentation keys. Pages and posts had no
key differences. The project excludes recent TWIF posts from extraction.

The source-aligned docs draft contains 2,030 entries. Ten new prose entries
were translated and three code examples were preserved verbatim. Existing
matching translations were retained. Run build.py to reproduce from the
included prior draft and extracted POT. extract.py creates the po4a
configuration for a checkout at the path recorded in that script.

Msgfmt, l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS
Terminology were run. Focused lint found no errors or warnings. The
source-aligned draft has not been uploaded. Weblate still uses the
checked-in source keys and its Swedish targets have not been created.
The existing upload timer continues to handle the Weblate-aligned drafts.
