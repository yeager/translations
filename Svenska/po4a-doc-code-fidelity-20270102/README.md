# po4a Swedish documentation code-fidelity review

Reviewed the live 1,479-entry documentation catalog against the Perl source.
Two translations were corrected and the full PO was submitted. Both edits
were verified by a fresh export.

The XML unwrap_attributes option controls line wrapping of attribute values.
The YAML Front Matter explanation now describes a horizontal line and
three hyphens instead of a ruler. Source references are Xml.pm and Text.pm
at mquinson/po4a revision fb30d9a7859cba7f145fd85080e13d22d5978e9d.

The source and translated ASCII diagram intentionally use localized labels.
The matching prose uses the same translated labels. Lint misinterprets the
curly-brace diagram labels as Python format placeholders. These are not
runtime substitutions. File paths and command-line flags were checked.

Msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and translation
memory were run. Focused lint passed with no errors or warnings. Hunspell
flagged the inflected technical word radbryts. Gitleaks was run before
archiving. This review does not certify every passage semantically.
