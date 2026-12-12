# LMMS live re-review, rows 561–640

- 9 current translations re-reviewed against live source strings and LOMM component context (orders 579–605).
- Current Transifex text was retained and verified by a fresh API readback.
- `msgfmt --check`: passed. `l10n-lint`: 0 errors; one informational length-ratio note for `Range` → `Maximal förstärkning` (the UI label is correct in context).
- `svlang svengelska`: no anglicisms. `svlang skrivregler`: no writing-rule issues. Hunspell: no unknown words.
- Terminology: kompressionsförhållande, maximal förstärkning, förhandsavkänning.
- The existing 80-entry TMX batch was synchronized with the nine live values and new review rationales.
