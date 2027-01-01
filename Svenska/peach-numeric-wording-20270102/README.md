# Peach numeric and installation wording

The server installation instructions now say to run Peach.exe from the extracted directory. The development help text removes an invented N and states the default as 30 days.

Both full-file imports were verified by fresh exports. The development upload initially exceeded the polling window without a saved task URL. A later live export confirmed the target. No duplicate upload was sent.

resume.py resumes recorded tasks and checks live exports. The missing development task URL is documented in task-dev.json. The shared cooldown is honored.

Msgfmt and l10n-lint ran on the focused messages, with zero lint errors and four warnings. Svlang, Hunspell, Swedish FOSS terminology and Swedish TM also ran.
