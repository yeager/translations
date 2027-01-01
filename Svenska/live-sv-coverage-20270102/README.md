# Swedish Weblate coverage snapshot

The API was queried for every component of F-Droid, EasyEffects, po4a, PyPA, NeoIPC, Unvanquished, Hypha, Noark and Peach. coverage.json records each component’s Swedish counts and HTTP failures. A 404 means the Swedish translation endpoint was unavailable, not that the component is complete. These counts do not measure semantic accuracy.

The accessible components reported no untranslated or fuzzy strings. Automated check failures remain. easyeffects-checks.json records the 27 flagged main/changelog strings inspected against English. Most are unchanged effect names, labels, or punctuation differences. No live edits were made because the reviewed examples did not establish a clear semantic error. Focused checks ran with msgfmt, l10n-lint, svlang, Hunspell, Swedish terminology and translation memory. Lint reported four punctuation warnings.
