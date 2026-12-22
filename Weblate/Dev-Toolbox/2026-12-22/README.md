# Dev Toolbox – svensk lokalisering och QA

Datum: 2026-12-22

## Omfattning och källor

- Weblate project/component: `devtoolbox/devtoolbox`, PO, `po/*.po`, branch `main`.
- Upstream source: `https://github.com/aleiepure/devtoolbox`, latest release `v2.0.0` published 2026-12-16; source clone SHA recorded in `upstream-release.json` and source context.
- Source and upstream POT both contain 771 matching entries. Before upload Swedish did not exist (API 404); component `locked=false`, `effective_new_lang=add`.
- The entire reviewed Swedish file contains 771 translated entries, 0 empty and 0 fuzzy. New-language upload is one file with 771 entries, below 999.
- Review used current Rust/UI source and surrounding strings, local Swedish TM (candidates were not accepted automatically), local Swedish FOSS termbank and TBX, `msgfmt`, `l10n-lint` without `--gtk`, `svlang`, Hunspell and custom structural comparisons.

## QA

- `msgfmt --check`: passed.
- Structural comparison: source/POT/target all 771 entries; no key, plural, placeholder, format, entity, newline, tab, whitespace or accelerator-underscore mismatches.
- `svlang check`: naturalness 9.2/10; the one long-text signal is the technical search-keyword list. No writing-rule issues and no anglicisms detected.
- Hunspell: 124 unknown tokens; reviewed and documented as technical names, code values, format examples, placeholders, specialist vocabulary or intentionally stylized sample output in `hunspell-exceptions.md`.
- Local TBX XML parsed successfully: 325,971 concept entries. Relevant terms checked manually against the termbank. Weblate project Glossary cannot be fetched for Swedish (Swedish glossary endpoint 404, and component policy is `effective_new_lang=none`).
- TM had 46 exact-source candidates; several contain mojibake or lack context and were rejected. Context-sensitive results were retained only after manual review.
- l10n-lint reported one false positive: it treats Rust `{count}` named interpolation as Python formatting and separately reports the source singular `1` as missing; the exact `{count}` placeholder is preserved in both Swedish plural forms. Five warnings are acceptable: GOST algorithm identifiers and an ISO 8601 timestamp preserve required hyphens; Swedish weekday/month example values correctly use lowercase.
- Six ampersands in source labels are textual “and” separators, translated as Swedish conjunctions; none is a mnemonic accelerator.

## Review corrections found before upload

Corrected a mislocalized A–Z range to the actual ASCII `A-Z`/`a-z` character sets used by the generator; corrected the long keyword terms `Validatorare`/`Parser`; aligned accessibility, hash, parser, Unix timestamp and URL-query terminology; and improved several short UI labels and punctuation.

## Upload and readback

- Created the new Swedish translation through the documented component translations API, then uploaded the full reviewed file through the translation file API. First attempt raced with source-unit initialization and accepted 0; after the translation exposed all 771 source units, the retry accepted 771/771, with `not_found=0` and `skipped=0`.
- Final stats: 771/771 translated (100%), 0 fuzzy. Readback contains the same 771 keys, contexts, source IDs, target strings and plural forms as the reviewed file. Byte-for-byte output differs only because Weblate normalizes metadata, comment wrapping and PO formatting; exact translation parity is recorded in `upload-verification.json`.
- Weblate shows 35 `has:check` flags; all 35 were opened and reviewed. They are valid reuse, cognate/identifier, identical plural and capitalization warnings, with no remaining translation defect. Details are in `weblate-check-review.md`.
- The API repository/workflow endpoint returns 403, so Weblate’s stored file is verified, but upstream remote push status cannot be confirmed from this account. The separate project Glossary still has `effective_new_lang=none`, so it cannot receive Swedish.
- API token was read from GNOME Secret Service; it is not included in this archive.
