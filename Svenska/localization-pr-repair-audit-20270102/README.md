# Swedish localization PR repairs

The open PR audit found a DCO failure in Tailscale Android 906 and an OpenClaw generated catalog baseline failure. Tailscale's two unsigned author commits were rewritten with matching sign-offs. The resulting tree is identical. DCO passed after the update. The separate issuebot check still requests a real tracking issue.

OpenClaw 199526 and 199519 were rebased onto upstream 88c7df8d. The source-matched changes were reapplied to the latest Swedish resources, with other languages preserved. The new CI runs were queued at the last check. Their final results are unverified.

The associated prepare scripts, changes, refs and publication records are included. Focused Swedish validation covers 127 entries. l10n-lint and svlang writing rules passed. Svlang flagged one use of plugin for contextual review. Hunspell and terminology/TM checks were also run.
