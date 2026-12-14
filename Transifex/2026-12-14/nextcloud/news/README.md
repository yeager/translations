# Nextcloud `news` — Swedish review

**Date:** 2026-12-14  
**Status:** Complete; all 253 live rows reviewed individually.

Every row was checked against its source, developer comments, code/UI context, placeholders, Nextcloud TM and the FOSS term bank. Twenty-four translations were corrected and sent to Transifex; each changed target was API-readback verified. A fresh full-resource fetch matches all 253 stable IDs, source forms and final targets. There are no empty targets. Reviewed/proofread flags were left unchanged.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: 253 entries, 0 errors and 0 warnings.
- `svlang` writing rules and Swedish-English checks: no findings.
- `svlang natural`: all 253 row-level checks scored 10/10 with no alerts after review.
- `hunspell-sv` primary and expanded dictionaries: checked. Remaining unknowns are identifiers, acronyms, placeholders, file formats and proper names; they were preserved without adding unsupported dictionary terms.
- Placeholders were checked before API writes.

Corrections include the HTTP Basic Auth warning, article and feed navigation labels, external-media wording, the delete-feed action, and a missing meaning in “No feeds found to add”. Nine corrections from an initial run were confirmed in the fresh API fetch after a transient 502; the rest were safely resumed using stable IDs and exact prewrite checks.

The row ledger, PO, target list, tool outputs, term-bank/TM evidence and final API reconciliation are saved here. All 253 reviewed forms were added to the canonical Nextcloud TMX in the root of `yeager/swedish-tm`.
