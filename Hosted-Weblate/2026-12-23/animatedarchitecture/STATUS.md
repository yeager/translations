# AnimatedArchitecture — Swedish review (2026-12-23)

## Preflight
- Latest release: `0.7.2`, published 2025-03-15. Latest repository push was 2026-12-18; project is active and release age is within 24 months.
- Project translation review is disabled. Components are unlocked; component metadata and workflow details are archived. No prior three-month review was found.
- Full English and Swedish property files were downloaded once for each component, plus the TBX component archive.

## Result by component
- `animatedarchitecture-core`: 245/245 translated, 0 fuzzy; 10 Weblate check flags.
- `animatedarchitecture-spigot-core`: 43/43 translated, 0 fuzzy; 2 Weblate check flags.
- `glossary`: 1/1 translated, 0 fuzzy. TBX glossary maps `power block` to `kraftblock`; the Swedish term is used consistently.
- All 12 flagged rows were checked in Weblate and against source context. 10 are valid reused translations; 2 are UID capitalization warnings. No actual defect was found, and no warning was dismissed.
- New strings: 0. Corrected strings: 0. No upload was made because the server files were already complete and needed no changes.

## Validation
- Custom parser matching the app's UTF-8 `key=value` loader: no parse errors, duplicate keys, or missing keys.
- `l10n-lint --terminology` without `--gtk`: 245 core and 43 Spigot entries; 0 errors and 0 warnings.
- `svlang skrivregler` and `svlang svengelska`: no issues. Hunspell found only preserved command identifiers and the plugin name; see `spelling-exceptions.md`.
- Custom comparison: Java MessageFormat placeholders, real markup, URLs, escaped line breaks, plural-like tokens, and ampersands match. Translated CLI metavariables preserve their bracket delimiters and keep command identifiers intact.
- TBX XML parses successfully; Swedish `kraftblock` matches the source term and both property catalogs.

## Blockers
None. Weblate's 12 QA flags remain visible as documented valid cases.
