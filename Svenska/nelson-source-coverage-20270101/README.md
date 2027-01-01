# Nelson – Swedish drafts for upstream source files

The hosted Weblate component uses locale/nelson-en_US.json, which was absent from the checked upstream master revision. The upstream locale directory instead contains separate error and UI files. The source snapshots match the commit in upstream-revision.txt.

The two sv_SE JSON files preserve all 7,664 upstream keys. The draft reuses matching local translations and uses the local Argos model for additional English messages. Reviewed overrides correct identified errors, including unchanged English text and duplicated words. methods.json records the provenance of each unique English message.

These are working drafts. Most unique messages still require semantic review. No upstream or Weblate submission was made. The hosted component's keys cannot be replaced with these differently structured files.

The build checks key coverage and protected formatting tokens. Gettext, l10n-lint, svlang, Hunspell Swedish, Swedish terminology and translation-memory tools were run. The lint report records the remaining warnings. Term and memory matches are suggestions and do not certify meaning.
