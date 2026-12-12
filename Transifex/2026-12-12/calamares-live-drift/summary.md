# Calamares live-delta review — 2026-12-12

- Compared the 975 current Transifex rows across all four Calamares resources with the complete 2026-12-08 reviewed snapshot. No new or blank rows were found; 108 existing targets had changed since that snapshot.
- All 108 live changes were manually checked against source and context. Nine translations were improved and saved through the Transifex API; each exact target was read back. The remaining 99 live targets were retained.
- This account has translator permission, not reviewer permission; live review flags remain false. No review flags were falsely claimed.
- QA: `msgfmt --check` passes, l10n-lint reports 0 errors/0 warnings (one informational boundary mismatch on an English “Successfully…” source vs Swedish passive wording), svlang reports no Swedish writing-rule findings or anglicisms. Hunspell unknowns are proper names, HTML tags, placeholders, and product/technical terms.
- The 108-row audit and PO are saved in this folder. The same reviewed targets are in `tools/swedish-tm/sv-transifex-calamares-live-drift-20261212.tmx`.
