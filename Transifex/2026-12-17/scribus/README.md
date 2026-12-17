# Scribus Swedish Transifex review

Fresh Transifex API inventory on 2026-12-17 contains 8,323 rows in resource `scribus`; all targets are non-empty. Every row still has `reviewed:false` because the authenticated account has translator permissions and cannot set reviewer status. No reviewer flags were changed.

The GitHub backup already held a 2026-12-15 API snapshot and selected-row readbacks, but no full row-by-row review. This pass verified the snapshot has not drifted (0 added/removed/changed rows) and reviewed rows 1–100 in two batches. Eighteen corrections were submitted and individually read back; all 100 rows were live-verified. 8,223 rows remain. The second batch passed msgfmt, l10n-lint, svlang writing rules, and svlang anglicism checks.

Scribus has recent stable and development releases (1.6.7 and 1.7.4 in October 2026), so it meets the 24-month scope.

See `line-review-0001-0050.json`, `batch-0001-0050.sv.po`, and `qa-0001-0050.md` for decisions and checks. `current-rows.json` is the current API snapshot. The TMX on GitHub was checked read-only; `swedish-tm` files were not edited during the ongoing consolidation.
