# LibrePCB Swedish review — final verification

**Transifex resource:** `o:librepcb:p:librepcb-application:r:librepcb`  
**Snapshot:** 2026-12-23  
**Scope:** 3,605 of 3,605 live rows reviewed; no empty Swedish targets.  
**Corrections:** 928 submitted; 928 API readbacks matched.

## QA results

- `msgfmt --check`: passed.
- `svlang skrivregler`: no findings.
- `svlang svengelska`: no anglicisms.
- `svlang consistency`: consistent.
- `l10n-lint`: no duplicate-word errors. The 22 warnings are 11 keyboard accelerator heuristics for Pick&Place/technical prose and mnemonics, 10 valid identical Swedish plural forms, and one warning for the source-matching `:-(` emoticon. Informational findings cover plural notation and translated parentheticals, three length ratios, and the unchanged Swedish word `Variant`.
- Hunspell-SV full-resource output (744 unknown tokens, 323 unique before domain/proper-name filtering) is retained in `hunspell-full-final-unknown.txt`; remaining items are technical/product names, CLI/markup tokens, and terms requiring domain handling.
- Repeated triple letters: none in Swedish words; `www` in a URL is excluded.
- TMX: 3,628 current units including plural forms, plus 87 preserved historical units; XML is valid and every current form matches the live snapshot.

The Transifex team role is `translator`, so the API does not expose a reviewed flag for these strings. Translation changes are saved; reviewer marking could not be applied (0 reviewed flags).
