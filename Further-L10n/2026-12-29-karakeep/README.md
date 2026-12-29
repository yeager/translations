# Karakeep Swedish localization draft

Web and mobile Swedish catalogs are under `proposed/`. The source snapshots
are under `upstream/`. The web English snapshot was refreshed against main
at commit `72f526571c2600be977d24b9a06fb4d465b0851a`. Three new account
blocking strings were added to the draft.

The contextual review focused on missing entries, including list and tag
merging, RSS feeds, OAuth and account settings. The existing Swedish catalog
was retained except where shared wording was corrected. A full semantic review
of every pre-existing entry remains outstanding.

`qa/source-target.tsv` covers all 2,398 source strings. Format validation,
l10n-lint, svlang, svlang consistency, Hunspell and msgfmt reports are in
`qa/`. FOSS termbank candidates are recorded alongside project choices.
Run `python3 qa/check.py` to regenerate the source-target table and format
checks. UI behavior has not been tested.

The project's contribution rules require coordination and personal review.
No PR was opened. These local drafts are not upstream submissions.
