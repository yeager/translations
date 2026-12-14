# TM and duplicate-work check

- Reused the complete 2026-10-11 Game Setup GUI PO as the line-by-line baseline. Exact source coverage and target equality counts are recorded in `review.json`.
- Cross-checked `%(number)s relics` against the previously reviewed 0 A.D. UI translations; *reliker* is already the established Swedish term. The placeholders in the four new strings were preserved and validated by `l10n-lint`.
- Reviewed the changed source/target pairs only; unchanged rows were not translated again.
- No new HA/MA TMX update applies to this 0 A.D. resource.
