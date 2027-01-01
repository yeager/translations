# Peach numeric and installation wording

The server installation instructions now say to run Peach.exe from the extracted directory. The development help text removes an invented N and states the default as 30 days.

The server full-file upload completed and its value was verified by export. The development upload was accepted for background processing, but the original uploader failed to save its task URL before the polling window expired. A later live export still showed the old value. Its submission remains unverified. No second upload was sent.

resume.py resumes a recorded task and checks the live export. task-dev.json prevents an accidental duplicate submission. The original task URL is unavailable, so the development result needs reconciliation before another upload. The shared cooldown is honored.

Msgfmt and l10n-lint ran on the focused messages, with zero lint errors and four warnings. Svlang, Hunspell, Swedish FOSS terminology and Swedish TM also ran.
