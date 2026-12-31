# F-Droid Swedish project export QA

The project-wide Weblate Swedish ZIP was examined locally. The normalized review corpus contains 2,923 entries or plural forms across seven components. The project statistics reported 3,034 units, which use different counting rules. XML plural groups are flattened in the local corpus, so this is not a unit-for-unit coverage proof. The two verified corrections from the separate Android and metadata uploads are included.

Gettext, l10n-lint, svlang, Hunspell Swedish, Swedish FOSS terminology and Swedish translation memory were run. The lint report contains 10 newline-count errors and 43 warnings. Several newline differences come from wrapping in source strings. They need contextual interpretation. A separate format-token comparison found no differences for the patterns checked.

The Weblate project still has no Swedish files for website posts, docs and pages. Earlier attempts to create them returned HTTP 403. No draft was submitted to those components. The review does not establish manual approval of all entries.
