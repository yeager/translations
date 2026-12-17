# Wiki.js batch 12 — KDF and key tools

- 75 new Swedish strings (11614–11762), reviewed against `ToolKdf.vue`, `ToolKeyConvert.vue`, `ToolKeyPair.vue`, `keyInput.js` and `keys.js` from Wiki.js 3.10.1.
- API preflight verified active `/app.json` file 2, workflow `null`, source revision 154, 5,642/6,395 translated, and all 75 strings still untranslated.
- 75/75 entries submitted through Crowdin API and directly read back with exact text equality. Progress: 5,642 → 5,717 / 6,395 (88% → 90%); 678 remain; 0 approved.
- Validation: `msgfmt` pass; `l10n-lint` 0 errors/0 warnings (one informational same-as-source result for the technical format label `PKCS #8 PEM`); placeholders, markup, technical values, command lines, line breaks and plural separators 75/75; TBX 65 terms, 148 applications, 0 misses; `svlang` minimum 9.0/10.
- Crowdin QA after upload reports only 30 reviewed spelling flags, documented in the exception list. TM scanned 85,399 units; 4 exact matches manually reviewed, none accepted automatically.
- Latest release: Wiki.js 3.10.1, published 2026-12-16; checked against GitHub's latest-release API.
