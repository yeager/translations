# Woodpecker Swedish localization

Local draft for the UI, based on the upstream English catalog in
`web/src/assets/locales/en.json`. The English snapshot is included under
`upstream/`. The Swedish catalog contains all 502 source strings.

The official channel is Weblate. The component API reported
`new_lang=contact` and the Swedish translation endpoint returned 404.
The UI requires maintainer contact to enable Swedish. The glossary has
`new_lang=none` and cannot add languages through the normal workflow.
`qa/live-status.json` records the latest public API checks. Run
`python3 check-live.py` to refresh them. The UI catalog can be submitted
when Swedish is enabled. No GitHub translation PR was opened.

## Review

`context-review.tsv` records source, previous draft and revised wording.
`terminology.tsv` records project-specific choices. The Swedish FOSS termbank
contains alternative translations for different contexts. Its candidates are
recorded in `qa/termbank-matches.tsv`; choices follow the CI/container context.

The QA folder contains placeholder checks, l10n-lint, svlang, svlang
consistency, Hunspell and gettext validation outputs. Technical names and
identifiers produce spelling candidates. Automated checks do not establish
semantic correctness. Contextual edits are recorded in the review table and
`context-pass-2.tsv`. The second pass covered all 502 source strings and
corrected CI terminology and Swedish inflection. The English catalog still
matched upstream main when rechecked. Run `bash qa/run.sh` to regenerate the
checks. Independent linguistic approval and UI testing remain outstanding.
The PO file is a validation representation only, not the upstream format.

Use the JSON file for eventual Weblate import once the locale is available.
Check the current English catalog again before importing.

## Third context pass

Six strings were revised for clearer wording of pipeline execution, deletion
and environment-managed settings. See context-pass-3.tsv for the source and
before/after text. The English snapshot still matched upstream on 29 December.
Swedish activation remains a maintainer-contact requirement in Weblate.

## Fourth pass and runtime validation

Six messages were refined, including permission and deletion notices.
See context-pass-4.tsv. Vue I18n 11.3.2 rendered all 502 messages without
errors or unresolved placeholders. The test is in qa/render.mjs and
requires vue and vue-i18n in its Node environment. The latest lint and
format checks pass. The English catalog still matches upstream main.

The Swedish language request redirects to sign-in. The server administrator
contact route is https://translate.woodpecker-ci.org/contact/. A draft
request is in enable-swedish-request.md. No request or PR was sent.
