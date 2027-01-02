# F-Droid documentation, Swedish review

Targeted manual review of documentation prose against the English source.
The changes correct ambiguous references, spelling of update-check instructions,
and wording about tracking and repository files. Source entry 71 contains
“source of” in the English text; the surrounding precedence rules indicate
“source or”. This interpretation was used in Swedish.

changes.json records the before and after text. focused.po contains the changed
entries only. merge.py applied them to the complete local website-docs.sv.po.

Checks run: msgfmt -c (focused and full), l10n-lint, svlang skrivregler and
svengelska, Hunspell sv_SE, installed Swedish FOSS terminology and Swedish
translation memory. Proper names and identifiers were retained. These checks
do not establish full semantic coverage. This is a local draft. The Weblate
Swedish component was unavailable at the last API check.
