# JASP Time Series localization review

[PR 113](https://github.com/jasp-stats/jaspTimeSeries/pull/113) conflicts with upstream in DESCRIPTION only. The local merge 81b316bf13790a9ab3975cd35f34c574b09b8c7a retains the PR's 0.96.3.6 version over upstream's 0.96.3.3. The patch records the complete proposed diff against the fetched upstream master.

Reviewed the forecast warning, spectral axis labels, stationarity test labels and seasonal QML placeholder. The generated translation files were left to upstream's translation workflow. Git diff --check passed.

This checkout lacks the JASP .agents setup and Rscript is unavailable, so the required R/JASP test suite was not run. The merge remains local. The shared JASP instructions require explicit approval for each push.
