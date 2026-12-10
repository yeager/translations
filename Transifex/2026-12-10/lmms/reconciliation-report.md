# LMMS Core — full Swedish review audit (2026-12-10)

## Result

The current Transifex resource `o:lmms:p:lmms:r:lmms` has 3,048 Swedish rows. The fresh API snapshot contains 0 empty targets. The saved line-by-line review evidence and manually reviewed TMX entries cover all 3,048 unique IDs; no row in this resource is left without review evidence.

Two adjacent 80-row blocks (API order 2401–2560) were reviewed during this pass. Across the two blocks, 160/160 strings were reviewed; 20 translations were corrected and read back from Transifex by exact ID. TMX entries for both blocks now contain stable IDs, context, review date and manual review status.

The broader reconciliation also synchronized five older manually reviewed TM entries to later approved current targets. The final manual TM audit found four remaining differences where Transifex marks the live value reviewed/finalized and locked. TM retains the better reviewed forms: source punctuation, a URL whose visible text matches its link, gender-neutral “Upphovspersoner”, and the clearer “antal incheckningar”. Those rows remain covered by review evidence and are recorded as locked live/TM discrepancies.

## Quality checks

- `svlang svengelska`: no anglicisms in either 80-row block.
- `svlang skrivregler --enable-interpunktion`: no writing-rule findings in either block.
- `l10n-lint`: 0 errors and 0 warnings; one informational mnemonic boundary note remains on the translated Undo accelerator.
- Placeholder check: all 20 changed API strings preserve their source placeholders.
- TMX check: 160 units match the fresh Transifex API targets after the updates.
- Hunspell flagged technical compounds and identifiers; exact LMMS context and the FOSS term bank were used to distinguish valid terms from spelling mistakes.

## Batch artifacts

- `main-rows-2401-2480-review.json` and `main-rows-2481-2560-review.json` contain line decisions for all 160 strings.
- `main-rows-2401-2480-changes.json` and `main-rows-2481-2560-changes.json` contain the 20 API readback receipts.
- `sv-transifex-lmms-rows-2400-2479-reviewed.tmx` and `sv-transifex-lmms-rows-2480-2559-reviewed.tmx` are the reviewed TMX ranges.
