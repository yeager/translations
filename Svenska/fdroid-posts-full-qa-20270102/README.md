# F-Droid website posts full-catalog QA

The snapshot contains 4,890 entries. msgfmt passed. l10n-lint checked all
entries with zero errors and 702 warnings, predominantly punctuation
differences. svlang ran on the extracted prose, reporting 97 anglicism
candidates and two writing-rule candidates. Hunspell and Swedish terminology
and translation-memory checks were also run.

The checks are heuristic. Product names, code, Markdown, intentional
repetitions and grammatical differences account for many findings.
The funding.json wording was revised in a subsequent focused review.
The snapshot predates that revision. Full semantic review remains incomplete.

The extracted prose input is excluded from this archive after a secret-scanner
match. It is retained locally with restricted permissions. The reports and
scripts are included. Run prepare.py locally to recreate the input.
