# QA – Docs (2026-11-29)

- `msgfmt --check --check-format` passerade.
- l10n-lint gav noll fel. Varningen om längd gäller att den korta produktetiketten Docs översätts till Dokumentation enligt sammanhanget. Punctuation-varningen gäller `Topic Solved?`, vars beskrivning uttryckligen ber om en kort filteretikett; förslaget är `Endast lösta ämnen`.
- Pluralplatshållare, länk-/HTML-markup och `in:docs`-operatorn bevarades exakt. Kontroll av tre identiska bokstäver passerade.
- Crowdins QA-förkontroll hittade bara `docs` i den obligatoriska sökoperatören `in:docs`. Efter uppladdning är QA 29/30 passerade och samma enda flagga kvarstår.
- Hunspell flaggade endast `href`, `settingsUrl` och `in:docs`, som är HTML-/URL-/sökoperatorer.
- svlang gav 10,0/10 för alla 16 förslag.
- Acceleratorer är inte aktuella för dessa strängar.
