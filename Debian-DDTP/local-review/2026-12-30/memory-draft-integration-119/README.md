# Translation-memory draft integration

The semantic worker now considers exact-memory suggestions alongside local and Ubuntu drafts. All candidates still pass source validation, two model comparisons and five-tool QA before staging.

Four unit tests passed. A read-only scan found 2,811 eligible memory variants. The currently running worker loads the change on its next invocation.
