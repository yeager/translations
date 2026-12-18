# django-formtools Swedish review

Reviewed all 11 Swedish strings in the Transifex `main` resource on 2026-12-18. Each current target was retained after checking meaning, grammar, terminology, placeholders, and punctuation. No updates were needed in Transifex.

Earlier review history was checked in `github/yeager/translations`; no line-by-line review of this resource was found.

QA: `l10n-lint` reported no errors or warnings; `svlang skrivregler` found no issues; `svlang svengelska` found no anglicisms. Hunspell only flagged the format placeholder `hash_value` and code identifier `ManagementForm`. PO syntax is checked with `msgfmt --check`.

Files: `current-rows.json` is the live API snapshot; `line-review.json` records the decision for each row; `reviewed.sv.po` is the reviewed catalog; `targets.txt` contains the target strings; `review-report.json` summarizes scope and QA.
