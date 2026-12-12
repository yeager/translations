# Terminology and QA notes, batch 012

- Reviewed the Object Visibility strings against Stellarium source and plugin help text. Kept the terminology aligned across labels and descriptions: `Object Visibility` → `Objektsynbarhet`, `Visibility` → `synbarhet`, `Twilight Map` → `Skymningskarta`, `upper culmination` → `övre kulmination`, and `a minor planet` → `en småplanet`.
- `precession` is an established Swedish astronomy term. Stockholms observatorium’s Swedish astronomy glossary uses it: https://ttt.astro.su.se/utbildning/astronom_termer.html
- `djuprymdsobjekt` and `cirkumpolär` are present in the checked Hunspell-SV dictionary. `precession` was absent and was added to yeager/hunspell-sv main with source evidence (commit 040dfd7).
- The English article title is retained as a proper title. Technical names `Astro-Geo-GIS`, `Io` and `Stellarium` are expected dictionary exceptions.
- l10n-lint reported no errors. Its two repeated-number warnings refer to English grouped numerals `1,000,000` and `5,000,000`, localized with Swedish spaces as `1 000 000` and `5 000 000`; one numeric-mismatch notice is caused by `10&thinsp;000` becoming Swedish `10 000` and by date `10 000 f.Kr.`. These are correct Swedish number formats, not lost quantities.
- Excluded Sky Cultures, Planetary Features and constellation content.
