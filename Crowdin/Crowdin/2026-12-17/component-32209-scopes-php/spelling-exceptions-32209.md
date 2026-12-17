# Hunspell and Crowdin QA exceptions — scopes.php

The full-file Hunspell pass reports these valid technical names, acronyms, or productive Swedish compounds; they were checked in context and are intentionally retained:

- `root` — Unix access role in “Full Access (root)”.
- `webhookar` — Swedish plural of the technical term “webhook”.
- `AI-prompter`, `promptutformning` — AI prompt terminology and Swedish compounds.
- `Appkrediter` — compound referring to the Crowdin Credits allowance for apps.
- `CRUD-operationer` — standard technical acronym and compound.
- `Credits`, `Crowdin` — product name “Crowdin Credits”.
- `QA`, `RW`, `TM` — product/API acronyms; `RW` is also source text.
- `filversionering`, `organisationsmetadata` — valid Swedish compounds absent from the Hunspell dictionary.
- `grupp-`, `översättnings-` — intentional suspended compounds before “och”.

Crowdin's pre-upload spelling QA likewise flags `root`, `Webhookar`/`webhookar`, `promptutformning`, `Credits`, and `OAuth-klienter`. Each is valid domain vocabulary or an inflected technical term; the Crowdin product name/acronyms are preserved. No misspelling was found among these flags.

Two untouched legacy translations contain Swedish acronym inflections `API:et` and `API:t`. Crowdin's punctuation checker reports the colon suffix as a missing post-colon space; those forms follow Swedish acronym-inflection spelling.
