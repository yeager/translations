# Home Assistant Core Swedish new strings — 2026-12-14

Reviewed and completed 425 new empty Swedish segments that appeared after the 2026-12-10 full active-key snapshot. Existing strings were not changed. The 24 older empty Swedish entries without usable source text remain untouched.

## Review and validation

- Translation source and current Swedish target IDs checked per key before writing.
- 425/425 translations updated through Lokalise API and read back exactly.
- 425/425 have `is_untranslated=0` and `is_unverified=false`.
- `msgfmt`: 425 translated messages; valid PO.
- `l10n-lint --language sv --terminology`: 0 errors; 14 end punctuation warnings (English sources have no final punctuation, while natural Swedish sentences do). No source/target placeholder or inline code/newline parity mismatches.
- `svlang svengelska`: no anglicisms found.
- `svlang skrivregler`: no writing-rule findings.
- Hunspell Swedish (`sv_SE`): remaining 49 unique tokens manually checked; product names, API/protocol terms, identifiers, and valid compounds. No unreviewed spelling errors.
- Exact-match check against the prior reviewed HA Core snapshot: 90 unique exact source/target matches reused; 41 sources had ambiguous historical variants and were reviewed in current integration context; 294 had no prior exact match. Key semantics for Kostal energy yield, own-consumption rate, battery threshold, and self-sufficiency were checked against current Home Assistant integration documentation.
- TMX parses as valid XML and contains 425 reviewed source/target pairs.

See `terminology-review.md` for term decisions, `l10n-lint.json`, `placeholder-markup-check.json`, `hunspell-unknown.txt`, `svlang-*.txt`, `api-readbacks.json`, and the complete pre-update key/source snapshots.
