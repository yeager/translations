# Offline promotion scheduling

Promotion now bounds each invocation to its configured probe budget, prioritizes known description IDs while retaining discovery slots, and flags held or out-of-scope sources before network lookups. The shared write rate limit is unchanged.

Validation: 17 offline promotion and watchdog tests passed. This change does not establish publication or independent review.
