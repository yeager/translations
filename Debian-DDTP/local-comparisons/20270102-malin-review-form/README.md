# Malin review form verification

The first review now checks the exact live form for an empty reviewer list immediately before the POST and the named Malin receipt afterward. Missing form metadata falls back to the full live queue. Exact text, owner, independent comparison, shared write gate and cooldown remain required. Twenty-five focused tests passed. The running worker loads changes on its next invocation.
