# Tau — Swedish master/po review

**Status:** reviewed, submitted and merged in Damned Lies on 2026-12-06 (action 1584270).

**Activity:** https://l10n.gnome.org/vertimus/tau/master/po/sv/

**Reviewed:** 2026-12-06 against the current Damned Lies PO and POT and the upstream `master` source.

## Result

The catalogue contains 186 entries. All 186 were reviewed line by line; 93 existing Swedish translations were corrected and 93 were retained. No new translations were needed. The current Damned Lies page reports 186 translated, 0 fuzzy and 0 untranslated entries (100%).

The original file is the current PO downloaded from the Damned Lies activity page. The downloaded POT is byte-for-byte identical to the activity page’s current template endpoint and contains 186 entries. Damned Lies dates that template to 1 December 2026 (923 words); its internal `POT-Creation-Date` header still says 19 August 2021. The source branch currently points to commit [`e35e323e`](https://gitlab.gnome.org/World/Tau/-/commit/e35e323e795ad9fe38e91f86d13a9cdae571eafd). The full catalog key set matches the POT.

## Files

- Original: [tau.master.sv.original.po](tau.master.sv.original.po)
- Reviewed: [tau.master.sv.reviewed.po](tau.master.sv.reviewed.po)
- Unified diff: [tau.master.sv.diff](tau.master.sv.diff)
- Full row-by-row decisions: [row-review.json](batch-2026-12-06/row-review.json)
- Batch summary: [module-report.json](batch-2026-12-06/module-report.json)
- Current source/POT check: [live-check-manifest.json](live-check-manifest.json)
- Hunspell exceptions: [hunspell-undantag.md](hunspell-undantag.md)

## Damned Lies submission

Uploaded through the Damned Lies API with the comment “Granskad och klar”. Activity page: https://l10n.gnome.org/vertimus/tau/master/po/sv/#1584270. The activity page shows 186 translated, 0 fuzzy and 0 untranslated. The merged PO is archived as [tau.master.sv.action-1584270.merged.po](tau.master.sv.action-1584270.merged.po); its 186 active entries match the reviewed translations exactly.

## Validation

- `msgfmt --check`: passed.
- `msgcmp` against the current POT: passed.
- `l10n-lint --language sv --reference tau.master.pot`: 0 errors, 0 warnings; `--gtk` was not used.
- Placeholder, markup, identifier and newline comparison: no mismatches in 186 entries.
- Accelerator comparison: no changed accelerator markers.
- `hunspell -d sv_SE`: remaining flagged words are documented product names, names, literal identifiers or valid Swedish compounds and inflections in `hunspell-undantag.md`.
- Gitleaks scanned the Tau review archive and full GNOME TMX: 0 findings.
- GNOME TM: 183 unique source/target pairs added under `gnome:reviewed/tau/master/po`, covering all 186 reviewed entries (three duplicate source strings share the same Swedish target). Pushed directly to `main` in commit `f44883838f71aa1cbc9ccc4e883f2b41bd37499f`.

The wording for “Wrap lines at the end of the document” follows the actual preference control, “Wrap lines at the end of the view”; the schema summary is inconsistent with the user-facing control. “Show line count” is translated as “Visa radnummer” because the source code draws line numbers in the editor gutter. The technical names `XDG_DATA_DIR`, `translate-tabs-to-spaces` and `xi-syntect-plugin` are preserved exactly.

`Last-Translator` is set to Daniel Nylander <gnome@danielnylander.se> as requested.
