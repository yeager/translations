# Homepage Swedish local review

This AI-assisted local draft covers `public/locales/sv/common.json`,
based on upstream dev commit `ebe8c3f0836651c592057bdf89e254f8ef5cd3b3`.
Both source snapshots were compared with the pinned upstream tree.

Contextual passes covered all 967 source and target pairs. The second pass
used widget implementations to check labels for DNS queries, missing media,
DHCP leases and duration formatting. Changes are recorded in
`context-pass-2.tsv` and `context-pass-2.py`. Ambiguous labels still benefit
from independent linguistic review and rendered UI checks.

`qa/` contains format, l10n-lint, svlang, consistency, Hunspell and msgfmt
reports. `terminology.tsv` and the termbank matches document terminology
choices. Run `bash qa/run.sh` to regenerate the checks. The svlang
naturalness command returns a nonzero status for heuristic findings.
The UI was not tested.

The project prohibits agent-submitted PRs and predominantly AI-derived
contributions. No PR was opened. This archive is for the user's review.

The third pass changes the labels on the resources and Glances uptime
widgets to “Upptid”. Their values display elapsed runtime. The live source
comparison is reproducible with `python3 check-live.py`.
