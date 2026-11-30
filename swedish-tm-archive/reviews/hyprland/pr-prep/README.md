# Hyprland Swedish localization — PR preparation

A locally prepared, reviewable change for `hyprwm/Hyprland`, targeting `main`.

- Source: `reviews/hyprland/upstream/src/i18n/Engine.cpp`
- Local branch: `codex/hyprland-swedish`
- Commit: `3567a2b05` (`l10n: improve Swedish translations`)
- Base checked: `origin/main` at `f27119f9d896f37d84fdf325e8a361b3f68fd9a9`
- Patch: `swedish-l10n.patch` (relative to the checked `origin/main`)
- Scope: adds Swedish (`sv_SE`) entries for all 36 existing Hyprland UI keys in `src/i18n/Engine.cpp`.

To inspect the prepared commit, open the `upstream` repository on branch `codex/hyprland-swedish`. To apply the patch to another fresh checkout of `main`, run `git apply swedish-l10n.patch` from that checkout's root.

Validation performed: the locale key set was compared with the English key set; variable placeholders, HTML tags, and escaped newline counts were compared; `git diff --check` passed. `l10n-lint` does not support this C++ source file. `clang-format` is not installed in the environment.

No remote branch or PR has been created. Hyprland's `AGENTS.md` reserves all PR and discussion interaction for the user. Before submitting, read the [Hypr AI policy](https://github.com/hyprwm/.github/blob/main/policies/AI_USAGE.md) and [issue and discussion guidelines](https://wiki.hypr.land/contributing-and-debugging/issue-guidelines/).
