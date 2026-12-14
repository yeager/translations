# Nextcloud `metadata` — Swedish review

**Date:** 2026-12-14  
**Status:** Complete; all 106 live rows reviewed individually.

Every row was checked against its source, code occurrence, placeholders, neighboring metadata, existing Nextcloud TM and the Swedish FOSS term bank. Nineteen translations were corrected and sent to Transifex with readback verification. A fresh API snapshot confirms all 106 stable IDs, source forms and final targets match; there are no empty targets. Reviewed/proofread flags were left unchanged.

## QA

- `msgfmt --check`: passed.
- `l10n-lint`: 106 entries, 0 errors and 0 warnings. One informational boundary note flags the source marker in `Track #`; translating this as `Spårnummer` is intentional.
- `svlang` writing rules and Swedish-English checks: no findings.
- `svlang natural`: all 106 row-level checks scored 10/10, with no alerts. The aggregate check was not used because a newline-separated catalog is not prose.
- `hunspell-sv` primary and expanded dictionaries: checked. Remaining unknowns are technical identifiers/acronyms (`EXIF`, `fps`, `EV`, codec names, `Nominatim`) and technical compounds; no dictionary entries were added without independent evidence.
- Placeholder forms were checked before each API write.

The review corrects, among other items, `Focal length` to `Brännvidd`, the camera-metadata field `Camera used` to `Kamera`, sample size to `Bitdjup`, and the PDF `Trapped` status to `Tryckfällning`. The latter follows Swedish print terminology for *trapping*; see the [FESPA Swedish glossary](https://www.fespa.com/sv/ordlista/?letter=F). `MetadataService.php` confirms the EXIF and PDF field meanings: [upstream source](https://github.com/gino0631/nextcloud-metadata/blob/master/lib/Service/MetadataService.php).

Row-level decisions, targets, tool outputs, term-bank/TM evidence and the fresh API reconciliation are saved alongside this README. The reviewed forms were added to the canonical Nextcloud TMX in the root of `yeager/swedish-tm`.
