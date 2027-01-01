# Noark 5 – obligation and markup review

Reviewed the 2,784-entry Norwegian–Swedish snapshot for changes in obligation, recommendation and negation. The 45 mixed “bør”/“ska” matches generally refer to different clauses in the same entry. The additional mandatory-capability match describes permissions and is rendered as “får utföra”. No change was required for these cases.

The one “skal ikke” phrase flagged by the narrow word-order check is rendered “ska dock inte”. Markup tag counts match across the snapshot. See verify.py and report.json for reproducible checks. These patterns cannot detect all semantic errors.

The 46 focused entries were checked with msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS terminology and Swedish TM. Warnings include punctuation differences and technical names. No translations were submitted in this pass.
