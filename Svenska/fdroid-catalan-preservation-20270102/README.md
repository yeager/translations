# F-Droid website Swedish activation

The open merge request 1688 adds Swedish but drops Catalan from the language
list. The patch here adds Swedish to the current master list while retaining
Catalan. It changes only the production language list.

The GitLab Pages job uses the separate gitlab_ci_languages subset, which
does not include Swedish. The production deployment uses the full list.
The patch has not been applied to the merge request because authenticated
GitLab access was unavailable.
