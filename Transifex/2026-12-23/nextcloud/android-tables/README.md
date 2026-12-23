# Nextcloud Android Tables review

Revalidated all 170 live Swedish entries against the 2026-12-19 row-by-row archive. No new IDs; 16 existing targets had changed and were re-reviewed. Four clear translation improvements were submitted over the Transifex API and independently read back. The remaining 12 changes were accepted.

API readback for all four submitted corrections is recorded in `submitted-corrections.json`; the full refreshed snapshot is `live-final.json`, and the 16-row decision log is `revalidation-delta.json`.

QA: `msgfmt --check --check-format` passed; `l10n-lint` found no issues; `svlang check` scored 10/10 with no findings; Swedish writing rules including punctuation found no errors. Hunspell found no unknown words in proposed target strings.
