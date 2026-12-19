# hunspell-sv exceptions — Firefly III rules.php

The delta produces spelling candidates only for dynamic Laravel placeholders and the product name:

- `:account`, `:action`, `:error`, `:group`, `:name`, `:rule`, `:tag`, `:title` — runtime variables copied exactly from the source; do not translate.
- `Firefly` — product name in Firefly III.

No ordinary Swedish word is flagged in the delta. The full-file candidate list contains the same placeholder/product-name false positives. Crowdin's 16 pre-upload spelling notices likewise refer only to these variables and the project name. No colon-inflection warning occurred.
