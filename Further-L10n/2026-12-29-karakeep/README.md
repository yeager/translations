# Karakeep Swedish localization draft

Web and mobile Swedish catalogs are under `proposed/`. Source snapshots
are under `upstream/`. The source was refreshed against main at commit
`d4aec8deb0449111537bbe4cd77b961ac7274cfa`.

Contextual passes covered the web and mobile source and target pairs.
Corrections include list permissions, destructive-action warnings, search
operators, parent lists and consistent terminology for highlights and refetching.
The pass scripts and TSV files record the edits. Some entries were assessed
from their text without exercising the UI. No independent reviewer has approved
the catalog.

`qa/source-target.tsv` covers all 2,456 source strings. Format validation,
l10n-lint, svlang, svlang consistency, Hunspell and msgfmt reports are in
`qa/`. FOSS termbank candidates are recorded alongside project choices.
Run `bash qa/run.sh` to regenerate the reports. Spell-check and naturalness
findings require contextual interpretation. UI behavior has not been tested.

The project's contribution rules require coordination and personal review.
No PR was opened. These local drafts are not upstream submissions.

The refresh adds 45 onboarding and bookmark-limit strings, recorded in `refresh-20261229.tsv`. Earlier local corrections were retained.

The shared onboarding text was checked against both onboarding dialogs.
The smart-list example now retains the source's literal #ramen filter.
Run `python3 context-pass-6.py` to reapply this correction.

The latest refresh added 12 web strings and one mobile string. See
refresh-context-20261229.tsv and context-pass-7.tsv. All four source and
Swedish snapshot files were compared to the pinned upstream revision.
The translation-memory results are in qa/tm.json. No PR was opened.
