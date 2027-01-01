# EasyEffects duplicate notification

Translated the empty Qt notification as “Effekten %1 har duplicerats.” Upstream PageStreamsEffects.qml passes the translated effect name as %1, wrapped in strong markup.

The full PO was submitted to Weblate. An immediate export was stale during asynchronous import. The unit API and a subsequent full export confirmed the translation. The submission script now waits for import completion and checks the export again.

Msgfmt and l10n-lint passed with an informational boundary difference. Svlang and Hunspell ran, as did Swedish FOSS terminology and Swedish TM checks. No exact terminology or TM matches were found.
