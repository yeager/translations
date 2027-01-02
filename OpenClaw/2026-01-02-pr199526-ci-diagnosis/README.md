# OpenClaw PR 199526 — CI diagnosis

PR https://github.com/openclaw/openclaw/pull/199526
Head cca2c798ec972c8b60e385846f544539a90c0daf

The control-ui-i18n job in https://github.com/openclaw/openclaw/actions/runs/53271293271
reported catalog fallback baseline drift. Reproduced locally using the PR
checkout and the pinned TypeScript version. Replacing the Swedish catalog
with its base version produced a byte-identical regenerated baseline.

The generator reported one fallback key across 22 locales:
`chat.queue.resuming` (English: “Resuming queue…”). The checked-in baseline
has an empty fallback map. The Swedish PR changes 121 translations without
changing source strings, aliases or timestamps. No additional PR commit was
made for this baseline failure. The local checkout was sparse, including
all paths read by the catalog generator. A full CI rerun was not performed.

Reproduce in the PR checkout after installing its dependencies:

    pnpm ui:i18n:check

The check stops at baseline drift. The project's suggested sync can produce
additional generated changes. Review those changes and all locale fallbacks
before committing them.
