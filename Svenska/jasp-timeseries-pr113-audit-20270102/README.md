# JASP Time Series PR 113

The local branch in jasp-timeseries-pr113-local-20270102 was rebased onto upstream master 7a8cbdec. The only conflict was the DESCRIPTION patch version. Upstream had incremented it from 0.96.3.2 to 0.96.3.3, so the three existing commits now end at 0.96.3.6.

The rebased R files, QML form and tests match the previous PR head byte for byte. The changes from upstream's generated translation files were retained. All three modified R files parsed with R 4.6.1 and git diff --check passed.

The full JASP suite and runtime UI were not run. The module checkout lacks the full JASP environment. The shared JASP instructions require explicit approval for each push. No push was made.

rebased.patch contains the local series, and head.txt records the new head.
