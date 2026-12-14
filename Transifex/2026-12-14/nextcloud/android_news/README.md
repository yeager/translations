# Nextcloud News for Android — Swedish review

- Transifex resource: `o:nextcloud:p:nextcloud:r:android-news`
- Review date: 2026-12-14
- Source rows reviewed individually: 225/225
- Final target strings: 225/225 non-empty
- Targets changed from the initial API snapshot: 74
- Targets retained after review: 151
- Exact API readback: all 225 final rows; every update was read back after writing
- Transifex `reviewed` / `proofread` flags in the API snapshot: 0 / 0

This backup separates manual row review from Transifex's reviewer flags. The API
snapshot reports no flagged rows; this record does not claim that those flags
were set. `android-news-row-review.json` records the source, before/after target,
decision, and note for each resource row. `android-news-reviewed.tmx` contains
one bilingual unit per string form, including separate singular and plural
units. `android-news-reviewed.sv.po` is the Swedish gettext export used for
format and language-tool checks.

The official project release page identifies 0.9.9.97 as the latest release,
published on 2026-11-02, so the project meets the active 24-month release
window. The source strings were checked against the Android resource XML at
`source-strings.xml`.

## QA

- `msgfmt --check`: passes; 225 translated messages.
- `l10n-lint`: no errors. One warning remains for the source-matching `:(`
  emoticon in “Something went wrong :(”; this is an intentional false positive
  for the Swedish whitespace rule.
- `svlang skrivregler`: same intentional emoticon false positive.
- Hunspell unknowns are logged in `hunspell-unknown.txt`; these are mainly
  product names, abbreviations, and compounds. They were not added to the
  dictionary without independent verification.
- TM and terminology cross-checks included the canonical “Spola framåt” for
  “Forward” and the established FOSS term “Detaljvy” for “Detail View”.

## Evidence files

- `android-news-before.json`: initial resource snapshot.
- `android-news-live.json`: full final API readback.
- `android-news-row-review.json` / `.tsv`: per-row decisions.
- `android-news-reviewed.sv.po` / `.tmx`: reviewed deliverables.
- `batch*-review-receipt.json`: update and exact-readback receipts.
- `source-strings.xml`: upstream Android strings used for UI context.
- `release-evidence.json`: official release URL and date.
- `l10n-lint.txt`, `svlang-*.txt`, `hunspell-*.txt`: review-tool output.
