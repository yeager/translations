# Peach remaining component QA

Live Swedish PO exports for navigation, cleanup, follow, manage, onboarding, shell, CLI and dev were checked with msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and Swedish TM.

All msgfmt checks passed. l10n-lint reported 29 errors in dev and zero errors in the other seven components. The dev errors comprise 28 escaped-character count mismatches and one Python-format mismatch. Several descriptions have different paragraph wrapping. The errors need contextual review before any edits. Other warnings include Chinese-to-Swedish length and punctuation differences.

No translations were submitted during this QA pass. See summary.json and each component's reports. Glossary TBX is handled separately.
