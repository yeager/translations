# Hunspell exceptions — Balancia batch 0027

`hunspell -d sv_SE -l` reports no ordinary Swedish spelling errors in the 101 changed targets (100 new translations and one existing correction). All flags are preserved ICU syntax and runtime identifiers, or markup names: `amount`, `count`, `currency`, `current`, `days`, `even`, `figure`, `largest`, `longest`, `name`, `number`, `one`, `only`, `other`, `others`, `people`, `percent`, `place`, `select`, `selectordinal`, `smallest`, `two`, `unclaimed`, and the numeric skeleton/ordinal suffix fragments `::.0`, `:a`, `:e`.

The `figure` flag is the unchanged HTML tag in `<figure>{amount}</figure>`. Other flagged words occur only as ICU argument names or selector labels and remain unchanged because the application uses them as identifiers.
