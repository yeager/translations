# Widelands Promotional Material — Swedish review

- Manually reviewed: 72/72 rows across 5 resources.
- Swedish targets were empty on the captured live snapshot for all 72 rows, despite Transifex reporting `reviewed=true` and `finalized=true` on those rows.
- Transifex API write probe for order 1 returned HTTP 409: “Resource translation cannot be modified, because the related source string is locked”. No live change was accepted; translations are saved in the reviewed PO and TMX for an authorized import/unlock.
- Four repeated description/tag rows reuse the earlier verified translation in this project; they are still separately represented by their Transifex IDs.
- `msgfmt --check` passes. `l10n-lint`: 0 errors, 0 warnings; one info notes that the official title “Widelands Build 20” is retained unchanged. Hunspell flags listed terms/proper names; Swedish compounds and product names were reviewed contextually.
- `review.json` preserves each row’s previous live target and Transifex status; manual review is recorded separately from Transifex reviewer status.
