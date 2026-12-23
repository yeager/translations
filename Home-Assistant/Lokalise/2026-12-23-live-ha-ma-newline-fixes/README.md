# HA Core and Music Assistant: live QA and newline fixes

Date: 2026-12-23. The two HA changes were applied directly in Lokalise and verified by API readback.

## Verified HA corrections

Two Swedish targets had two trailing LF characters even though their English source strings and HA `strings.json` values had no terminal line break. The extra line breaks made the generated PO fail `msgfmt`.

- `component::solarman::entity::sensor::c_current::name`: removed the trailing blank line from “Växelström för fas C”.
- `component::air_quality::triggers::co_cleared::description`: removed the trailing blank line from “Utlöses när en eller flera kolmonoxidsensorer inte längre upptäcker kolmonoxid.”

For both entries, the API preflight checked exact key ID, translation ID, source text, and old target before saving. API readback exactly matched the new target; both fuzzy and unverified flags are false.

Targeted QA on the two entries: l10n-lint 0 errors/0 warnings; svlang writing 0 issues; svlang consistency clean; Hunspell-sv found no unknown target tokens; `msgfmt` compiled both messages with no fatal errors. The two corrected entries no longer produce newline-mismatch warnings in a fresh full-catalog lint run.

## Full-catalog and MA status

HA Core source: `454105a479c32624746b2b963a4a0a572799637b`. Fresh Lokalise export at 01:23 UTC: 81,158 active keys. It has 25 untranslated targets and 6 fuzzy/unverified targets; these were not part of this newline correction pass. The full review PO has 50,642 ordinary source/target pairs after skipping missing source keys and reference entries and excluding English-source drift. Full l10n-lint after the fixes: 12 escaped-character errors caused by source/API newline normalization and 2,688 warnings, mainly terminal punctuation/boundary checks. No mass punctuation edits were made.

The full `svlang` writing check flagged `www` twice and `WattTime` twice; these are technical-name false positives. `svlang` consistency is clean. Hunspell-sv emitted 14,771 candidate tokens over the full Swedish target corpus; these need contextual filtering for names and technical identifiers. TM and terminology were consulted for the two changed entries. Existing raw reference audit applies to the same unchanged HA source commit; no reference string was changed here.

Fresh Music Assistant Lokalise status: frontend 3,436 keys, mobile 774, server 3,438, desktop 180 active keys. Each has zero untranslated, fuzzy, or unverified Swedish targets. Source repositories checked at commits:

- Frontend `1523fd9a57235dc83201520cf70d079005b4050b`
- Server `95fe1049afc1bde31916df5e3d5ea7e18df807b4`
- Mobile `999195c874b9f09c54eccb32f10d910702fe326d`

See `verified-changes.json`, `qa-summary.json`, and `music-assistant-live-status.json` for machine-readable evidence.
