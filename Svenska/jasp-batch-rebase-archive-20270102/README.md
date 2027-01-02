# JASP Swedish localization and PR maintenance — 2027-01-02

Eleven conflicting PRs were rebased locally. manifest.json records original, base and new commits. The patches are diffs against the recorded upstream bases. Git diff --check passed for all eleven; 63 changed R files parsed with R 4.6.1. Full JASP integration tests were not run. No JASP branches were pushed. The shared JASP instructions require approval for each push, PR and merge.

The live Power Weblate Swedish QML catalog had 57 untranslated entries. These matched the previously reviewed catalog by exact Qt context and source. Existing live translations were preserved. The full catalog was uploaded using the Weblate API, and all 57 changes were verified by downloading it again. The API returned one cross-component propagation warning. See power-submission.json.

power-focused.po contains the 57 additions. Msgfmt and l10n-lint passed. Svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology outputs are included for review. Automated findings are advisory and do not establish full semantic correctness. The live Audit and Meta-Analysis snapshots are included for subsequent review; they were not modified.
