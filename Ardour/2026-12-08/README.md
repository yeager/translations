# Ardour Swedish localization review — 2026-12-08

The full branch `codex/sv-full-catalog-review-20261105` could not be merged into `master` because GitHub reports a merge conflict (the branch also contains 1,823 unrelated commits). Its two reviewed Swedish catalogs were integrated directly into `master`; unrelated code and other language catalogs were left out.

Files integrated:
- `gtk2_ardour/po/sv.po` — 4,039 active translated entries, 0 fuzzy.
- `libs/ardour/po/sv.po` — 854 active translated entries, 0 fuzzy.

Both pass `msgfmt --check` and `svlang consistency`. `l10n-lint --terminology` reports 0 errors for the engine catalog. For the UI catalog it reports 1 false positive on the Swedish translator credit, where the translation correctly adds Daniel Nylander above the existing Petter Sundlöf credit, plus 15 warnings (mostly punctuation and English names/technical labels). The local `hunspell sv_SE` and `svlang` scans found only domain terms, abbreviations, and expected English identifiers.

PO revision dates were updated to 2026-12-08.
