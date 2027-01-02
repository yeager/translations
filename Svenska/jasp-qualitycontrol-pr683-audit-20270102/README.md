# JASP Quality Control PR 683

The failed CI run expected the historical English wording with “(s)” in three protected tests. The local compatibility fix restores that fallback while retaining ngettext entries for Swedish plural translations. No protected tests or generated translation files were edited.

Local commit bd581fd94e690d6e5b33bdba2b98d7bcd5c85599 is on fix/quality-control-plural-compat in jasp-qualitycontrol-pr683-local-20270102. The patch also increments the development patch version and adds a NEWS entry.

An isolated R 4.6.1 check found 12 mismatches before the fix and zero afterward. R's xgettext2pot extracted both plural entries. With a temporary Swedish fixture and sv_SE.UTF-8, ngettext returned distinct forms for 1 and 15. git diff --check passed.

The full JASP suite was not run. The module checkout lacks its .agents setup and the full JASP environment. The shared JASP instructions require explicit approval for each push. No push was made.
