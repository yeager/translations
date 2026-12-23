# Ampache Swedish review update (2026-12-23)

Reviewed and submitted the only new untranslated row in the active `messagespot` resource. Previous candidates matched existing review decisions and targets. The separate `DONOTUSE` resource is locked and remains out of submission scope.

Source: “Garbage collection is already running, try again later”
Swedish: “Databasrensningen pågår redan. Försök igen senare”

The source was checked against Ampache `StatsRestoreCommand.php`; this message is emitted when database cleanup is already locked. API readback, l10n-lint, svlang, Hunspell and both TMX XML parses passed.
