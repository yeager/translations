# LMMS row coverage audit

- Current resource: 3,048 rows.
- 41 row-review manifests contain 3,049 records and 3,047 unique resource string IDs.
- One additional reviewed row, API order 801 (`Digital Saw wave`), is recorded in the existing 761–810 review ledger. A fresh Transifex API readback returned `Digital sågtandsvåg`. Effective coverage: 3,048/3,048 IDs.
- Duplicate manifest IDs: API orders 161 and 1041; both pairs have identical source, context, and target text.
- API verified receipt entries across reviewed blocks: 951 unique IDs, including two new readback-verified changes in rows 0–39.
- Four corrections to entries already marked reviewed remain proposals. Transifex returned HTTP 403 for those entries; the account has translator permissions.
- No reviewer or proofread flags were modified in order to bypass these permissions.
