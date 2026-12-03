# Gitleaks — GNOME review archive — 2026-12-03

Scanned `GNOME-granskning/` with `gitleaks detect --no-git --redact`.

Gitleaks reported one `generic-api-key` pattern in `gnome-packagekit/master/po/README.md:6`. The match is the documented 64-character SHA-256 digest of a POT file, not a credential. The report is redacted. No actual token or secret was found in the changed review material; EasyTAG's full archive scan also returned no leaks.

Final scan after today’s uploads: the same single hash false positive; no credential findings in the edited catalogs or submission evidence. EasyTAG subtree scan: no findings.
