# Nextcloud `money` — Swedish review

**Date:** 2026-12-14  
**Status:** Complete; all 74 live rows reviewed individually.

Every row was checked against source text, translator comments, UI component context, placeholders, Nextcloud TM and the FOSS term bank. Twelve translations were corrected and sent to Transifex with API readback. The fresh reconciliation matches all 74 stable IDs, source forms and final targets; no target is empty. Reviewed/proofread flags were left unchanged.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: 74 entries, 0 errors and 0 warnings. Two informational boundary notes are expected because the source wraps placeholders in apostrophes while Swedish uses quotation marks.
- `svlang` writing rules and Swedish-English checks: no findings.
- `svlang natural`: all 74 row-level checks scored 10/10 with no alerts.
- `hunspell-sv` primary and expanded dictionaries: checked. Remaining unknowns are the account/book placeholders; they are code tokens and are retained exactly.
- Placeholder forms were checked before each API write.

Corrections include the previously mistranslated book deletion message, consistent account/book action labels, Swedish quotation marks, and the number-format terms `Decimaltecken` and `Grupperingstecken`. Full row decisions, PO, target list, tool outputs, term-bank/TM evidence and final reconciliation are saved beside this README. All 74 reviewed forms were added to the canonical Nextcloud TMX in the root of `yeager/swedish-tm`.
