# eopkg — live review reconciliation, 2026-12-17

The full 1,325-row Swedish review is archived under `../2026-12-16/eopkg/` with two review passes, 533 confirmed corrections, and 534 saved proposals for source-locked rows. The latest official eopkg release is v6.0.0 (2026-12-06): https://getsol.us/2026/12/eopkg-6/.

A fresh Transifex API fetch still has 1,325 rows. It matches the prior reviewed source and target snapshot with 0 source differences and 0 target differences. There are 412 empty targets; the 534 locked proposals reconcile as 412 empty and 122 still at their previous target. A fresh write probe on row 670 returned HTTP 409 because the related source string remains locked. No write was applied by the probe. The proposals remain saved in the prior review folder for submission if the lock is removed.
