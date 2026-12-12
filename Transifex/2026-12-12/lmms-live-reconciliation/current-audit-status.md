# LMMS live reconciliation checkpoint — 2026-12-12

- Fresh Transifex API inventory: 3,048 main-resource translations, zero empty targets, 19 already flagged reviewed, and zero proofread flags.
- Historical line-by-line records cover 3,047 current IDs. The missing row at API order 801, `Digital Saw wave` → `Digital sågtandsvåg`, was manually checked and added.
- The current live re-review found 261 old-target differences. Nine editable LOMM entries (orders 579–605) have now been manually re-reviewed against source code; their live Swedish targets were verified and the existing TMX is synchronized. 252 differences remain: 248 editable and 4 locked already-reviewed entries.
- No stale target was copied over live text automatically. Each remaining difference needs review against current source/context.
- Archived `lmmsio_old` resource: its three blank rows have manually reviewed translation proposals, but Transifex marks the resource as archived and non-accepting. They are backed up separately; they are not reported as uploaded.
