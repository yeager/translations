# QOwnNotes Crowdin QA policy (Swedish)

Treat automated QA warnings caused solely by Swedish colon inflection as accepted false positives. Swedish attaches inflectional endings to abbreviations and names with a colon, for example `URL:en` and `API:ns`; do not change a correct form to appease a spelling or punctuation warning. Ignore that warning after checking the form and context. This exception is narrow: still investigate placeholder, markup, URL, grammar, meaning, and other genuine QA failures.
