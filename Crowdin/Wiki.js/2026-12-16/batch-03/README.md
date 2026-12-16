# Wiki.js Swedish review — batch 03

Reviewed and uploaded 2026-12-16.

- File: /app.json (active workflow), 6,395 strings.
- Before/after: 4,967 → 5,042 translated; 1,428 → 1,353 visible untranslated.
- 75 new strings uploaded through the Crowdin API; every translation matched its API readback.
- Two existing translations were corrected in the Crowdin editor and verified by API readback.
- Latest checked release: [Wiki.js 3.10.1](https://github.com/requarks/wiki/releases/tag/3.10.1), published 2026-12-16.
- Validation: msgfmt passed; l10n-lint had no errors; structure/placeholder checks passed; 14 TBX terms had no misses; Hunspell exceptions and TM audit are included. QA aggregate moved from 4,351 passed / 616 failed to 4,402 passed / 640 failed; Crowdin returned no per-translation QA status in the API readbacks.

The complete original source and Swedish translation snapshots, reviewed deltas, corrections, terminology, validation reports, and server readbacks are inside the review archive, encoded as base64 across review.tar.zst.b64.partNN-of-08. Reassemble and extract:

```sh
cat review.tar.zst.b64.part*-of-08 | base64 -d | zstd -d | tar -xf -
```

Archive SHA-256: e5f02fc13bb522ad37f55aa1f21d2e2cadc864c886452bd43eef89418f35af97.