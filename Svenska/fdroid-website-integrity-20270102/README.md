# F-Droid website Swedish integrity review

Checked all 7,199 draft entries for Markdown links, inline code, command-line flags and fenced code blocks. No Markdown link targets or fenced code bodies differed under the checker, which ignores comment-only lines and trailing inline comments.

Three inline-code differences were reviewed. “3 × number of operations” is explanatory text, and the Android buttons “Install” and “Open” were localized as “Installera” and “Öppna”. The sole apparent missing flag, --GitHub, is a signature on a translated quote.

The public GitLab API reports MR 1688 open and draft, with successful pipelines. The production languages list in the MR adds sv. The separate gitlab_ci_languages subset controls the Pages preview and is unchanged. No merge or deployment was performed.

The checker is a structural heuristic and does not establish full semantic correctness.
