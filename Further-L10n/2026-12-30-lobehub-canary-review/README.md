# LobeHub Swedish review, 30 December 2026

Compared the existing Swedish PR against the English canary catalog at
aeac7f86367bcc63f289e92889928cb799eb8a6c. The worklist records 645 added
and 18 changed English entries, with Swedish text reviewed in context.
It also records 490 removed entries, retained for audit only.

The worklist is a local review artifact. It is not a complete replacement
locale or a submission to PR 25853. Unchanged strings outside this diff
were not reviewed in this pass. UI context was inferred from keys and
English text where source-level context was unavailable.

## Validation

- l10n-lint with terminology reported zero errors and warnings.
- Placeholder and tag multisets matched for all 663 reviewed entries.
- msgfmt and svlang consistency passed. Swedish writing rules reported no issues.
- svlang naturalness and anglicism checks produced heuristic findings.
  The two anglicism hits referred to a placeholder and a filesystem path.
- hunspell reported 65 distinct tokens, including placeholders, names and
  technical terms. These require contextual interpretation.
- The Swedish FOSS term bank was searched for source terms. The matches
  are candidates, not mandatory replacements. For example, engine
  refers to an agent execution engine here.
- Exact source matches were compared against 15 root Swedish TMX memories.
  Alternatives are recorded in qa/tm-reviewed-comparison.tsv and can
  reflect different product contexts.

The existing PR remains a separate draft. No changes were pushed to it.
