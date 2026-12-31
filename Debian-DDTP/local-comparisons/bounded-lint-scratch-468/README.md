# Bounded DDTP lint

Lint catalogs use workspace disk scratch to avoid the RAM filesystem quota. Catalogs are processed in chunks of 500 and mapped back to packages. Reports are written atomically. Reuse requires the exact batch hash and current linter revision. Three tests passed. This is advisory QA, not translation approval.
