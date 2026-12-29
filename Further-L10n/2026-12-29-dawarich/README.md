# Dawarich Swedish localization draft

The 14 Swedish Rails YAML catalogs correspond to the English locale files
in `upstream/config/locales` from the dev branch. Source commit
`6473705a4a38d82a216b20874826ab489aa78990`.

The proposed files are under `proposed/config/locales`. Swedish is not yet
registered in the upstream `config.i18n.available_locales` list. A future
integration also needs Swedish locale registration and verification of the
language selector. These files have not been submitted.

## Review and validation

The source-target table in `qa/source-target.tsv` contains all 628 entries.
Contextual corrections addressed the achievements, collections, geofencing,
annual summary, account, map notes and trip controls. Project terms are in
`terminology.tsv`. FOSS termbank alternatives are in
`qa/termbank-matches.tsv`. The review scripts document the targeted edits.

Run `bash qa/run.sh` with Python, PyYAML, l10n-lint, svlang, Hunspell with
sv_SE and gettext installed. This regenerates the validation representations
and reports. The source and target placeholder check also covers Rails date
formats. The generated PO is for validation only. Hunspell and svlang flag
technical terms and long sentences for review. A passing format check cannot
establish translation accuracy. Rails runtime and UI behavior have not been
tested.

## Main catalog

The separate `main-draft/sv.yml` covers the 4,258 string leaves in upstream
`config/locales/en.yml`. It is an **unapproved draft**. Exact translation-memory
matches, the locally installed Argos English–Swedish model and selected
contextual corrections were used. The row-level origin and review status are
in `qa/main-draft-review.tsv`. As of this review, 1,935 rows are context reviewed, 339 have term review
pending context review, and 1,984 remain pending. Service, account, place,
year-end digest, import and sharing messages were included in the latest passes. Related
catalog wording and repetition cleanup were also used and require checking.

The main draft has zero placeholder mismatches. l10n-lint, svlang, Hunspell,
gettext format validation and consistency checks were run. These checks do
not establish semantic accuracy. Sensitive privacy and account messages need
further review. The draft must not be submitted as a finished translation.

The generation scripts in `review-scripts/` depend on the locally installed
Argos model and translation memories. Running them can overwrite edits.
