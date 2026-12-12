# LMMS live reconciliation checkpoint — 2026-12-12

- Transifex API inventory contains 3,048 main-resource translations.
- Historical line-by-line records cover all 3,048 current IDs.
- All 261 live target differences have now been manually re-reviewed. Two editable targets were improved and read back from Transifex; the third editable difference (order 3044) was reviewed and retained.
- Four differences remain locked because the translations are already marked reviewed in Transifex. Manual review found three recommended corrections (orders 3, 8, 10); API PATCH returned 403 because reviewed translations cannot be altered with this account. Order 7's Swedish-language URL parameter was reviewed and retained. These require someone with reviewer/edit permission to apply the three corrections.
- Archived `lmmsio_old` resource: its three blank rows have reviewed proposals but Transifex does not accept updates to the archived resource.
- Final row audit and PO are in `final-open-items-2026-12-12/`; TMX is saved at the root of `swedish-tm`.
