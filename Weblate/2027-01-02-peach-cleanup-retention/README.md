# Peach cleanup – Swedish review

Reviewed the 398-entry live cleanup catalog, focusing on deletion and
retention receipts. Three labels were clarified. In particular, the
orphan-record receipt now says that records were retained for files
that reappeared. The source code confirms this receipt is appended to
the completed purge count.

cleanup.candidate.json is the complete Swedish file. Keys and all existing
interpolation tokens were preserved. One English label lacks a count
present in Swedish; the upstream UI supplies that count in its summary.
Msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and Swedish TM
checks ran. The full lint report contains warnings requiring context.
The live file was unchanged at the final comparison. Browser upload and
readback remain pending.
