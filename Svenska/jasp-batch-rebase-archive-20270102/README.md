# JASP Swedish localization and PR maintenance — 2027-01-02

Eleven conflicting PRs were rebased locally. manifest.json records original, base and new commits. The patches are diffs against the recorded upstream bases. Git diff --check passed for all eleven; 63 changed R files parsed with R 4.6.1. Full JASP integration tests were not run. No JASP branches were pushed. The shared JASP instructions require approval for each push, PR and merge.

The live Power Weblate Swedish QML catalog had 57 untranslated entries. These matched the previously reviewed catalog by exact Qt context and source. Existing live translations were preserved. The full catalog was uploaded using the Weblate API, and all 57 changes were verified by downloading it again. The API returned one cross-component propagation warning. See power-submission.json.

power-focused.po contains the 57 additions. Msgfmt and l10n-lint passed. Svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology outputs are included for review. Automated findings are advisory and do not establish full semantic correctness. The live Audit and Meta-Analysis snapshots are included for subsequent review; they were not modified.

## Audit and Meta-Analysis submissions

Audit had 105 untranslated QML entries and Meta-Analysis initially had 283. After refreshing the live catalog, two Meta-Analysis entries had already been translated. The remaining 281 were submitted. All 105 Audit and 281 Meta-Analysis changes were verified by downloading the live catalogs after import. Existing translations were retained.

Focused catalogs were checked with msgfmt, l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology. Lint reported zero errors and warnings on the final focused catalogs. Dictionary and terminology matches are advisory. The source-to-target mapping for Meta-Analysis is in prepare-meta.py. The submission helper refuses to overwrite a changed live catalog.

## Summary Statistics

A further 152 missing QML translations were prepared and checked with the same tools. Weblate rejected the upload with HTTP 403 because the translation is locked. The candidate and checks are archived for later review and submission. No live changes were confirmed for this component. The live inventory lists 79 JASP components, including endpoints that returned errors for Swedish.

## Additional verified QML submissions

Survival 81, Robust 57, Process 53, Factor 52 and Reliability 62 Swedish entries were submitted and verified by re-downloading each live catalog. Existing live translations were preserved. All 305 focused entries passed l10n-lint with zero errors and warnings. Msgfmt, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology were also run. The scripts and results are included. Automated checks do not replace runtime or expert review.

## R message catalogs

Meta-Analysis and Regression R messages were reviewed for statistical terminology, HTML and format arguments. Concurrent Weblate propagation filled some entries before submission. Four Meta-Analysis plural entries and one Regression plural entry initially remained empty because ordinary msgstr verification does not cover msgstr[n]. These were corrected and both forms verified using fix-plurals.py. The source Regression Plot entry has the unusual plural source Partial Regression Plot; the proposed forms preserve that distinction.

Audit R has 32 remaining proposed messages. Weblate rejected the upload with HTTP 403 because the translation is locked. The candidate is archived. All 213 originally focused R messages passed l10n-lint after corrections, and the format token check passed. Plural verification is recorded separately in the plural result files.

## Further JASP catalogs

Predictive Analytics 126 Swedish entries were prepared and checked, but Weblate returned HTTP 403 (locked). Summary Statistics QML and Audit R remain locked on retry. Summary Statistics R (7) and BFpack R (2) were verified live. BAIN R had four remaining proposed entries after concurrent propagation. Its upload returned a task handle, but subsequent polling returned 503 or completed=false with progress 0. A live file check still showed zero of the four changes. The task subsequently completed and all four values were verified live.
