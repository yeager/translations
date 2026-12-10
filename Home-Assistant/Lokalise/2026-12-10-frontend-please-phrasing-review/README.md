# Home Assistant frontend — Swedish phrasing review — 2026-12-10

Reviewed and replaced 44 existing Swedish targets that used “Vänligen”, “var god” or “var vänlig”; those keys contained 31 unique English source strings. Repeated strings across Tools and Developer Tools use identical Swedish wording. The translations now use concise Swedish imperatives and natural sentence structure, in line with the established preference to avoid “Vänligen”. A full scan found no use of “Editera” in this project.

## Verification

- Full active Swedish/English snapshot before and after: 13,186 keys each.
- 44 Lokalise updates, all 44 read back exactly; `is_unverified=false` for all.
- Full after-scan: 0 targets containing the searched polite phrases; 0 blank Swedish targets.
- `msgfmt`: 44 valid messages.
- `l10n-lint --language sv --terminology`: no warnings or errors; two informational boundary notices on the literal `action:` key.
- Placeholder and technical marker parity: 0 mismatches.
- `svlang svengelska`: no anglicisms. `svlang skrivregler`: no writing-rule findings.
- Hunspell Swedish only flagged API/configuration literals (`action:`, `domain.action`, `entity_id`, `device_id`, `area_id`) and the `PNG-` compound stem; these were checked in context.

The archive contains sanitized full active-key snapshots, the reviewed PO and TMX, exact readback receipts, and QA output.
