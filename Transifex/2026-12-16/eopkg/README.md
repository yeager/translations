# eopkg Swedish review (2026-12-16)

- 533 unique Swedish translation corrections are confirmed by Transifex API readback and included in `verified-translations.tmx`.
- The TMX is also stored at the root of `yeager/swedish-tm` as `sv-transifex-eopkg-row-review-20261216.tmx`; reviewed corrections overwrite stale targets for the same translation ID.
- 534 additional proposals are blocked by Transifex source locks and are kept in `blocked-proposals.json`, separate from the verified TM.
- The live inventory contains 1,325 rows, including 412 empty Swedish targets. Exact-source matches reuse reviewed translations from the other eopkg resource where appropriate.
- `reviewed-rows.json`, `reviewed-fixes.json`, and `review-completion.json` preserve the row-by-row audit trail and API readbacks.
