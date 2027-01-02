# F-Droid Swedish website Markdown

Po4a 0.74 rendered 42 documentation pages, 10 pages and 188 posts from the
reviewed Swedish catalogs against upstream commit
d191fea4ff34483ce4526d756d414e59dca4826c. All 240 files were reported as
100% translated by po4a. Recent TWIF posts are excluded by the project's
extraction rules. Liquid expressions match the source after normalizing
whitespace, and every rendered file has front matter.

The source-aligned docs catalog and Weblate-aligned pages/posts drafts are
used. No files were uploaded to Weblate or merged upstream. This does not
verify a complete Jekyll build or deployment. The existing website activation
merge request remains a draft.

Gitleaks flagged one public certificate fingerprint in a quoted upstream
build log. The 64-character hexadecimal value is identical to the source
and is not an API credential. No other findings were reported.

render.py and validate.py use the local checkout and po4a paths documented
in the scripts. The source catalogs are archived separately under
F-Droid/2027-01-02-website-source-review and the earlier Weblate draft archive.
