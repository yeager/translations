# Dockge Swedish localization review

The local Swedish draft contains all 150 keys from upstream master
`0329dabb5003f206d4fd9f7403a6af26d7138497`. The English and Swedish upstream
files matched the current remote files when checked. The revised catalog is
`proposed/frontend/src/lang/sv-SE.json`.

Dockge uses [Weblate](https://weblate.kuma.pet/projects/dockge/dockge/sv/).
The instance required authentication for both API and browser access.
No authenticated credential was available, so this draft has not been
submitted. No translation PR was opened.

## Review and validation

The source-target table and terminology choices are in `qa/source-target.tsv`
and `terminology.tsv`. Contextual edits include the console safety warnings,
authentication and stack controls. FOSS termbank alternatives are recorded in
`qa/termbank-matches.tsv`.

Run `python3 qa/check.py` from this directory to validate keys and
placeholders and regenerate the comparison table and validation PO. Reports
also include l10n-lint, svlang, svlang consistency, Hunspell sv_SE and
msgfmt. Technical names may be flagged by spelling tools. UI behavior has
not been tested.

## Second contextual pass

The pinned source UI and stack implementation were checked for the Compose
button, hostname lookup and plural labels. Corrections are recorded in
`context-pass-2.tsv`. Vue plural alternatives for URLs and Dockge agents
are preserved and checked by `qa/check.py`. Run `bash qa/run.sh` to regenerate
the language reports. The Weblate submission remains pending authentication.

## Compose down and YAML

The third pass checked the backend's `stack.down` implementation, which
invokes Docker Compose down. The action and completion labels now explain
container and network removal. The YAML warning refers to long-form syntax.
The changes are recorded in `context-pass-3.tsv` and can be reapplied with
`python3 context-pass-3.py`. The catalog passed the format checks.

## Fourth contextual pass

The upstream master revision remains `0329dabb5003f206d4fd9f7403a6af26d7138497`.
The follow-up clarifies restart policy and interface labels. See
`context-pass-4.tsv` and `qa/tm.json`. The current public Weblate access
check is recorded in `qa/live-status.json`. No submission was made.

## Frontend validation

At upstream commit 0329dabb5003f206d4fd9f7403a6af26d7138497,
replaced the Swedish catalog in an isolated checkout and built the frontend
with `npm run build:frontend`. Vue I18n rendered 150 keys in 158 variants
without warnings or unresolved placeholders. The test is in qa/render.mjs
and runs from the Dockge checkout after copying in the proposed catalog.

The sixth pass removes a repeated word flagged by l10n-lint. The final lint
report has zero errors and warnings. svlang writing rules and anglicism checks
reported zero issues. Weblate still returned 401, and no submission was made.
The patch was checked against the pinned checkout.
