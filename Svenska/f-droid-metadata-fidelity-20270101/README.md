# F-Droid metadata fidelity review

A length-ratio and numeric comparison across the 792 metadata units identified two summaries for manual correction. The Congress summary included an edition number and author absent from the source. The BusyBox summary omitted the installation and command-line utility information.

The proposed Swedish summaries were uploaded in a full XLIFF as suggestions and independently verified in Weblate. Existing approved translations remain unchanged. The preparation script verifies that only those two units changed.

The changed strings were checked with gettext, l10n-lint, svlang, Hunspell Swedish, Swedish terminology and translation-memory tools. The automated comparison is a screening method and does not prove semantic accuracy of all 792 entries.
