# ComfyUI – svenska verktygstips
PR https://github.com/Comfy-Org/ComfyUI_frontend/pull/17064
Commit 6fe41ccc2b2191f705d6e0449a0fa7ac658d7406

Två verktygstips för ByteDance Seed Audio innehöll bokstavliga Vue I18n-escapes. src/i18n.ts använder stRaw för verktygstips och anger uttryckligen att de aldrig kompileras. Ändringen återställer @Audio-referenserna till samma råtextsyntax som engelskan. Beskrivningstexten som kompileras lämnades orörd.

Hela JSON-filen lästes tillbaka från den nya committen och jämfördes byte för byte. Endast de två avsedda värdena ändrades. Msgfmt och l10n-lint passerade. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd. Gränssnittet kördes inte.
