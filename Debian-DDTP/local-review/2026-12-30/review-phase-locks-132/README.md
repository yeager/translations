# Review phase locks

Read-only model comparison and serialized per-account DDTSS review application now use separate locks. This allows completed comparisons to drain while inference continues. Two lock tests passed. Live review still checks exact source, candidate, account and review count.
