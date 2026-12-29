# Karakeep Swedish localization draft

Web and mobile Swedish catalogs are under `proposed/`. Source snapshots
are under `upstream/`. The source was refreshed against main at commit
`72f526571c2600be977d24b9a06fb4d465b0851a`.

Contextual passes covered the web and mobile source and target pairs.
Corrections include list permissions, destructive-action warnings, search
operators, parent lists and consistent terminology for highlights and refetching.
The pass scripts and TSV files record the edits. Some entries were assessed
from their text without exercising the UI. No independent reviewer has approved
the catalog.

`qa/source-target.tsv` covers all 2,398 source strings. Format validation,
l10n-lint, svlang, svlang consistency, Hunspell and msgfmt reports are in
`qa/`. FOSS termbank candidates are recorded alongside project choices.
Run `bash qa/run.sh` to regenerate the reports. Spell-check and naturalness
findings require contextual interpretation. UI behavior has not been tested.

The project's contribution rules require coordination and personal review.
No PR was opened. These local drafts are not upstream submissions.
