# JASP R audit — 2027-01-02

Downloaded 29 Swedish R catalogs and scanned 6,360 entries with l10n-lint
and targeted checks for common statistical term confusions. The Prophet R
download timed out in this pass; its separate recent review is archived under
JASP/2026-01-02-prophet-variance. The manifest identifies the scanned snapshots
by checksum. Full catalogs are omitted from this archive.

The initial lint output has 39 missing translations in locked Audit R and
Test Module R, two HTML warnings where the Swedish adds paragraph tags
missing in the source, and six fuzzy BFpack entries. Lint findings require
human review. Four BFpack labels were corrected and verified separately in
JASP/2026-01-02-bfpack-labels. The other fuzzy entries remain for review.
This targeted scan does not establish full semantic correctness.
