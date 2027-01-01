# Unvanquished Swedish language selector

Added Svenska (sv) to the shared language picker in the local 0.56.2
installation. Both the welcome dialog and the UI options use this template.

The package was backed up before modification. The replacement passed ZIP
CRC checks. All other package members were byte-for-byte unchanged.
The installed Swedish catalog contains 1,198 entries. Msgfmt passed,
and l10n-lint reported 0 errors and 11 warnings. Svlang, Hunspell,
Swedish terminology and translation-memory checks were also run.

The running game was not interrupted. The updated picker requires a
restart to verify visually. The updater may overwrite the modified package.
The patch is a local installation change and has not been submitted upstream.
