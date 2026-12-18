# Calamares Swedish review — 2026-12-18

The existing yeager/translations backup documents a line review of all 882 strings in the main resource. This pass completed the other three live resources: 6 PythonQt demo strings, 4 desktop-entry strings, and 83 Python-module strings. That brings the documented project scope to 975 strings. Each of the 93 strings was read against current source code at revision `59d1833d1abde4971cf764b009e265b554409442`.

Two translations were corrected and saved through the Transifex API, then fetched back and verified:

- `Install bootloader.` → `Installerar starthanteraren.` The source is the status label shown while the bootloader job runs.
- `No LightDM greeter installed.` → `Ingen inloggningsskärm för LightDM är installerad.` This names the missing login interface clearly in Swedish.

All 93 current targets match the reviewed ledger after the writes. Transifex marks none of these 93 rows reviewed; the connected account has translator permissions and cannot set reviewer flags. The translations are saved, but platform reviewer status remains outstanding.

QA: l10n-lint 0 errors/0 warnings; svlang writing rules 0 findings; svlang anglicisms 0; msgfmt validates 93 translated messages including plural forms. Hunspell-SV flags were inspected; proper names, placeholders, tool names, and technical compounds were not added to the dictionary. Forty-five exact Swedish FOSS terminology matches were reviewed in context; some stored canonical proposals were outdated or awkward, so they were not applied mechanically. Existing Swedish TM was searched read-only for installer terminology; it was not edited while its files are being merged.

Release eligibility: Calamares 3.4.3 entered Debian unstable on 2026-10-26, within the requested 24-month window. The active source checkout is dated 2026-12-15.
