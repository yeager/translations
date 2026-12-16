# Django core Swedish review — 2026-12-16

## Scope and completion

- Transifex project `o:django:p:django`, language `l:sv`, 13 resources.
- Every one of the 944 active translation rows was read and reviewed in source/context; 0 empty targets; 0 skipped rows. Full decisions are recorded in `reviewed-rows.json`.
- 32 corrections proposed. 31 now match the proposed wording in individual API readbacks (12 submitted in this pass; 19 had already been applied by the initial bulk request).
- 1 correction remains blocked because Transifex marks it reviewed and the current API account cannot change reviewed translations. Row(s): 720.

## Quality checks

- `msgfmt --check`: passed, no diagnostics.
- `l10n-lint`: 944 entries, 0 errors, 53 warnings; no blocking errors. Findings were reviewed. Sentence-final punctuation findings remaining are localized date/time abbreviation cases; English `a.m.` and month abbreviations use Swedish-localized formatting in the target.
- `svlang check`: naturalness 10.0/10; 0 anglicisms. Script-rule flags and rare-token flags were inspected in context; most are code identifiers, placeholders, dates, language names and technical vocabulary.
- Placeholder comparison: 0 mismatches across all rows/forms. Plural forms and HTML/code content were retained.
- Terminal punctuation was checked against source. Extra target periods were removed where the source has no final mark; justified localization exceptions were retained.

## Files

- `current-rows.json`: API snapshot for all 944 rows.
- `reviewed-rows.json`: full reviewed target state, row-level decisions and submission status.
- `proposed-changes.json`: 32 row-by-row corrections with before/after/reason.
- `api-readback.json`: per-row Transifex readback and blocked-row details.
- `reviewed.sv.po`: complete reviewed catalog with updated PO header.
- `l10n-lint-final.json`, `svlang-final.txt`, `svlang-anglicisms-final.txt`, `msgfmt-final.txt`: QA outputs.
