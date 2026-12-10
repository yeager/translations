# Scribus Swedish localization review — 2026-12-11

Reviewed and completed every previously empty Swedish translation in the Scribus Transifex resource (`o:scribus:p:scribus:r:scribus`).

- Before upload: 8,323 Swedish records, 49 empty; 0 marked reviewed.
- Upload: all 49 empty records were checked again through the API and were still empty before writing.
- Readback: all 49 target strings were fetched after upload and exactly matched the reviewed proposal.
- After upload: 8,323 translated, 0 empty, 0 marked reviewed. No reviewer permission was assumed.
- Format placeholders, line breaks and Qt mnemonic ampersands were checked; 0 issues.
- `l10n-lint`: 0 errors and 0 warnings.
- `svlang skrivregler`: no findings; `svlang svengelska`: no findings; naturalness: 10/10. Uncommon-word signals were product names, file/metadata identifiers and technical terminology, not spelling corrections.
- `msgfmt --check`: passed.
- Hunspell signals included product names, format identifiers and `styckeformatering`; the latter is project terminology and was retained.

The `reviewed-49.sv.po`, proposal JSON, source snapshots, QA outputs, pre-upload checks and exact API readbacks are retained with this report. TM updates are in the root of `yeager/swedish-tm` as `sv-transifex-reviewed.tmx` and `sv-transifex-scribus-20261211.tmx`.
