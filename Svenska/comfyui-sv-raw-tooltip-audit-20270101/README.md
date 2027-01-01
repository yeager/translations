# ComfyUI – svensk råtext i tooltip

PR 17064 uppdaterades med literaltecknen @subject{subject_id} i Vidu2-referensnodens svenska tooltip. Källkoden använder stRaw för tooltip, vilket innebär att Vue I18n-escapes annars visas ordagrant. Engelskan innehåller den bokstavliga syntaxen.

Ändringen verifierades mot JSON och lästes tillbaka från commit i commit.txt. Msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen kördes. Lint gav 0 fel och varningar. Gränssnittet kördes inte.
