# Noark Swedish catalog audit

Live Weblate export of 2,784 Norwegian-to-Swedish entries.
The glossary component is empty. The PO is a separate component.

Format checks included msgfmt, l10n-lint, XML tag counts and the structure
and attributes of the encoded XML example. Numeric differences were
examined in context and reflect spelled-out numbers or dates. The catalog
also ran through svlang, Hunspell, Swedish FOSS terminology and translation
memory. Lint reported 0 errors and 76 warnings. Most warnings concern
punctuation or Swedish percentage spacing. Language-tool hits include
Norwegian schema identifiers and XML. Targeted review checked polarity,
requirement wording and numeric differences. This does not establish a
complete semantic review of every passage. No live changes were submitted.
