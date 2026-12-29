# Homepage Swedish local review

This is an AI-assisted local draft for `public/locales/sv/common.json`,
based on upstream dev commit `ebe8c3f0836651c592057bdf89e254f8ef5cd3b3`.
Both English and Swedish snapshots matched upstream when checked.

The review corrected recurring mistranslations in status labels, networking,
weather, storage and other widgets. Contextual exceptions and interpolation
are recorded in `context-review.py`. The source-target table covers all 967
entries. Further independent linguistic review is needed, especially for
widget-specific terminology and ambiguous labels.

The project explicitly prohibits agent-submitted PRs and predominantly
AI-derived contributions. No PR was opened. This archive records the
AI-assisted work for the user and is not an upstream submission.

`qa/` contains format, l10n-lint, svlang, consistency, Hunspell and msgfmt
reports. `terminology.tsv` and the FOSS termbank matches document terminology
choices. Run `python3 qa/check.py` to regenerate the comparison and format
checks. Automated checks cannot establish semantic correctness. The UI was
not tested.
