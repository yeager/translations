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
