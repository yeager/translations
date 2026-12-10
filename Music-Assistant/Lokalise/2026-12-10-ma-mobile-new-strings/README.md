# MA Mobile App – Swedish localization update

Date: 2026-12-10  
Lokalise project: `695520566a0e9085a45b61.13739013`

## Work

Downloaded the full English/Swedish Lokalise key set locally: 712 keys. Compared it with the previous archive from 2026-12-09, which covered 703 keys and the earlier two Android player-screen strings. This pass found nine new untranslated Android strings (53 source words) covering add-by-address dialogs and server volume control. All nine were translated against their English source and the app context.

The source context was checked in `music-assistant/mobile-app` at commit `1e33163462396c8d6fe25f1b336dfce1fa4b1551`: `AddByUrlDialog.kt` selects the radio title for `MediaType.RADIO`, and the English `strings.xml` defines the source labels. This confirms the context for `radiokanal` and `spår`.

The nine values were written through the Lokalise API and read back exactly. Their unverified flags were cleared after the source and Swedish QA checks. The separate reviewed flags were left unchanged because the project review permission is a distinct workflow status.

## Result and QA

- Swedish: 100%; 0 words to do; no untranslated keys after the update.
- `msgfmt --check`: 9 translated messages, valid.
- `l10n-lint`: 0 errors; 1 punctuation warning because the English hint has no final punctuation while the Swedish sentence does. The longer Swedish wording is required to express the full source meaning.
- `svlang svengelska`: no anglicisms.
- `svlang skrivregler`: no writing-rule findings.
- `hunspell-sv`: only flags `Music`, part of the product name Music Assistant.
- Terminology checked against `swedish-foss-terminology`: `Namn`, `Lägg till`, `webbadress`, `radiokanal`, and `spår`.

## Files

- `new-strings-reviewed.sv.po`: the nine reviewed English/Swedish pairs.
- `new-strings-reviewed.tmx`: translation-memory copy of the same entries.
- `source-snapshot.json`: sanitized full 712-key English/Swedish snapshot, with no contributor email fields.
- `review.json`, `api-readback.json`, and `untranslated-after.json`: review decisions and exact API verification.
- QA reports: `l10n-lint.txt`, `svlang-anglicisms.txt`, `svlang-writing.txt`, `hunspell-unknown.txt`, and `terminology-check.txt`.
