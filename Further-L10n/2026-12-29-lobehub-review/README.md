# LobeHub Swedish PR review

The existing [Swedish PR](https://github.com/lobehub/lobehub/pull/25853)
was open when checked. This review uses head
`c836ad70da627cd7f918ee29e5673952f0d9c2ce` from the PR branch.
The 60 web catalog pairs are in `en-US/` and `sv-SE/`.
Desktop catalogs and application code are outside this review.

The review identified untranslated discovery and model descriptions,
as well as awkward model descriptions and account credential wording.
`proposed.patch` contains 113 proposed corrections to the PR's Swedish files.
It passed `git apply --check` against the pinned catalog snapshots.
The patch has not been pushed to the PR branch.

`source-target.tsv` covers 27,919 web strings, incorporating the proposed
changes. `review-candidates.tsv` lists remaining heuristic candidates,
including unchanged technical values. This pass focused on clear omissions
and untranslated descriptions. A complete independent linguistic review
remains outstanding.

Run `bash run-qa.sh` to regenerate the format, l10n-lint, svlang,
consistency, Hunspell and gettext reports. Run `python3 term-check.py`
for Swedish FOSS terminology candidates. The l10n-lint report has 3
missing-translation findings for source values that are empty or whitespace,
and 40 warnings. These require contextual interpretation. The svlang
naturalness check also returns findings. UI behavior was not tested.
