# Dawarich Swedish localization

The source is Dawarich commit `6473705a4a38d82a216b20874826ab489aa78990`.
The Swedish catalog contains 4,886 strings across 15 Rails locale files.
The main catalog is in `main-draft/sv.yml` and the supplementary catalogs
are in `proposed/config/locales/`.

## Integration

`integration/config/` contains the assembled locale files and the change to
register Swedish in Rails. `integration.patch` applies to the pinned source
commit. The locale selector reads `language_name` and `language_flag` from
the catalog. The Swedish values are Svenska and se. The source also requires
the literal name “Suggested place” to unlock automatic place naming, so that
name remains unchanged in the relevant instruction.

The patch passed `git apply --check` against the pinned source tree. No
Dawarich runtime, browser UI, or full Rails test suite has been run. The patch
has not been submitted upstream.

## Review and validation

The main catalog has a first contextual pass recorded in
`qa/main-draft-review.tsv`. Earlier drafts used translation memory and a local
Argos model. Contextual edits are recorded in `review-scripts/`. The
supplementary source and target pairs are in `qa/source-target.tsv`. These
records do not represent independent native-speaker approval.

The project terminology list is `terminology.tsv`. FOSS termbank matches and
alternatives are recorded in `qa/termbank-matches.tsv`.

Run the following with Python, PyYAML, l10n-lint, svlang, Hunspell with sv_SE,
and gettext installed.

```sh
bash qa/run.sh
bash qa/run-main.sh
python3 qa/build-integration.py
python3 qa/check-integration.py
```

The format, placeholder, l10n-lint and consistency checks pass for both
catalog groups. The integration check verifies key coverage, YAML uniqueness
and interpolation across all 15 files. svlang and Hunspell report heuristic
findings, including technical identifiers and long sentences. Their reports
are in `qa/` and are not evidence of semantic approval. Gettext reports
missing optional metadata in the generated validation-only PO headers.
The source snapshot and integration patch should be rechecked against
upstream before submission.

## Follow-up review

The contextual follow-up clarified read-only API permissions, achievement
navigation and boundary-source labels. The assembled patch passed
`git apply --check` against the pinned source snapshot. All 4,886 string
leaves passed the integration structure checks. TM and terminology matches
are in `qa/tm.json` and `qa/terms.json`. Full independent language review
and runtime testing remain unverified. No upstream submission was made.
