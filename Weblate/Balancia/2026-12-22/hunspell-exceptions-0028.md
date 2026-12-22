# Hunspell exceptions — Balancia batch 0028

`hunspell -d sv_SE -l` flags only protected format tokens or placeholders in this delta: `amount` (markup element), `category`, `count`, `hours`, `month`, `name`, `number`, `percent`, `since`, `timezone`, and `to` (ICU/program variables), plus `one`, `other`, `paused`, and `running` (ICU selectors/variables). They must remain unchanged in the translation. No ordinary Swedish word is flagged.
