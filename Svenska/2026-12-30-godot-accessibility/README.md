# Godot webbplats PR 1480

Fem tidigare engelska titel- och alternativtexter på startsidan har fått svenska översättningar. Engelska värden används som reservtext för övriga språk genom webbplatsens befintliga lokaliseringsplugin. [PR 1480](https://github.com/godotengine/godot-website/pull/1480) uppdaterades vid fe8ab57aedeb51dbac23e1f77e011717b3809f82. Alla tre filer återlästes byte för byte.

Msgfmt, l10n-lint, svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes. Lint rapporterade noll fel och varningar. Ett lokalt test ersatte översättningstaggarna och kontrollerade HTML-attributen på engelska och svenska.

Fullständigt Jekyll-bygge och visuell kontroll återstår. Ruby och Bundler saknades i miljön.
